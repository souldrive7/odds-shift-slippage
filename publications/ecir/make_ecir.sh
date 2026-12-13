#!/usr/bin/env bash
# Build and check the ECIR submission (LNCS, double-anonymous).
# Usage (Git Bash, from anywhere; MiKTeX's bin dir must be on PATH):
#   bash publications/ecir/make_ecir.sh              # fails while \anonurl is still the XXXX placeholder
#   ALLOW_PLACEHOLDER=1 bash publications/ecir/make_ecir.sh
# Steps: regenerate supplement.tex -> numbers gate -> claims gate -> build gates (scripts/check_build_gates.py: [FX] placeholders,
# S8 items, abstract length, banned words) -> arXiv macros frozen (v0.4.1 lines unchanged) -> pdflatex/bibtex until the labels settle for main and
# supplement -> page counts -> the body ends on page 12 (label end:body in main.aux and pdftotext) ->
# no undefined references -> anonymity grep on the sources and on the PDF text -> PDF metadata and fonts
# -> the only link is the anonymous URL -> copies to submission/ with SHA-256 -> EasyChair text fields.
set -euo pipefail
cd "$(dirname "$0")"
ROOT=$(cd ../.. && pwd)
SHARED=../shared
PY="${PYTHON:-python}"
BODY_LAST_PAGE="${BODY_LAST_PAGE:-12}"
fail() { echo "FAIL: $*" >&2; exit 1; }

echo "== supplement regenerated from the shared source and supplement_extra.tex"
"$PY" derive_supplement.py > /dev/null || fail "derive_supplement.py"
# supplement.tex is generated; regenerating here is what makes an edit to supplement_extra.tex reach the PDF

echo "== numbers gate"
"$PY" "$SHARED/verify_numbers.py"

# a macro can be right and the sentence around it still wrong (deviation C39)
echo "== claims gate"
"$PY" "$ROOT/scripts/check_claims.py"

# the factorial's build gates (scripts/check_build_gates.py): no [FX] placeholder or placeholder box left in the sources,
# every labelled S8 item non-empty, the abstract within 250 words (with the 6 (d) decision reported), no banned outcome
# word in the body or the pre-written Discussion variants. ALLOW_PLACEHOLDER=1 (page-fit builds) turns the placeholder
# and S8 gates into warnings; BUILD_GATES=warn turns every gate into a warning.
echo "== build gates (placeholders, S8 items, abstract length, banned words)"
GATE_FLAGS=""
if [ "${ALLOW_PLACEHOLDER:-0}" = "1" ]; then GATE_FLAGS="--allow-placeholder"; fi
if [ "${BUILD_GATES:-fail}" = "warn" ]; then GATE_FLAGS="$GATE_FLAGS --warn-only"; fi
"$PY" "$ROOT/scripts/check_build_gates.py" --ecir-dir . $GATE_FLAGS || fail "a build gate failed (scripts/check_build_gates.py)"

echo "== arXiv macros frozen (no v0.4.1 macro line removed or changed; no tracked table body or figure modified)"
git -C "$ROOT" diff v0.4.1 --numstat -- publications/shared/figures/numbers.tex \
  | awk '$2 != 0 { print "  " $3 ": " $2 " line(s) removed or changed since v0.4.1"; bad = 1 } END { exit bad }' \
  || fail "a v0.4.1 macro moved"
# numbers.json: the same test on values (appending keys re-punctuates the last v0.4.1 line, so line diffs do not apply)
git -C "$ROOT" show v0.4.1:publications/shared/figures/numbers.json > numbers_v041.tmp.json
"$PY" - "$ROOT/publications/shared/figures/numbers.json" numbers_v041.tmp.json <<'PYEOF'
import json, sys
now, old = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
moved = {k: (old[k], now.get(k)) for k in old if now.get(k) != old[k]}
print(f"  numbers.json: {len(old)} v0.4.1 keys, {len(now) - len(old)} added, {len(moved)} moved")
for k, (a, b) in list(moved.items())[:20]:
    print(f"    {k}: {a!r} -> {b!r}")
raise SystemExit(1 if moved else 0)
PYEOF
rm -f numbers_v041.tmp.json
git -C "$ROOT" diff v0.4.1 --diff-filter=M --exit-code --stat -- publications/shared/figures \
  ':(exclude)publications/shared/figures/numbers.tex' ':(exclude)publications/shared/figures/numbers.json' \
  || fail "a table body or figure tracked at v0.4.1 was modified"
echo "  ok ($(git -C "$ROOT" diff v0.4.1 -- publications/shared/figures/numbers.tex | grep -c '^+\\newcommand') macro lines added)"

echo "== build"
# pdfTeX writes a UTC creation date: pin it to the last commit so two builds of the same tree agree byte for byte
SRC_EPOCH=$(git -C "$ROOT" log -1 --format=%ct -- publications/ecir publications/shared tex artifacts/results/canonical \
  ':(exclude)publications/ecir/submission' 2>/dev/null || true)
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-${SRC_EPOCH:-$(date +%s)}}" FORCE_SOURCE_DATE=1 TZ=UTC  # TZ: MiKTeX writes the PDF date with the local offset, which is a locale hint
for doc in main supplement; do
  rm -f "$doc.aux" "$doc.bbl" "$doc.blg" "$doc.out"
  pdflatex -interaction=nonstopmode -halt-on-error "$doc.tex" > /dev/null
  bibtex "$doc" > /dev/null
  # keep running until the labels settle: a float that sits near a page boundary can need four passes
  for _pass in 1 2 3 4 5; do
    pdflatex -interaction=nonstopmode -halt-on-error "$doc.tex" > /dev/null
    grep -q "Label(s) may have changed\|Rerun to get" "$doc.log" || break
  done
  grep "Output written" "$doc.log"
done

echo "== PDF dates as UTC (MiKTeX writes the local offset)"
"$PY" pin_pdf_dates.py main.pdf supplement.pdf

echo "== body ends on page $BODY_LAST_PAGE"
END=$(sed -n 's/^\\newlabel{end:body}{{[^}]*}{\([0-9][0-9]*\)}.*/\1/p' main.aux | head -1)
[ -n "$END" ] || fail "no \\label{end:body} in main.aux (put \\label{end:body} on the last body line of main.tex)"
[ "$END" = "$BODY_LAST_PAGE" ] || fail "body ends on page $END, not $BODY_LAST_PAGE"
pdftotext -f "$BODY_LAST_PAGE" -l "$BODY_LAST_PAGE" main.pdf - | grep -q 'Supplement and code' || fail "the closing line (Supplement and code) is not on page $BODY_LAST_PAGE"
NEXT=$((BODY_LAST_PAGE + 1))
pdftotext -f "$NEXT" -l "$NEXT" main.pdf - | grep -q '^References' || fail "References does not start on page $NEXT"
echo "  ok: body on page $END, References from page $NEXT"

echo "== unresolved references"
if grep -nE "There were undefined|Rerun to get|Citation .* undefined|Reference .* undefined" main.log supplement.log; then fail "unresolved references"; fi
echo "  ok"

echo "== placeholder"
if [ "${ALLOW_PLACEHOLDER:-0}" != "1" ] && [ "${ALLOW_URL_PLACEHOLDER:-0}" != "1" ] && grep -n 'XXXX' main.tex; then fail "the anonymous URL is still the XXXX placeholder"; fi
if [ "${ALLOW_PLACEHOLDER:-0}" != "1" ] && grep -nE '\[[A-Z][A-Z0-9-]{3,}\]' main.tex supplement_extra.tex ../shared/figures/tab_capsel_body.tex; then fail "an outcome placeholder is still in the sources"; fi
echo "  ok"

echo "== no macro name printed as text (a broken backslash prints the macro instead of its value)"
for doc in main supplement; do
  if pdftotext "$doc.pdf" - | grep -nE "(^|[^A-Za-z])n[A-Z][A-Za-z]{4,}([^A-Za-z]|$)"; then
    fail "a macro name reached the text of $doc.pdf"
  fi
done
echo "  ok"

# deviation C113 (5): every row of Supp. Table S-P prints (a float that overflows its page drops rows silently); CC2_b781 3.4 (5):
# no display-macro fallback ("--", printed as an en dash) reaches the main text
echo "== every Table S-P row prints; no display-macro fallback in the main text"
"$PY" - <<'PYEOF'
import re, subprocess
src = open("supplement_extra.tex", encoding="utf-8").read()
rows = re.findall(r"^(P\d+) & ([^&]+?) &", src, flags=re.M)
txt = subprocess.run(["pdftotext", "-layout", "supplement.pdf", "-"], capture_output=True).stdout.decode("utf-8", "replace")
missing = [p for p, t in rows if not re.search(r"(?<![A-Za-z0-9])" + p + r"\s+" + r"\s*".join(map(re.escape, t.strip())), txt)]
print(f"  Table S-P: {len(rows)} rows in the source, {len(rows) - len(missing)} printed")
main = subprocess.run(["pdftotext", "main.pdf", "-"], capture_output=True).stdout.decode("utf-8", "replace")
fallback = re.findall(r"(?:\bto|Instacart:|\bbut)\s+(?:--|\u2013)(?![\w.])", main)
if missing or fallback:
    print("  missing S-P rows:", missing, "| fallbacks in main.pdf:", fallback)
raise SystemExit(1 if missing or fallback else 0)
PYEOF
echo "  ok"

echo "== anonymity (sources and PDF text)"
PAT='goto|shiga|souldrive7|akifumi|0009-0004|anthropic|claude|codex|openai|zenodo|arxiv\.org|8069900|2609\.13810|10\.48550|msc-thesis|reweighting-induced|slippage in one-vs-rest rankers|oddslip|odds-shift slippage|first release|^[0-9a-f]{7} *&'  # the arXiv title, its running head, the package name, release wording and development commit hashes
if grep -niE "$PAT" main.tex supplement.tex supplement_extra.tex; then fail "identifying token in the sources"; fi
for doc in main supplement; do
  if pdftotext "$doc.pdf" - | grep -niE "$PAT"; then fail "identifying token in $doc.pdf"; fi
done
echo "  ok"

echo "== PDF metadata, fonts, links"
for doc in main supplement; do
  pdfinfo "$doc.pdf" | grep -E '^(Title|Author|Creator|Pages|Page size|File size)' | sed "s/^/  $doc: /"
  AUTH=$(pdfinfo "$doc.pdf" | sed -n 's/^Author: *//p')
  case "$AUTH" in ""|Anonymous|"Anonymous Author(s)") ;; *) fail "$doc.pdf Author field is '$AUTH'";; esac
  pdffonts "$doc.pdf" | awk 'NR > 2 && $(NF-4) != "yes" { print "  unembedded font: " $0; bad = 1 } END { exit bad }' || fail "unembedded font in $doc.pdf"
  # bitmap (Type 3 PK) text fonts appear when [T1]{fontenc} is loaded without cm-super; figure fonts are Type 42
  pdffonts "$doc.pdf" | awk 'NR > 2 && $0 ~ /Type 3/ && $0 !~ /DejaVu/ { print "  bitmap font: " $0; bad = 1 } END { exit bad }' || fail "bitmap (Type 3) text font in $doc.pdf: install cm-super"
done
# Reference DOIs and publisher pages are fine; a link to the author's code host, preprint or archive is not.
LINKPAT='github\.com|gitlab\.com|arxiv\.org|zenodo|souldrive7|8069900|2609\.13810|10\.48550'
LINKS=$(pdftotext main.pdf - | grep -oE 'https?://[^ )]+' | sort -u || true)
echo "  $(echo "$LINKS" | grep -c . ) distinct link strings in main.pdf text; mirror link present: $(echo "$LINKS" | grep -c 'anonymous.4open.science')"
if echo "$LINKS" | grep -iE "$LINKPAT"; then fail "a de-anonymising link in main.pdf"; fi
LINKPAT="$LINKPAT" "$PY" - <<'PYEOF'
import os, re
from pypdf import PdfReader
pat = re.compile(os.environ["LINKPAT"], re.I)
bad, n = [], 0
for doc in ("main.pdf", "supplement.pdf"):
    for page in PdfReader(doc).pages:
        for a in page.get("/Annots") or []:
            a = a.get_object()
            uri = (a.get("/A") or {}).get("/URI")
            if uri:
                n += 1
                if pat.search(str(uri)):
                    bad.append((doc, str(uri)))
print(f"  {n} URI annotations checked;", "no de-anonymising target" if not bad else bad)
raise SystemExit(1 if bad else 0)
PYEOF

echo "== submission copies"
mkdir -p submission
DATE=$(date +%F)
cp main.pdf "submission/ecir27_full_$DATE.pdf"
cp supplement.pdf "submission/ecir27_supplement_$DATE.pdf"
( cd submission && sha256sum ecir27_full_$DATE.pdf ecir27_supplement_$DATE.pdf | tee SHA256SUMS.txt && ls -la *.pdf )
"$PY" make_abstract.py
"$PY" -c "import re, sys; t = open('submission/abstract.txt', encoding='utf-8').read(); sys.exit(1 if re.search(r'(?:\bto|Instacart:|\bbut)\s+(?:--|\u2013)(?![\w.])', t) else 0)" || fail "a display-macro fallback (--) in submission/abstract.txt"
echo "== all checks passed"

#!/usr/bin/env bash
# Build the arXiv version of the class-weight audit and pack a flat upload bundle.
# Usage (Git Bash or Linux, from anywhere; pdflatex, bibtex and llncs/acmart must be installed):
#   bash publications/arxiv-audit/make_arxiv.sh
# Output: publications/arxiv-audit/main.pdf, publications/arxiv-audit/supplement.pdf (tracked; the separate
# supplement) and publications/arxiv-audit/arxiv_upload.tar.gz (main text only).
# The bundle holds main.tex with flattened paths, fx_text.tex, main.bbl and only the shared/ files main.tex reads
# (found with pdflatex -recorder).
set -euo pipefail
cd "$(dirname "$0")"

build() {
  pdflatex -interaction=nonstopmode -recorder "$1.tex" > /dev/null || true
  bibtex "$1" > /dev/null || true
  pdflatex -interaction=nonstopmode -recorder "$1.tex" > /dev/null || true
  pdflatex -interaction=nonstopmode -recorder "$1.tex" > /dev/null || true
  if grep -q '^!' "$1.log"; then echo "FAIL: LaTeX errors in $1.log" >&2; grep -A2 '^!' "$1.log" | head -20 >&2; exit 1; fi
  if grep -qE '^Overfull \\hbox|Float too large' "$1.log"; then echo "FAIL: overfull box or float too large in $1" >&2; grep -E '^Overfull \\hbox|Float too large' "$1.log" >&2; exit 1; fi
  if grep -qE '(Reference|Citation).*undefined' "$1.log"; then echo "FAIL: undefined references in $1" >&2; exit 1; fi
  echo "ok: $1.pdf ($(grep -o '([0-9]* pages' "$1.log" | tail -1 | tr -d '('))"
}

build supplement
build main

echo "== anonymity leftovers (must be empty)"
if pdftotext main.pdf - | grep -nE 'Anonymous|anonymous\.4open|TBD|SMBC|Nikko' || pdftotext supplement.pdf - | grep -nE 'Anonymous Author|anonymous\.4open|TBD|SMBC|Nikko'; then echo "FAIL: leftovers above" >&2; exit 1; fi

echo "== bundle"
B=_bundle
rm -rf "$B" arxiv_upload.tar.gz
mkdir -p "$B"
cp fx_text.tex "$B/"
sed -e 's|\.\./shared/|shared/|g' -e 's|\\bibliography{\.\./\.\./tex/bibliography/references}|\\bibliography{main}|' main.tex > "$B/main.tex"
# strip comments from the uploaded copy (arXiv shows the source); a trailing % is kept so line ends do not change
python3 - "$B/main.tex" "$B/fx_text.tex" <<'PYEOF'
import re, sys
for p in sys.argv[1:]:
    out = []
    for line in open(p, encoding="utf-8").read().split("\n"):
        if re.match(r"^\s*%", line):
            continue
        m = re.search(r"(?<!\\)%", line)
        if m:
            head = line[:m.start()]
            if not head.strip():
                continue
            line = head.rstrip() + "%"
        out.append(line)
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
PYEOF
cp main.bbl "$B/"
grep '^INPUT \.\./shared/' main.fls | awk '{print $2}' | sort -u | while read -r f; do
  t="$B/${f#../}"; mkdir -p "$(dirname "$t")"; cp "$f" "$t"
done
printf '{"process": {"compiler": "pdflatex"}, "sources": [{"filename": "main.tex", "usage": "toplevel"}]}\n' > "$B/00README.json"

echo "== test build of the bundle (no bibtex, as on arXiv)"
T=$(mktemp -d); cp -r "$B"/. "$T"/
( cd "$T" && pdflatex -interaction=nonstopmode main.tex > /dev/null; pdflatex -interaction=nonstopmode main.tex > /dev/null || true )
grep -q '^!' "$T/main.log" && { echo "FAIL: the bundle does not build" >&2; grep -A2 '^!' "$T/main.log" | head >&2; exit 1; }
echo "ok: bundle builds ($(grep -o '([0-9]* pages' "$T/main.log" | tail -1 | tr -d '('))"
rm -rf "$T"

tar -czf arxiv_upload.tar.gz -C "$B" .
echo "ok: arxiv_upload.tar.gz ($(du -h arxiv_upload.tar.gz | cut -f1), $(tar -tzf arxiv_upload.tar.gz | grep -vc '/$') files)"

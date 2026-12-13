# Handoff 2026-09-15 (session close): arXiv public-metadata update, then the remaining ECIR 2027 work

Read this first, then `docs/handoff_2026-09-15.md` §2-§4 (repositories, build/check/publish commands with success
lines, lessons), `docs/ecir_plan.md` (dated decisions) and `docs/audit_response_ecir_2026-09.md` rounds 11-12.
The session that wrote this ran 2026-09-14 to 2026-09-15; its scratchpad (audit reports) is gone.

## 1. State at close (verified 2026-09-15 unless marked)

| item | state |
|---|---|
| working branch | `ecir27` on private remote `dev` (souldrive7/odds-shift-slippage-dev), round 12 applied; CI green (4 jobs, node24 actions, no Node 20 warning) |
| submission copies | `publications/ecir/submission/ecir27_full_2026-09-15.pdf` sha256 e546fbd0…, `ecir27_supplement_2026-09-15.pdf` 9efcb7f8…; body ends on page 12; abstract 2,015 characters |
| anonymous mirror | source repo souldrive7/oddslip-anon-src (private) at df51787; author clicked Update; live main.pdf = e546fbd0…, README shows "Reviewer quick links" |
| EasyChair Submission 75 | title, keywords, topics, libraries (7 incl. pandas), datasets (14 incl. Corel16k001), models No, GPUs Yes, GenAI use: correct (09-14). **Abstract on EasyChair = round-11 text (superseded)**; **PDF on EasyChair = round-11 build uploaded 09-14 13:50 (superseded)** |
| public repository | `origin` = souldrive7/odds-shift-slippage, `main` = **fe70752** (2026-09-13 "docs: name no venue in the public repository"); local worktree `C:\dev\oss-main` is at **6162b16, one commit behind** (fe70752 touches docs/audit_response_2026-09.md, docs/handoff_2026-09-12.md, publications/ecir/{derive_from_arxiv.py,derive_supplement.py,main.tex,supplement.tex}) |
| tags / Zenodo | `v0.4.0`, `v0.4.1` (5ca000f, the arXiv v1 text); Zenodo v0.4.1 10.5281/zenodo.22721960, concept 10.5281/zenodo.22719148 |
| arXiv | the author reports v1 public as **2609.13810** (cs.IR, cross-list cs.LG), DOI 10.48550/arXiv.2609.13810. The arXiv export API returned no entry for `id_list=2609.13810` on 2026-09-15: **open https://arxiv.org/abs/2609.13810 first and check title, v1, date and categories** |
| CI e-mails of 09-13/14 | 13 runs failed on "SHA256SUMS.txt is stale"; fixed in workflow since e075faa; ecir27 now has `.githooks/pre-commit` (`git config core.hooksPath .githooks`, set in this clone) |

## 2. Task A (next session): arXiv metadata on the public `main`

Where: `C:\dev\oss-main` (branch `main`). First `git -C C:/dev/oss-main fetch origin` and fast-forward to fe70752;
never merge or cherry-pick anything from `ecir27` (its ECIR text stays private until 2026-12-07).

Placeholders found on 6162b16 (grep again after the fast-forward):
- `CITATION.cff:2` message "(arXiv identifier to be added once assigned)"; `CITATION.cff:49` notes "arXiv identifier and
  categories … to be added once assigned" → preferred-citation with `doi: 10.48550/arXiv.2609.13810`, arXiv URL,
  identifiers entry; keep the Zenodo concept DOI as top-level `doi`.
- `README.md:8` "2026. arXiv preprint (identifier to be added)." → arXiv id and links; citation section.
- `RELEASE_CHECKLIST.md:267`, `:315` (records "submit/8069900").
- `.zenodo.json`: check whether a related identifier for the arXiv DOI belongs there (it only affects a future Zenodo
  version).
- Historical records that mention `submit/8069900` (`docs/handoff_2026-09-12.md:8`, `docs/audit_response_2026-09.md:312`):
  dated records, keep the text; add a dated note if needed. TeX header comments "arXiv preprint (non-anonymous)" are
  descriptions, not placeholders. Do not change `publications/arxiv/*` (v1 frozen) or `publications/ecir/*` on main
  (replaced by the ECIR revision only after notification; `docs/audits/round10/r10_sync.md` §5).

Rules: metadata only; no paper text, figure, number or result change; `v0.4.1` is never retagged; creating a GitHub
release (which mints a Zenodo version through the webhook) or a new tag needs the author's decision first; regenerate
the manifest in the same commit (`python scripts/export_public_release.py`, then `--check` → "OK: N manifest
entries"); `python scripts/check_release_safety.py --root . --verbose` → "OK: 0 matches"; push to `origin main`; check
CI on the public repository (`gh run list --repo souldrive7/odds-shift-slippage --limit 1`). Public main has no
`.githooks`; run the manifest check by hand before every commit.

## 3. Task B (ecir27, before any further mirror export): anonymity guard for the new identifiers

`scripts/check_release_safety.py` (anonymous mode, pattern near line 104) matches the Zenodo DOIs, `8069900`, the
arXiv title and "reweighting-induced", but **not `2609.13810` nor `10.48550/arXiv`**. Add both to the identity
pattern on `ecir27`, and to the anonymity grep of `publications/ecir/make_ecir.sh` if it keeps its own list; then run
`make_ecir.sh`, the exporter (`--check` of the scan must stay clean) and commit with the manifest. The ECIR paper must
not cite the arXiv version (CFP 2026-09-14: preprints allowed, not cited).

## 4. ECIR 2027 open items (dates are hard)

| date | item | owner |
|---|---|---|
| 09-18 | IBIS 2026 form (one-pager from `publications/ibis/make_ibis.py`, author "後藤 晃郁（滋賀大学）") | author |
| by 09-21 | EasyChair abstract replaced once with `publications/ecir/submission/abstract.txt` (contains "0.784 (0.780 with the calibrator fitted on the validation period)", ends "…a small library.") | author (paste block in the 2026-09-15 conversation; regenerate from the file) |
| 09-26 | number freeze: no new macro afterwards | — |
| 10-02 | final `make_ecir.sh`; mirror re-export (`git fsck --full` in the export before force-push), author clicks Update | Claude + author |
| 10-03 | EasyChair PDF replaced with the final `submission/ecir27_full_<date>.pdf`; compare the downloaded PDF's page text (EasyChair rewrites the bytes, hashes differ); re-check the abstract | author |
| 10-05 | paper deadline 23:59 GMT | — |
| 12-07 | notification; then public main receives the ECIR revision, arXiv v2 errata (`r10_sync.md` §5 incl. round 11 additions), v0.5.0 release | — |

Not done, proposals only (audit round 12 P3): XGBoost PR #12549 clause in S8 (the new default weighted intercept breaks
Proposition 2's equal start unless the base margin is set), a customer-clustering bound for the Santander intervals
(needs rows per customer), the selection rule on Corel16k001 (new numbers: after the freeze only for v2), timezone-free
figure creation dates, shipping scrubbed .tex in the mirror, runtime table corrections in REPRODUCE.md, escaped `|` in
Markdown tables. Still open decisions: the CTR down-sampling citation (He et al. 2014, verify before citing; not
adopted so far); supplement PDF metadata names acmart (cosmetic).

## 5. Lessons from this session

1. EasyChair re-writes uploaded PDFs (metadata stripped): verify an upload by page text, never by hash.
2. A mirror export's `.git` can contain a corrupt loose object; `git fsck --full` in the export before `git push --force`.
3. Audit agents are wrong often enough to matter (a wrong model arm for 0.249; `chunked.py --out-dir` misread; a
   "3 vs 4 caps" miscount): recompute every finding before applying it.
4. A harness "destructive git" flag on a read-only agent was a false positive (`git show`); still check `git status`,
   `reflog` and the remote head before trusting the tree.
5. Adding main-text sentences needs offsets chosen before the build: page 12 has no slack (last text block y=666.6 pt).
6. The author wants results and proposals in Japanese, and for large audits a P0-P3 list with approval units before any
   file is changed.

## 6. Session-close checklist (done 2026-09-15)

Memory updated; this handoff and `docs/ecir_plan.md` committed with the manifest; `dev/ecir27` pushed and CI checked;
mirror live and verified; no background job running.

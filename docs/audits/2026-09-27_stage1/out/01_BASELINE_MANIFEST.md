# 01 Baseline manifest

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W0-01 Preservation Lead (`agents/w0_01_preservation/BASELINE.md`, `baseline.json`); verified by the integrator against its own read-only checks at start (HEAD, worktree list, sealed-folder mtimes agree).

**Integrator digest**
- Repository C:/dev/odds-shift-slippage, branch ecir27, HEAD 816b81a, clean; remotes dev (private) and origin (public); 9 tags; 27 local branches.
- Draft 13 = C:/dev/oss-d13 (branch d13, 627d2d7, clean); SHA-256 of main.tex, fx_text.tex, supplement.tex, supplement_extra.tex, main.pdf, supplement.pdf recorded; mock PDFs (d13_2026-09-25) recorded.
- 33 worktrees; 6 carry uncommitted changes (c57_2026-09-26/wt 6 lines; ecir27-held 4; ecir27-rpop 11; fx-run-v5 1; scratchpad wt_audit 3 staged; scratchpad wt_b 22). All are user assets: not cleaned, stashed or touched by Stage 1.
- prereg/*.md SHA-256 and git blob shas recorded; unregistered drafts (C55, C56, C57, PREREG_v7) hashed.
- Sealed folders: existence and mtime only. No worktree was created; Stage 1 wrote only under fable_stage1/.
- Re-verification procedure: section "Re-verification procedure" below; run at the end of Stage 1 (result recorded in 00_EXECUTIVE_SUMMARY).

---

## Full report (verbatim, w0_01_preservation/BASELINE.md)

# BASELINE — Stage 1 pre-work manifest (W0-01 Preservation Lead)

Captured: 2026-09-26T01:57:27Z (2026-09-26 10:57:27 +0900)
Repo: C:/dev/odds-shift-slippage — branch `ecir27`, HEAD `816b81a768310599289aa9dd2376f5e0bf679f13`, clean.
Purpose: prove the state of the project immediately before any Stage 1 agent touched anything,
so the same read-only commands can be re-run at the end of Stage 1 and compared.

## 1. Main repository
- Branch: `ecir27`
- HEAD: `816b81a768310599289aa9dd2376f5e0bf679f13`
- `git status --short`: (empty — clean)
- Remotes:
  - `dev` -> https://github.com/souldrive7/odds-shift-slippage-dev.git (fetch, push)
  - `origin` -> https://github.com/souldrive7/odds-shift-slippage.git (fetch, push)
- Tags: ecir27-abstract-frozen-2026-09-21, ecir27-baseline-2026-09-24,
  ecir27-c3-draft-base-2026-09-17, ecir27-pre-reconstruction-2026-09-17,
  ecir27-v3-baseline-2026-09-20, ecir27-v3-official-2026-09-20,
  ecir27-v5-freeze-text-2026-09-21, v0.4.0, v0.4.1

## 2. Local branches (27) — name, tip sha
c49code 3b70899, c54code 38b6cc9, c57-scratch 627d2d7, combined 96ec919, d13 627d2d7,
displays 3ffe4ab, e2-instacart-margin e51e7c3 (no worktree), e3-santander-custsplit 93e6d09,
e46-derived d7b3871, eb-runs 813121e, ecir27 816b81a (current, main worktree),
ecir27-audit 9cb521a, ecir27-bcand 18b185a, factorial fec0f79, fx-analysis fec0f79,
fx-mulan 34700a7, main d179237, regpop 88e914b, rewrites c754275, t3num-scratch 627d2d7,
trackw 72a0cbc, trackw-cuts aa707a2, trackw-fig 7e4c939, trackw-fx 1ce7a66, v5code e4c5c31,
v6code c60270c, v7code 8cfb0cd

## 3. Worktrees (33 total)

### 3a. Clean (27) — path [branch or "(detached)"] tip sha
- C:/dev/odds-shift-slippage [ecir27] 816b81a
- C:/dev/capsel-aw [detached] d070f8b
- C:/dev/capsel-extra [detached] 134b078
- C:/dev/capsel_run_2026-09-24/table3_2026-09-25/wt [t3num-scratch] 627d2d7
- C:/dev/fx-run [detached] 6d97d80
- C:/dev/fx-run-v6 [detached] 5f5e3b1
- C:/dev/oss-c49code [c49code] 3b70899
- C:/dev/oss-c54 [c54code] 38b6cc9
- C:/dev/oss-combined [combined] 96ec919
- C:/dev/oss-d13 [d13] 627d2d7
- C:/dev/oss-displays [displays] 3ffe4ab
- C:/dev/oss-e2-instacart-margin [eb-runs] 813121e
- C:/dev/oss-e3-santander-custsplit [e3-santander-custsplit] 93e6d09
- C:/dev/oss-e46-derived [e46-derived] d7b3871
- C:/dev/oss-factorial [factorial] fec0f79
- C:/dev/oss-fx-analysis [fx-analysis] fec0f79
- C:/dev/oss-fx-mulan [fx-mulan] 34700a7
- C:/dev/oss-main [main] d179237
- C:/dev/oss-regpop [regpop] 88e914b
- C:/dev/oss-rewrites [rewrites] c754275
- C:/dev/oss-trackw [trackw] 72a0cbc
- C:/dev/oss-trackw-cuts [trackw-cuts] aa707a2
- C:/dev/oss-trackw-fig [trackw-fig] 7e4c939
- C:/dev/oss-trackw-fx [trackw-fx] 1ce7a66
- C:/dev/oss-v5code [v5code] e4c5c31
- C:/dev/oss-v6code [v6code] c60270c
- C:/dev/oss-v7code [v7code] 8cfb0cd

### 3b. Dirty (6) — path, branch/detached+sha, dirty_lines, paths + diffstat (content never read)

1. **C:/dev/capsel_run_2026-09-24/c57_2026-09-26/wt** — c57-scratch @ 627d2d7 — 6 lines
   - M publications/ecir/fx_text.tex, main.tex, supplement.tex, supplement_extra.tex
   - M scripts/make_factorial_display.py
   - M tests/test_factorial_display.py
   - diffstat: 6 files changed, 147 insertions(+), 19 deletions(-)

2. **C:/dev/ecir27-held** — detached @ 95c8670 — 4 lines
   - M publications/ecir/main.tex
   - M publications/shared/make_fig_regime.py
   - ?? publications/shared/figures/fig_regime_ecir.pdf
   - ?? publications/shared/figures/fig_regime_ecir.png
   - diffstat (tracked): 2 files changed, 154 insertions(+), 238 deletions(-)

3. **C:/dev/ecir27-rpop** — detached @ f5975f2 — 11 lines
   - M REPRODUCE.md
   - M publications/ecir/main.tex
   - M publications/ecir/submission/SHA256SUMS.txt
   - M publications/ecir/supplement.tex
   - M publications/ecir/supplement_extra.tex
   - M publications/shared/figures/numbers.json, numbers.tex
   - A publications/shared/figures/tab_rpop_body.tex
   - M publications/shared/make_tables.py
   - M scripts/check_claims.py
   - M scripts/export_anonymous_mirror.py
   - diffstat: 11 files changed, 137 insertions(+), 10 deletions(-)

4. **C:/dev/fx-run-v5** — detached @ 0b26229 — 1 line
   - M artifacts/results/factorial_invocations.log
   - diffstat: 1 file changed, 1 insertion(+)

5. **.../scratchpad/wt_audit** — ecir27-audit @ 9cb521a — 3 lines (all staged)
   - M src/oddslip/__init__.py
   - A src/oddslip/audit.py
   - M tests/test_oddslip.py
   - diffstat (cached): 3 files changed, 141 insertions(+)

6. **.../scratchpad/wt_b** — ecir27-bcand @ 18b185a — 22 lines
   - M publications/ecir/main.tex, supplement_extra.tex
   - M publications/shared/figures/fig1a_decomposition_ecir.{pdf,png},
     fig1b_budget_ecir.{pdf,png}, fig2_mechanism_ecir.{pdf,png}
   - M publications/shared/figures/numbers.{json,tex}
   - M publications/shared/make_fig1.py, make_fig_mechanism.py, make_fig_regime.py, make_tables.py
   - ?? fig0_audit_ecir.{pdf,png}, fig4_scope_ecir.{pdf,png}, fig_regime_ecir.{pdf,png},
     make_fig_audit.py, make_fig_scope.py
   - diffstat (tracked): 14 files changed, 277 insertions(+), 308 deletions(-)

**Policy**: every one of these 6 dirty states is a user asset. None is to be cleaned, stashed,
committed, or overwritten by any Stage 1 agent. Re-verification (§9) checks that the same 6
worktrees show the same dirty_lines counts and paths at the end of Stage 1 — an increase, a
decrease, or a new dirty worktree is a finding to report, not to silently fix.

## 4. Draft 13 (`C:/dev/oss-d13`, branch d13, HEAD 627d2d7)

| file | sha256 | size | mtime |
|---|---|---|---|
| publications/ecir/main.tex | 5698b5ec985294c8fd2657ded0e546aeca698f8baef4e85a5e1be28abb0c29c5 | 41874 | 2026-09-25 19:13:22 +0900 |
| publications/ecir/fx_text.tex | 6738a87cffd970242b3ce21ea18ca7010cf651db0bd68811ecb3d0c21ab9c735 | 5752 | 2026-09-25 18:59:04 +0900 |
| publications/ecir/supplement.tex | 59fd013503eb65ec43077f36c90ab54a7f4c876f0a06a93dc02fa2cc9728f90f | 141320 | 2026-09-25 19:12:22 +0900 |
| publications/ecir/supplement_extra.tex | f380b98ea7dafaa331f85bc2c952b28e42305bcf5f51589f07481eed0f0a057e | 105237 | 2026-09-25 19:12:22 +0900 |
| publications/ecir/main.pdf | 200cfc6e2361540be001c139e78b933e741c097f63a4a2bc5296c8c684902cf5 | 676921 | 2026-09-25 19:17:12 +0900 |
| publications/ecir/supplement.pdf | d06fdc2eb6be874180201da7c2f9b0a1d9c6619bd79ad40122c0efbb9457dcaf | 795790 | 2026-09-25 19:17:27 +0900 |

## 5. Mock PDFs (`C:/dev/capsel_run_2026-09-24/d13_2026-09-25/`) — hypothetical fills, not results

| file | sha256 | size | mtime |
|---|---|---|---|
| main_v6same.pdf | c45c1b960ee5d3e1eb6c1c5709da1bcc22adf3037a7a75590f55697873efbe1b | 722693 | 2026-09-25 19:17:40 +0900 |
| main_v6diff.pdf | 7583df7dbc865a06c5733fef78b7d5683239a7f1e922073ea3b7ce32377958bc | 722559 | 2026-09-25 19:17:40 +0900 |
| supp_v6same.pdf | ddc2439140a80806866b135966f08f019a454be424b4f363f1e5b91c58b30c5e | 850195 | 2026-09-25 19:17:40 +0900 |
| supp_v6diff.pdf | 17a62e7079c37f10b21155623c1022a60682bfebc64e1f34df909215edfcbc26 | 850714 | 2026-09-25 19:17:40 +0900 |

## 6. Registrations (`C:/dev/odds-shift-slippage/prereg/*.md`)

`git status --short` on the repo is clean, so these files on disk are byte-identical to the
HEAD blobs listed alongside them.

| file | sha256 | git blob sha (HEAD) | size | mtime (filesystem) |
|---|---|---|---|---|
| PREREG_v1.md | f4cc12e1091e9a97d2d1f779dc4bd5c2372919842935e05ab2f0f3ebb33b9716 | b79a095cef8d329fff520a727c9f369ec960cbf6 | 13004 | 2026-09-16 00:10 |
| PREREG_v2_capsel.md | 75c75c5076e389183c7c01b36d4209de26578b091495fb93933168330e3774e5 | ceeb3a57f175c7e4c88f66d1acc028540893e1e6 | 9694 | 2026-09-18 00:11 |
| PREREG_v3_rpop.md | bcab5c190961f8e363876e0e4feaa85664b887ac764df5cb6c489775bae85042 | 3e0f0cdce0e0562b935cfdd3d0304c7c3a3ba76c | 13157 | 2026-09-24 20:08 |
| PREREG_v3_rpop_ADDENDUM_instacart.md | 5a3dd655be16f8a3ab5d067f1944ed4b4115453ad50b58a65f8956fd5db09ecb | 79a9b728e302e53fe3d9995079f74e2092a90a69 | 3090 | 2026-09-24 20:08 |
| PREREG_v4_factorial.md | b8d81adc46bc86f5ed1757530167a6762ce5d37a9ab1c9037b1ab6ec6c2b6aa6 | 209d9fef3ff462f144076cb942f405ea2d05e2ef | 10362 | 2026-09-24 22:58 |
| PREREG_v5_factorial.md | fe408c48e81b3f27005c3bc65e960bf6b4450e1d811dd8285da10ef9256f170b | 952ca8dc48a2cc5403b243763c286ff2f0195952 | 5441 | 2026-09-25 06:54 |
| PREREG_v6_factorial.md | 6afb702f30db257ebc3d6dc68d7e4d8f074eab737333dbd1d213fd326026472e | 84a707d01aeb55f47819089f9ad57a0c136dca66 | 10157 | 2026-09-25 12:55 |
| deviations.md | cc2c6d86de52fe6e4c3aebe545a5995d7713643a6341f60b5af7697c3643ef6a | 0e5f75ebdf9ab61e6f92bd83b944d8f2e40d0537 | 100718 | 2026-09-26 09:32 |

### Unregistered drafts (`C:/dev/capsel_run_2026-09-24/`)

| file | sha256 | size | mtime |
|---|---|---|---|
| C55_draft.md | d18e2195cdecd39b877e279700783031a8a0531187220cc4faacca33e723ff4b | 1753 | 2026-09-25 18:58:57 +0900 |
| C56_draft.md | e622c753cfdc1348e5143eea2f86962df627a376e17b39523718573e1a8f8187 | 3477 | 2026-09-26 09:23:58 +0900 |
| C57_draft.md (withdrawn) | bf10927b5a1e2702eb07e74e9827c642ca783e58d61d7f196149b4e53bc813ed | 4638 | 2026-09-26 09:18:25 +0900 |
| PREREG_v7_factorial_DRAFT.md (withdrawn, never to be registered) | 1098e49dd8b5952b0e9e6dbe57b83decf8a410bfedac84e97b7ae7d3a8c33fa5 | 5750 | 2026-09-25 20:09:35 +0900 |

## 7. Briefing sources (`C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/`)

| file | sha256 | size |
|---|---|---|
| figures.json | 6621308cd471f33883cb09be9f7b84cb328cb85e441c5835db7a16cc179cb5dc | 4076 |
| overview.json | 2f6ba92080d837785278c0bd1a561b2d84b9d38327002d88695237d2702d4c3b | 22621 |
| overview_2026-09-25.json | 6ed978a0068e512d024e7a80a1cee4e62dbec575245f8ecb80bf1aa4ee661f0c | 17213 |
| units_1.json | 87393b9b9616a8cc1a28130a084c7c441c3572d42d7aea9160d10723ed3bb997 | 42854 |
| units_2.json | 71d34e84fe8707b60cbb7756730eb95c90e99d7c48b87e86e71aa12fa1177dad | 54094 |
| units_3.json | ff63386b5c0467a7f36157ffdd6369c0d65322ee48eda1262f397422c5e5f06c | 40505 |
| units_4.json | c41fcc6e0fe52facb417740268ed883007e08a8b06edeb1d181bfcbd3461c623 | 82618 |
| build_briefing.py | 4a9289a369b3836b76f7a9ce739b62b61643bd405cfd945942610fe396a9608f | 3315 |

(also present in that folder, not requested for hashing: `FABLE_BRIEF.md`, `annotate_schema.md`,
`briefing_template.html`, `pages/` dir — noted for completeness, not hashed.)

## 8. Sealed folders — existence + mtime ONLY (contents never opened, listed, or hashed)

| path | exists | mtime |
|---|---|---|
| C:/dev/capsel_run_2026-09-24/fx_results | yes | 2026-09-25 07:00:41 +0900 |
| C:/dev/capsel_run_2026-09-24/fx_logs | yes | 2026-09-25 12:57:52 +0900 |
| C:/dev/capsel_run_2026-09-24/fx_display_real_partial | yes | 2026-09-25 07:27:19 +0900 |
| G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial | yes | 2026-09-24 23:09:48 +0900 |
| C:/dev/msc-thesis/experiments | yes | 2026-09-24 22:04:00 +0900 |

## 9. `fable_stage1/` output area at capture time

- `ADDENDUM_CLAUDE_2026-09-26.md` — 9590 bytes
- `packs/COMMON_RULES.md` — 5576 bytes
- `STAGE1_KICKOFF_GPT.md` — 25881 bytes
- `agents/`, `incidents/`, `out/` — present, empty at capture time
- `agents/w0_01_preservation/` — created by this report (did not exist before)

## 10. Repo-root markers

- No `AGENTS.md` or `CLAUDE.md` at the repository root (expected — confirmed absent).
- `.claude/settings.local.json` exists (75 bytes); `.claude/worktrees/` directory also present.

## 11. Worktree safety assessment

Creating a new worktree right now would be mechanically safe (no lock conflicts across the
existing 33). It is not needed, and the approved Stage 1 plan does not use one: every agent's
output goes to `fable_stage1/agents/<name>/`, a plain directory outside git. W0-01 created no
worktree and made no git writes to produce this manifest.

## Re-verification procedure (run at the end of Stage 1)

All commands are read-only. Run from Git Bash (or `git -C <path> ...` from anywhere).

1. Repo state unchanged except for what Stage 1 was authorized to change:
   ```
   git -C "C:/dev/odds-shift-slippage" branch --show-current
   git -C "C:/dev/odds-shift-slippage" rev-parse HEAD
   git -C "C:/dev/odds-shift-slippage" status --short
   git -C "C:/dev/odds-shift-slippage" remote -v
   git -C "C:/dev/odds-shift-slippage" tag
   ```
   Expect: branch `ecir27`; HEAD equal to or a fast-forward descendant of `816b81a768310599289aa9dd2376f5e0bf679f13`
   only if Stage 1 was authorized to commit (if not authorized, HEAD must be identical);
   `status --short` empty unless Stage 1 explicitly wrote to this worktree; remotes and tag
   list identical (Stage 1 does no git writes per COMMON_RULES.md §1).

2. Every worktree still resolves and no *other* worktree became dirty:
   ```
   git -C "C:/dev/odds-shift-slippage" worktree list
   ```
   then for each of the 33 paths in §3: `git -C "<path>" status --short | wc -l` — must equal
   the baseline count in §3a/§3b for every path NOT explicitly authorized for Stage 1 writes.
   The 6 dirty worktrees in §3b must show the *same* dirty_lines and the *same* paths (user
   assets preserved, not touched).

3. Draft 13 and mock PDFs unchanged (unless Stage 1 was authorized to edit draft 13, in which
   case only the authorized files should differ):
   ```
   sha256sum "C:/dev/oss-d13/publications/ecir/main.tex" \
     "C:/dev/oss-d13/publications/ecir/fx_text.tex" \
     "C:/dev/oss-d13/publications/ecir/supplement.tex" \
     "C:/dev/oss-d13/publications/ecir/supplement_extra.tex" \
     "C:/dev/oss-d13/publications/ecir/main.pdf" \
     "C:/dev/oss-d13/publications/ecir/supplement.pdf"
   sha256sum "C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6same.pdf" \
     "C:/dev/capsel_run_2026-09-24/d13_2026-09-25/main_v6diff.pdf" \
     "C:/dev/capsel_run_2026-09-24/d13_2026-09-25/supp_v6same.pdf" \
     "C:/dev/capsel_run_2026-09-24/d13_2026-09-25/supp_v6diff.pdf"
   ```
   Compare against §4/§5. The mock PDFs in particular must be byte-identical (they are inputs,
   never outputs, of Stage 1).

4. Registrations unchanged (Stage 1 agents must never edit `prereg/`):
   ```
   git -C "C:/dev/odds-shift-slippage" ls-tree HEAD prereg/
   sha256sum "C:/dev/odds-shift-slippage/prereg/"*.md
   ```
   Must match §6 exactly (both blob shas and file sha256s) unless a human explicitly registered
   a new version, which is outside any Stage 1 agent's authority.

5. Unregistered drafts and briefing sources — record any change, do not assume it is wrong,
   but flag it (these can legitimately be edited by design/content agents in Stage 1, unlike
   `prereg/`):
   ```
   sha256sum "C:/dev/capsel_run_2026-09-24/C55_draft.md" "C:/dev/capsel_run_2026-09-24/C56_draft.md" \
     "C:/dev/capsel_run_2026-09-24/C57_draft.md" "C:/dev/capsel_run_2026-09-24/PREREG_v7_factorial_DRAFT.md"
   sha256sum "C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/"*.json \
     "C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/build_briefing.py"
   ```

6. Sealed folders still only checked for existence/mtime (never opened) — confirm no Stage 1
   agent's report or diff references their contents:
   ```
   for p in "C:/dev/capsel_run_2026-09-24/fx_results" "C:/dev/capsel_run_2026-09-24/fx_logs" \
     "C:/dev/capsel_run_2026-09-24/fx_display_real_partial" \
     "G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial" \
     "C:/dev/msc-thesis/experiments"; do stat -c%y "$p"; done
   ```
   Compare mtimes to §8 — an mtime change on a sealed path with no corresponding authorized
   process run is itself a finding (something wrote there).

7. `fable_stage1/agents/` should now contain one subfolder per Stage 1 agent, each with its own
   report — confirm no agent wrote outside its own folder:
   ```
   find "C:/dev/capsel_run_2026-09-24/fable_stage1/agents" -maxdepth 1 -type d
   find "C:/dev/capsel_run_2026-09-24/fable_stage1/agents" -type f
   ```

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/odds-shift-slippage (git branch/HEAD/status/remote/tag/branch -vv/worktree list — metadata only)
- C:/dev/capsel_run_2026-09-24/c57_2026-09-26/wt, C:/dev/ecir27-held, C:/dev/ecir27-rpop,
  C:/dev/fx-run-v5, scratchpad/wt_audit, scratchpad/wt_b (git status --short + git diff --stat only)
- C:/dev/oss-d13/publications/ecir/{main.tex,fx_text.tex,supplement.tex,supplement_extra.tex,main.pdf,supplement.pdf} (hash/size/mtime only)
- C:/dev/capsel_run_2026-09-24/d13_2026-09-25/{main_v6same.pdf,main_v6diff.pdf,supp_v6same.pdf,supp_v6diff.pdf} (hash/size/mtime only)
- C:/dev/odds-shift-slippage/prereg/*.md (hash + git ls-tree + filesystem stat, listing only)
- C:/dev/capsel_run_2026-09-24/{C55_draft.md,C56_draft.md,C57_draft.md,PREREG_v7_factorial_DRAFT.md} (hash/size/mtime only)
- C:/dev/capsel_run_2026-09-24/briefing_2026-09-26/ (ls + hash of *.json and build_briefing.py only)
- C:/dev/capsel_run_2026-09-24/fx_results, fx_logs, fx_display_real_partial,
  G:/.../eb_results/factorial, C:/dev/msc-thesis/experiments (existence + mtime only — never opened)
- C:/dev/capsel_run_2026-09-24/fable_stage1/ (file listing only)
- C:/dev/odds-shift-slippage root listing, .claude/ listing

## Sources NOT read
- Contents of any file inside the 5 sealed folders in §8 — BLOCKED by COMMON_RULES.md §2 (FORBIDDEN), not attempted.
- Content of the 6 dirty worktrees' modified files (only status/diffstat read) — NOT ACCESSED, deliberately, per task instruction to record diffstat only.
- `fable_stage1/pages/` subdirectory contents under briefing_2026-09-26 and out/ subfolder contents — NOT ACCESSED, out of task scope.
- Remote GitHub state (only local git metadata was read) — NOT ACCESSED, not requested.

## Forbidden areas
Not opened, listed, grepped, previewed, or hashed: fx_results/, fx_logs/*.json and analysis_*.log,
fx_display_real_partial/, the eb_results/factorial Drive path, C:/dev/msc-thesis/experiments/**
factorial-named folders, or any Santander/bookmarks/Instacart result of PREREG_v4/v5/v6. No near-misses.

## Confidence
High — every figure above comes directly from a read-only command run in this session
(sha256sum/git status/git ls-tree/stat/ls/find); nothing is inferred or copied from memory notes.

## Biggest concern
The 6 dirty worktrees are real, uncommitted user work that no Stage 1 agent may touch, clean,
or overwrite; the biggest risk to this baseline's usefulness is a later agent running `git
worktree remove`, `git stash`, or any cleanup pass across `C:/dev/*` without reading this file
first, which would silently destroy exactly the state this manifest exists to protect. The
re-verification procedure in this file should be run by whichever agent or human closes out
Stage 1, before any worktree pruning is considered.

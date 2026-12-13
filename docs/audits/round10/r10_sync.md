# Round 10: consistency audit across ecir27, submission, anonymous mirror, public main and arXiv v1

Read-only audit of HEAD `d114bed` (branch ecir27, clean tree), 2026-09-14. Nothing was edited, committed or pushed in any repository. The only files written are scratch copies: a `git archive` copy, a fresh mirror export and the abstract text regenerated into a scratch folder.

## 0. What was checked, and passed

| Check | Result |
|---|---|
| `main.pdf` = `submission/ecir27_full_2026-09-14.pdf` = mirror `publications/ecir/main.pdf` | equal, sha256 `37a5d846…` |
| `supplement.pdf` = submission copy = mirror copy | equal, sha256 `722aea32…` |
| `submission/SHA256SUMS.txt` | matches both copies |
| `title.txt`, `abstract.txt`, `keywords.txt` | byte-identical to `make_abstract.py` output regenerated from `main.tex` (1,952 chars, 325 words) |
| `numbers.tex` ↔ `numbers.json` ↔ result JSON | `verify_numbers.py` on a `git archive HEAD` copy: OK, regenerated `figures/` identical to the tracked files, no hand-typed numbers |
| Mirror is current | a fresh `export_anonymous_mirror.py` of HEAD is identical to `mirror_test` (`diff -r` empty); the private source repo's `SHA256SUMS.txt` (commit f6e0eb8, "Anonymous") and the **live** anonymous.4open.science `SHA256SUMS.txt` both equal `mirror_test` |
| `check_release_safety.py` | OK, 240 files |
| `check_result_provenance.py` | OK, 48 result files, 46 ledger lines |
| `build_primary_arrays.py --check` | OK, 46 lines |
| `export_public_release.py --check` | OK, 264 entries |
| Page count, body end | body ends p. 12 (`end:body`); main 15 pages, supplement 15 pages, S1–S9, Tables S1–S32, Fig. S1 present |
| arXiv sources on ecir27 | `publications/arxiv` and `full-paper` unchanged since v0.4.1 |
| Public main | still `6162b16`, clean; no ECIR revision content (its `publications/ecir/` is the v0.4.1-era copy, see §5) |

Spot checks against numbers.json and the result JSON: about 45 values, all consistent. All are macros, so what was checked is each prose claim built on them.

- **Table 1 caption:** ceiling gaps 0.003/0.005/−0.001/0.004 (all ≤ 0.005). Deployment bound 0.007 on the two boosted pairs. The repeat-purchase baseline 0.303 is above every Instacart rung.
- **Section 3 (Santander):**
  - 23% / 20.3±2.3 odds share, inversion 5%, intercept-only rung 90%, repair 97%, ties 3%.
  - b_j/ln w_j median 0.98 over 5 labels, 19 not identified (5+19=24).
  - The 0.024 and 0.017 intervals; NDCG 0.204→0.833 against 0.850.
  - Dead labels: W 0.776→0.434, all three dead labels in the top 7 of 100% of rows. "Each within 0.01 of its ceiling" (0.784/0.786, 0.828/0.831, 0.819/0.822).
  - Raw margin resolves 100.0% of tied cells; per-label map 0.802 vs 0.785.
- **Section 3 (Instacart):** 19.4% of cells at 1.0 and every row has ≥ K of them (`IStieRowsGeK` = 100). Unweighted model 0.131→0.250.
- **Cap sweep:**
  - Budget 0.9–15.0 nat against ln w up to 15.9. Over-correction 7.0→1.1 nat.
  - c=5: 0.718→0.806. At c=0.3 per-label iso is the worst rung (0.556 < 0.626 inversion < 0.634 raw). It is best at 3 of 5 Santander caps (`make_tables` compares every ladder rung, consistent with the S17 caption).
  - Santander twin within 0.001 at c=5 with CI [−0.001, +0.001], ahead at the other 4 caps. Instacart twin ahead at 3 caps by +0.036 to +0.127, 3 of 3 CIs above zero.
  - XGBoost: odds share 22%, 14.1% of cells at 1.0, repair 0.784; twin gap 0.001 at c=5 with CI [−0.002, +0.001], ahead at 2 caps. So "matches or beats" in Contribution 2 holds.
- **Three learners:** MLP odds shares 98% and 113%. Instacart MLP AUC 0.424 vs 0.836; inversion 0.008→0.070, past the unweighted twin (0.056); repair 0.081.
- **Section 4:** delicious 0.419→0.001 and Corel5k 0.236→0.000, both below popularity (0.218 / 0.166). Repaired 0.434 / 0.244, at or above the unweighted model under the same calibrator (0.434 / 0.241). Collapse on corel5k, delicious, genbase, 8 of 55 cells. genbase what-if 0.927 vs trained 0.868. 3 datasets hurt, 2 with CI. The selection rule fails in 6 of 110 cells; the shared map in 9.
- **Limitations:** √r gives 0.688 raw (0.3% of cells at 1.0), 10r gives 0.036 (34.8%), repaired 0.806 / 0.772. Retrained raw 0.111. Seed ranges 0.032 / 0.002. Tuned pair at T*=200: 0.078 raw, repair 0.249, 22.2% / 25.1% vs 19.4% at 1.0. Twin at c=5: 0.287, 0.016 below the baseline.
- **Cross-references:** theorem numbers (Remark 1, Proposition 1, Corollary 1, Lemma 1, Proposition 2, Corollary 2, Remark 2) match the supplement's hard-coded references. Every `Supp.` pointer in the main text lands in the right S-section or table.
- **Macro names in the docs:** every macro pattern named in README, REPRODUCE, DATA and code/README resolves to a numbers.json key. The only three that did not match are template notation: `\n{…}{rung}{…}`, `\ntuned{…}T{…}` and RELEASE_CHECKLIST's `\nXxx`.

## 1. Paper text vs numbers and result JSON

- **FIX-NOW. `publications/ecir/main.tex:154`, Figure 2 caption: "near 100% sit Santander LightGBM at c=5 and the Instacart MLP".**
  - Recomputed with the plotting logic of `make_fig_regime.py` (lines 82–137, run without drawing): Santander c=5 is **98.1%**, Instacart MLP is **129.1%**.
  - The MLP is the one marker **above** 100%, which is exactly what the preceding sentence ("Above 100% the inverted model overtakes its twin") and Section 3 (`main.tex:160`, "past the unweighted twin") say.
  - Other plotted points: −87.6% to +12.5%. Omitted: Instacart c=2 and c=5, and the Santander MLP (1 identifiable label), as the caption says.
  - The wording came in with round 9 (d756c26, "the two filled markers near 100%") and d114bed shortened it.
  - Suggested fix: "near 100% sits Santander LightGBM at c=5; above it, the Instacart MLP".
- **FIX-NOW (supplement, minor). `publications/ecir/supplement.tex:294`, Table S18 caption (inherited from `arxiv/supplement.tex:301`): "no unweighted capped arm was trained on Instacart ('--')".**
  - In the ECIR supplement that arm exists (Table S27, S8). S8 (`supplement.tex:460`) reads the claim as "Table S18 has no unweighted capped arm", so the two do not contradict each other, but the caption statement as written is false for this version.
  - Fix: a one-line `s.replace` in `derive_supplement.py` (the Figure 3→2 replacement is at line 54), e.g. "(capped unweighted twins: Table S27)".
- No other number disagreement found.

## 2. Documents describing an earlier state

- **FIX-NOW (ships in the mirror). The figure-script docstrings describe Figure 2 before d114bed (half-width panels side by side).**
  - `publications/shared/make_fig1.py:30-31`: "panel B alone at half width (fig1b_budget_ecir.pdf, placed beside the inversion-regime figure)".
  - `publications/shared/make_fig_regime.py:19-20`: "half the LNCS text width … placed beside the step-budget panel".
  - Both panels are now stacked at full width (`figsize=(4.8, 1.9)`).
- **FIX-NOW (ships in the mirror; anonymity). `publications/shared/make_fig1.py:294`, comment: "ECIR: … ; arXiv: below the saturation notes".**
  - This names the other version inside a shipped file. It is the same class of leak that round 7 fixed and that commit 1333ebc said was gone. `check_release_safety.py --anonymous` does not catch a bare "arXiv:" in a comment.
- **FIX-NOW (ships in the mirror; wording the paper corrected). README.md still carries phrasings the paper withdrew in rounds 3–4.**
  - `README.md:162` "The fallback, not the calibrator, decides the sign". The paper now says "decides between dead-label takeover and repair" (P1-1).
  - `README.md:164` "A shared (pooled) map repairs nothing beyond tie resolution". The paper now says "can change the ranking only through ties" (R1 9).
  - In the mirror these are `README.md:153` and `:155`. The hand-typed numbers in that README section (0.784/0.786, 0.434/0.828/0.776, 0.001→0.050, 0.028, 0.053, 0.146, 8 of 55) all match macros.
- **FIX-NOW (ships in the mirror). REPRODUCE.md uses arXiv figure and table numbering.**
  - "Fig. 1A …" at lines 120, 121, 130, 131; "Fig. 1B … points" at lines 125, 135. In the ECIR paper Figure 1 has no panels and "1B" is Figure 2A.
  - "compact Table 2" at line 170; the ECIR main text has no Table 2.
  - Mirror lines: 119, 120, 124, 129, 130, 134, 169. The global rewrites do not touch these.
  - Also README.md:204 maps make_fig1.py to "Fig. 1" only (it also makes Fig. 2A). NOTE.
- **FIX-NOW (private record). docs/ecir_plan.md has no entry for d114bed.**
  - Its latest Figure 2 description is `docs/ecir_plan.md:153-157`: "equal printed height (139 pt); panel A labels 4 of its 6 caps", plus 128-129 "step budget (A) beside the inversion regime (B)".
  - `docs/audit_response_ecir_2026-09.md:523` (round 9 table) says the same.
  - Add a dated line: stacked full width, all six caps labelled, [!t], restatements trimmed.
- **NOTE (acceptable).**
  - REPRODUCE.md:159 and code/tuned_curve.py:2,70 reference `docs/ecir_plan.md`, which the mirror does not ship. The exporter reports this; it is not identifying.
  - `check_result_provenance` counts 48 "result files" while `canonical/` holds 57 JSON. Every one of the 57 is named in REPRODUCE (xgb and t200 through brace patterns), so "every result file" holds.
  - File and line counts are current: 54 run_meta, 46 ledger lines, S1–S32, S17/S18, S22, S28–S32.
  - Title and running head are consistent in main.tex, pdftitle, title.txt and the supplement title.

## 3. Submission copies

All match (§0). Nothing to fix. After any FIX-NOW edit to main.tex (Figure 2 caption) the PDFs change: `make_ecir.sh` must be re-run, then submission/ and SHA256SUMS are regenerated, and the mirror re-exported and re-pushed.

## 4. Mirror and anonymity

- PDFs equal the submission copies. The live mirror equals the current export.
- Identity grep over the mirror (author name, institution, handle, ORCID, Zenodo, Claude, Codex, OpenAI, GitHub owner, local paths, `C:/`, `/Users/`, "sould", "thesis"): **clean**, except the make_fig1.py:294 "arXiv" comment above.
- "arXiv" also appears in docs/dead_label_survey.md, in instacart_tuned_curve.json and in the reference list, but only as citations of other papers (e.g. arXiv:2411.04276). That is fine.
- "cpu_pod", "GPU host" and "second machine" appear; not identifying.
- **NOTE.** Mirror `supplement.pdf` metadata has Creator "LaTeX with acmart … Association for Computing Machinery". The supplement is typeset in acmart (the arXiv class) while main.pdf is LNCS. This was recorded as cosmetic in round 1 (AC 8), but it hints at an ACM-format sibling version. Optional: set `pdfcreator` in derive_supplement.py.
- **NOTE.** The pervasive `if ECIR else …` branches in the four shipped figure scripts reveal that a non-ECIR variant of the figures exists, without naming it.

## 5. arXiv v1 (v0.4.1) and public main: changes for notification (do NOT change now)

### FIX-AT-NOTIFICATION, arXiv v2 errata (v1 file:line in `git show v0.4.1:publications/arxiv/...`)

1. **`supplement.tex:88`** `\begin{figure*}[H]`: Figure S1 is missing from the built supplement and the uploaded `anc/supplement.pdf`. Change to `[t]` (known).
2. **Supplement has no proof of Corollary 1** (ECIR round 7 #9 added one).
3. **`main.tex:89` (abstract):**
   - "has not been measured" is too broad beside Caplin (round 3 P0-3).
   - Slippage is defined as "the gap between the promised shift and the realized one", unlike the body's loss share (round 8 #6).
   - "beyond the reach of any separable map" lacks "of the stored probabilities"; the raw-margin arm recovers most of the residue (round 1).
   - "therefore pays" states an association as a consequence (round 4 R1 7).
   - "has not been measured" with a compound subject (round 8 F3 #4).
   - "hurts where positives are scarce" -> "hurts some unweighted models on small calibration splits" (round 4 A6; added in round 11).
   - "loses more than half of its MAP@K" -> "falls below half of its unweighted MAP@K" (wording, same count; round 11 B5).
   - "but only if labels without calibration positives are mapped to their prior rather than passed through": exclusion repairs as well (0.785 vs 0.784); only the identity fallback fails (round 11 A1).
   - "which a cap sweep confirms": Proposition 2 holds by construction; dropped (round 4 A8; added in round 11).
   - "on delicious and Corel5k the same repair returns it to the unweighted level": only the default LightGBM reaches it (round 11 A2).
4. **"Decides the sign" wording** (round 3 P1-1): `main.tex:109` "the repair that travels" and "the fallback that decides the sign"; `:222` paragraph title "The fallback decides the sign."; `:295` "decides its sign".
5. **`main.tex:109` and `:127`** "repairs nothing beyond tie resolution" (round 4 R1 9).
   - Also `main.tex:109`: "The collapse and its repair reproduce on 11 MULAN benchmarks and 5 learners" -> collapse in 8 cells, repair on delicious and Corel5k for the default LightGBM, not for XGBoost on genbase (round 4 A5, round 11 B2/A2).
   - Also `main.tex:108`: heading "A step budget that makes the account falsifiable" -> "bounds the realized shift" (round 4 A8; added in round 11).
6. **`main.tex:144`, Lemma 1:** "tie near one and lose their order across those leaves" is stronger than the proof (round 4 Codex 2).
7. **`main.tex:153`, Proposition 2:** "the analytic inversion … overshoots the label-free shift by at least ln w_j − Tηc" reads as a pointwise ranking bound (round 3 P0-2). Also `\hat\pi_j` is used and never defined (round 9 m4).
8. **`main.tex:160`, Corollary 2:** the float32 rounding and "order them only by label index" are not proven (round 4 Codex 3).
9. **`main.tex:167`:** slippage defined as the shift gap (same issue as item 3).
10. **`main.tex:218` and `supplement.tex:285` (Table S7 caption):** "level with" at c=5 is inferred from rounding; ECIR uses "within 0.001" plus the paired interval (rounds 1, 2, 8 #9). The caption also says "canonical" three times (round 2 R3 7).
11. **`main.tex:279`, Recipe (1):** "rank-neutral by Cor. 1(a)" is ideal-case only and no common-weight arm was trained (round 8 #7). **`:280`** "which nothing post hoc can repair" needs "of the stored probabilities" (round 1).
12. **`main.tex:295`, Conclusion:** "a label-specific weight bought nothing" — the ECIR version needed the twin paired intervals to support this (round 4 Codex 6).
13. If v2 adopts the ECIR evidence: XGBoost pair, twins with intervals, raw-margin arm, seeds, Corel16k, tuned pair, four metrics. That is new numbers, so it is a decision, not an erratum.

### FIX-AT-NOTIFICATION, public main (`C:\dev\oss-main`, 6162b16)

- **`README.md:27`** "Conference version … (venue named after notification)": name ECIR 2027. The ECIR title differs from the arXiv title.
- **`README.md:35`** "# 4 tests": ecir27 has 8.
- **`CITATION.cff`:**
  - version 0.4.1, and the message "arXiv identifier to be added once assigned" (also README:7 "identifier to be added") — fill in once assigned.
  - ecir27 has version 0.5.0 with date-released still 2026-09-12 and no v0.5.0 DOI; per ecir_plan.md:16-19 these, the v0.5.0 DOI and preferred-citation are updated at release.
- **NOTE (existing, not from the revision):** public main has shipped `publications/ecir/main.tex` and `supplement.tex` since 711fcbe (an ancestor of v0.4.1). It is an "anonymised LNCS version" with the arXiv title, the XXXX URL, `README.md:197` and `.github/copilot-instructions.md:9`. The venue is not named, and the submitted title and running head differ, so the anonymity checks correctly block the old title. Replace it at notification with the ECIR revision (branch merge).

## 6. For a new session

- **Pending edits (FIX-NOW above).** Order: Figure 2 caption (main.tex:154) and the S18 caption (derive_supplement.py) → `make_ecir.sh` (body must stay on p. 12; the Figure 2 float is `[!t]`) → figure docstrings and make_fig1.py:294 comment → README.md 162/164 wording → REPRODUCE figure numbering → ecir_plan d114bed entry → commit → `export_anonymous_mirror.py --with-pdfs --anon-url https://anonymous.4open.science/r/oddslip-anon-src-6419` → force-push to souldrive7/oddslip-anon-src → **author clicks Update** on anonymous.4open.science → verify the live SHA256SUMS.txt (the API path used: `/api/repo/oddslip-anon-src-6419/file/SHA256SUMS.txt`).
- **Untracked `tools/audit/`** (created 19:39–19:40, after d114bed): README.md, codex_prompt_template.md, llm_audit_*.py. Presumably from another session. Not shipped (not allowlisted), but decide whether to commit or delete it. `export_anonymous_mirror.py` only refuses dirty *shipped* files.
- **EasyChair Submission 75:**
  - Registered 09-12 with the old title and abstract.
  - At the 10-03 upload: title (title.txt), abstract (abstract.txt, changed), GPUs = yes.
  - Abstract deadline 09-21: decide whether to update title and abstract before then (ecir_plan says at upload).
- **Dates:** freeze 09-26, final build 10-02, upload 10-03, paper deadline 10-05, notification 12-07. ecir27 is never pushed to origin before 12-07. No tag, Zenodo record or arXiv v2 before then.
- **Fragile steps:**
  - make_ecir.sh rewrites supplement.tex, the submission/ copies and the abstract text, and needs a re-export afterwards.
  - The page-12 limit depends on `\textfloatsep` 4pt (author decision A).
  - A near-boundary float can need four or more LaTeX passes.
  - The forced reboot NUL-filled generated table bodies once; a check was run then.
  - CI on the dev remote was red unnoticed once; check it after each push.
  - Codex quota was exhausted until 09-17.
  - TaskStop kills only the wrapper.
- **Open decisions:** the pdfcreator/acmart metadata of the supplement (optional); whether v2 carries the ECIR evidence; the FIX-NOW items above.

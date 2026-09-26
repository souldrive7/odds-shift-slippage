# C59 facts: print locations of the opened registrations that draft 13 removed, paraphrased or moved

Collected 2026-09-26 (read-only; no repository file edited). Every quotation is verbatim from the file and line named.
No sealed file was opened (see the last section).

Abbreviations:
- **V1** = `C:/dev/odds-shift-slippage/prereg/PREREG_v1.md`; **V2** = `prereg/PREREG_v2_capsel.md`; **V3** = `prereg/PREREG_v3_rpop.md`; **ADD** = `prereg/PREREG_v3_rpop_ADDENDUM_instacart.md`; **DEV** = `prereg/deviations.md`; **PLAN** = `docs/ecir_plan.md`.
- **CASE** = `docs/ecir_capsel_case_sentences.md`; **HAND** = `docs/ecir_capsel_hand_wording.md`; **FCS** = `code/fill_case_sentences.py`; **S11Q** = `code/apply_section11_qualifier.py`; **RUNBOOK** = `docs/ecir_capsel_analysis_runbook.md`; **PSR** = `C:/dev/capsel_run_2026-09-24/pf/patch_startrec.py`.
- **E27** = `publications/ecir/main.tex` at commit 95c8670 (tag `ecir27-baseline-2026-09-24`; read with `git show 95c8670:publications/ecir/main.tex`, saved to the scratchpad as `e27_main.tex`). Note: the worktree `C:/dev/ecir27-held` is at 95c8670 but has UNCOMMITTED edits (`publications/ecir/main.tex` 9 lines, `publications/shared/make_fig_regime.py` 383 lines); every E27 quotation below is from the committed blob, not the worktree file.
- **M** = `C:/dev/oss-d13/publications/ecir/main.tex` (branch d13, 627d2d7, clean); **SX** = `C:/dev/oss-d13/publications/ecir/supplement_extra.tex`; **FXT** = `C:/dev/oss-d13/publications/ecir/fx_text.tex`; **NUM** = `publications/shared/figures/numbers.tex` (identical values at 95c8670 and in oss-d13 for every macro quoted).
- **AN** = `C:/dev/capsel_run_2026-09-24/fable_stage1/out/08_PREREG_ANCHOR_MAP.md`; **REG** = `fable_stage1/agents/w3_19_regression/REGRESSION.md`; **META** = `fable_stage1/agents/w3_20_meta/META.md`.

## 0. Verified timeline (UTC)

Commit times verified with `TZ=UTC git show -s --date=iso-local --format='%h %cd' <commit>`; result times from Supp. Table S-P (SX:554-633, d13 copy).

| when (UTC) | what | source |
|---|---|---|
| 2026-09-15 09:03 | T1-T7 registered (P04) | SX:557 |
| 2026-09-15 11:07 | "results T4, T6" (P06) | SX:559 `P06 & 2026-09-15 11:07 & -- & -- & results T4, T6 \\` |
| 2026-09-15 14:47 | "result T5" (P08) | SX:561 `P08 & 2026-09-15 14:47 & -- & -- & result T5 \\` |
| 2026-09-15 15:11 | PREREG_v1 committed (P09) | SX:562 |
| 2026-09-17 15:12 | PREREG_v2_capsel committed (P29) | SX:595 |
| 2026-09-23 07:49 / 07:54 | PREREG_v3 filed (P36) / "result R-POP on Santander (category P1)" (P37) | SX:603-604 `P37 & 2026-09-23 07:54 & -- & -- & result R-POP on Santander (category P1) \\` |
| 2026-09-23 08:15 | PREREG_v3 addendum (P38) | SX:605 |
| 2026-09-24 05:23:01 | commit 5fd7904 "analysis day: the registered selected-cap replication (R1 in all three settings, start control R3), the prepared body layers of row ..." = PREREG_v2 results opened (P39) | `git show -s 5fd7904`; SX:606 `P39 & 2026-09-24 05:23 & -- & -- & results of PREREG\_v2\_capsel: the replication at the selected caps and its start control (Table~S-D), with deviation C43 \\` |
| 2026-09-24 10:04 | "result R-POP on Instacart (case A of the addendum); deviation C44" (P40) | SX:607 `P40 & 2026-09-24 10:04 & -- & -- & result R-POP on Instacart (case A of the addendum); deviation C44: the R-POP report placed in this supplement, with one clause in the main text's Conclusion \\` |
| 2026-09-24 11:32:32 | commit 7dc7749 "ecir: R-POP in the paper - one Conclusion clause, the report and Table S-R in the supplement, and deviatio..." (adds the C44 clause) | `git log -S'registered check confirms on Santander'` |
| 2026-09-24 11:37:13 | commit 95c8670 = tag `ecir27-baseline-2026-09-24` (E27) | `git show -s 95c8670`; `git tag --points-at 95c8670` |
| 2026-09-24 13:59 | PREREG_v4 committed (P41) | SX:621 |
| 2026-09-24 14:24:53 | commit a0e54b8 "Track W draft 1: body restructured around the registered factorial (placeholders), Figure 1 matched gap, merged start table, registratio..." (on branches d13, trackw, combined, displays, rewrites, trackw-cuts, c57-scratch, t3num-scratch; NOT on ecir27) | verified |
| 2026-09-24 15:40:24 | commit 176b104 "Track W draft 4: the AC skeleton fixes (restored disclosures, one twin definition, risky sentences), Section 6 split into rules / PREREG..." | verified |
| 2026-09-24 22:00 | "results of PREREG\_v4 on the four benchmarks (corel5k, bibtex, corel16k, enron) opened" (P46) | SX:626 |
| 2026-09-24 23:55:07 | commit 05f1508 "Track W draft 5" (Conclusion sentence "Whether the weight pays is decided per configuration") | `git log -S` |
| 2026-09-25 02:24:06 | commit cbe2edf "Track W draft 9: C51 (1), (3), (5) and the consistency audit's body fixes" (Conclusion R-POP clause becomes "a small popularity effect (PREREG_v3)") | `git log -S'small popularity effect'` |
| 2026-09-25 05:32:05 | commit aa707a2 "Track W draft 10c: about 22 lines of unregistered prose cut from the body so every realistic outcome mock ends on page 12 ..." (M:226's "led in all five" wording; T-05 clause leaves Recipe (1)) | `git log -S` |
| 2026-09-25 10:18:39 | commit 627d2d7 "Track W draft 13: the verdict matrix as Section 6's category table (Table 3), deviation C55 in the text, and the paired reviewers' ..." | verified |

Every removal or rewording listed below therefore happened AFTER the result the sentence reports was opened (PREREG_v2: 09-24 05:23; T4/T6: 09-15 11:07; T5: 09-15 14:47; R-POP: 09-23 07:54 and 09-24 10:04). The two main removal commits (a0e54b8 14:24, 176b104 15:40) also precede the PREREG_v4 opening at 22:00, so they were not informed by any factorial result; the later rewordings (cbe2edf, aa707a2) came after the four benchmarks were opened.

No deviation records any of these changes: `grep -n -E "C59|176b104|a0e54b8|section 12|section 11|Recipe \(2\)|Recipe \(1\)|Figure 3 title|FIG3|CONCLUSION-VERDICT|RECIPE-VERDICT" prereg/deviations.md` hits only C23 (DEV:59, T1's Recipe (1) AUC trigger), C41 (DEV:77) and C43 (DEV:79), all of which PREDATE the removals; the C58 row (DEV:93, 13,758 characters) contains none of "section 12", "section 11", "Recipe", "T4", "T5", "T6", "Figure 3", "print location", "C59", "Conclusion clause", "R-POP". The only "C59" mentions in the repository are the Stage 1 audit files under `docs/audits/2026-09-27_stage1/` (proposals, not records).

The rule these changes broke, in the registered adjuncts' own words:
- CASE:6-7: "Do not reword a sentence to fit the outcome; if a sentence has to change, record the change in `prereg/deviations.md`."
- HAND:6-7: "On the analysis day this file is applied as written; a sentence is changed only if it turns out to be false for the categories obtained, and then with a record in `prereg/deviations.md`."
- HAND:9-10: "`code/fill_case_sentences.py` writes the registered sentences into the paper and must not be modified."
- `docs/handoff_2026-09-26_next_session.md:37-38`: "A registered sentence changes only through a dated deviation." / "Nothing is hidden: enumerations may move verbatim to Supp. S8 (C55 policy, approved)."

---

## V1-01: PREREG_v1 section 6, "Paper wording (fixed)"

**Registered text** (V1:127-133):
```
## 6. Paper wording (fixed)

> Before computing the corresponding results, we committed written analysis plans (hypotheses, primary contrast,
> margin, decision rule) to our development repository; each plan's commit precedes the result files it governs. The
> review mirror is a single anonymous snapshot, so Supp. Table S-P lists every plan file with its SHA-256 and the
> commit order. The plans were self-registered rather than filed with a third-party registry. Results seen before
> registration are labelled exploratory in Supp. Table S-P, and deviations are listed there.
```

**E27 print:** not printed. `grep -i -E "self-registered|third-party|registry"` over the E27 blob finds nothing. Its nearest substance is E27:245:
> `\emph{Registration.} The score readings come from the settings they describe, the registered share over training draws was written after three of its six draws had been seen, and the start control's reading was fixed after its full-data runs and before its draws. Analysis plans were committed before the results they govern (\Supp{Table~S-P}: commit, status, and whether inputs had been seen).`

**d13 state:** absent (same grep over M and SX: nothing). Nearest substance:
- M:271: `\emph{Registration.} Each plan was committed before the results it governs (\cref{tab:reg}), with three exceptions: the registered share over the six uncapped draws was written after three of them had been seen, the start control's reading was fixed after its full-data runs and before its draws, and the counts over capped runs in \cref{sec:rq1,sec:inversion} were chosen after the results. The printed sentences and the abstract's composition follow PREREG\_v4--v6 and deviations C45--C55, listed with the released code: C45--C47 were filed while PREREG\_v4 trained, before any factorial result had been read, and C48--C55 and PREREG\_v6 after the four smaller benchmarks' results and before any other; \cref{sec:decision} and \Supp{S8} print every statement.`
- M:205 (Table 2 caption): `\caption{The analysis plans the body relies on: the UTC date each was committed to the development repository, what it fixed, and what had been seen when it was filed (full register with file hashes: \Supp{Table~S-P}).}`
- SX:546 (Table S-P caption): `\caption{Register of the analysis plans and of the unregistered comparisons the text relies on, in commit order (development repository; times in UTC; the dates given in the paragraph headings, captions and text of this section are the calendar dates on which the computations were made; the commits themselves are listed in the repository released on de-anonymization). SHA-256: the first 16 hexadecimal digits of the plan file as committed. Each plan's commit precedes the result commits it governs. Three categories: registered (a plan with a decision rule precedes the result); not registered (computed without such a plan, dated here); chosen after the results (selected, split or pooled after the numbers were seen). Deviations and clarifications are stated in Section~S8 and listed in \texttt{prereg/deviations.md} in that repository, which is released with it on de-anonymization.}`

**Removal commit + time:** none; never printed (pre-existing gap since PREREG_v1, f4cc12e1, 2026-09-15 15:11 UTC, P09). AN:168 status "MISSING (pre-existing, no deviation)"; AN risk R11: "PREREG_v1 section 6 fixed wording, including the self-registration disclosure, is not printed (pre-existing in E27 too)."

**Opened before?** Yes: every PREREG_v1 result is open (G3a 09-15 16:57 P12, G1a and XGB-default 17:17 P14, P4 09-16 06:59 P21). Any decision on it now is a post-result decision.

**Notes:** the sentence "The plans were self-registered rather than filed with a third-party registry." appears nowhere in either draft or supplement. META 5.1 item 10 asks to "add the item to V1-01's exception list (MECH:136)" (the co-primary disclosure).

---

## V2-02: PREREG_v2 section 12 R1 sentence (the `[REPL-RESULT]` fill)

**Registered text:**
- V2:113-115:
```
12. Pre-written sentences
R1: "In each of five 90% training-row draws, the unweighted twin at the validation-selected cap exceeded the
     identically calibrated weighted ranker by more than 0.005 MAP@7 (difference a to b)."
```
- CASE:27 (table row): `| R1 | In each of five 90% training-row draws the unweighted twin at the validation-selected cap exceeded the identically calibrated weighted ranker by more than 0.005 MAP@7 (Santander LightGBM +a to +b, Santander XGBoost +a to +b, Instacart +a to +b). |`
- CASE:34-35: `Always append, in the same paragraph: "The full-data runs, whose test-split gaps were known when the rule was registered, are shown as a reference and are not draws."`
- FCS:51-52, :61-62 (the form the script prints):
```
        if c == "R1":
            per.append(rf"on {name} the twin exceeded the identically calibrated weighted arm by more than $0.005$ $\mapseven$ in every draw ({rng})")
    ...
    s = "In the pre-registered replication, " + "; ".join(per) + "."
    s += " The full-data runs are a reference, not draws."
```
- DEV:79 C43 (b): "`code/fill_case_sentences.py` was run unchanged and its sentences are printed as written."

**E27 print** (E27:209, the last four sentences of the paragraph `\paragraph{A pre-registered replication at the selected caps.}`):
> `In the pre-registered replication, on Santander LightGBM the twin exceeded the identically calibrated weighted arm by more than $0.005$ $\mapseven$ in every draw (\nCapselSlgbmMin{} to \nCapselSlgbmMax{}); on Santander XGBoost the twin exceeded the identically calibrated weighted arm by more than $0.005$ $\mapseven$ in every draw (\nCapselSxgbMin{} to \nCapselSxgbMax{}); on Instacart the twin exceeded the identically calibrated weighted arm by more than $0.005$ $\mapseven$ in every draw (\nCapselIcMin{} to \nCapselIcMax{}). The full-data runs are a reference, not draws. A registered start control ran W0 in the same Santander LightGBM draws. Started at its own weighted prior the weighted arm was within $0.005$ $\mapseven$ of the twin (\nCapselSlgbmWzeroMin{} to \nCapselSlgbmWzeroMax{}), so the weight and its initial score have to be reported together.`

Macros (NUM at 95c8670 = oss-d13): `\nCapselSlgbmMin`=+0.0164, `\nCapselSlgbmMax`=+0.0242, `\nCapselSxgbMin`=+0.0150, `\nCapselSxgbMax`=+0.0176, `\nCapselIcMin`=+0.0390, `\nCapselIcMax`=+0.0395, `\nCapselSlgbmWzeroMin`=+0.0032, `\nCapselSlgbmWzeroMax`=+0.0042; categories `\nCapselSlgbmCategory`=R1, `\nCapselSxgbCategory`=R1, `\nCapselIcCategory`=R1, `\nCapselSlgbmWzeroCategory`=R3.

**d13 state** (M:226, PARAPHRASED):
> `\paragraph{Repeated draws at the selected caps (PREREG\_v2).} At the cap a registered rule chose for W on validation (\cref{tab:start}), the twin led in all five 90\% training-row draws (R1): by $\nCapselSlgbmMin$ to $\nCapselSlgbmMax$ on Santander LightGBM, $\nCapselSxgbMin$ to $\nCapselSxgbMax$ on XGBoost and $\nCapselIcMin$ to $\nCapselIcMax$ on Instacart. In the start control the Santander LightGBM W0 stayed within the margin in every draw (R3, $\nCapselSlgbmWzeroMin$ to $\nCapselSlgbmWzeroMax$), the twin ahead in each. The cap was chosen for W, not W0, and two draws share \nDrawPairOverlapPct\% of the rows.`

"led" is section 12's R4 verb (V2:116 `R4: "The twin led in every draw (median m, range a to b), not always by more than 0.005 MAP@7."`), not R1's "exceeded ... by more than 0.005 MAP@7". The reference sentence "The full-data runs are a reference, not draws." is absent from M (grep "reference, not draws": E27:209 only). "pre-registered replication" occurs at E27:87, :209, :252 and nowhere in M.

**Removal commit + time:**
- a0e54b8 (2026-09-24 14:24:53 UTC) deleted the E27:209 paragraph (diff `-\paragraph{A pre-registered replication at the selected caps.} ...`) and wrote a new `\paragraph{Repeated draws at the selected caps (PREREG\_v2).}` that still contained the phrase "identically calibrated weighted arm by more than" (`git log -S` lists 5fd7904, a0e54b8, 176b104 for that phrase).
- 176b104 (2026-09-24 15:40:24 UTC) removed the last occurrence; its version read: `The twin led by more than the margin in every draw on Santander LightGBM, Santander XGBoost ($\nCapselSxgbMin$ to $\nCapselSxgbMax$) and Instacart (R1; \cref{tab:start}). Started at its weighted prior, the Santander LightGBM arm stayed within the margin in every draw (R3), the twin still ahead in each.`
- aa707a2 (2026-09-25 05:32:05 UTC) produced the d13 wording ("led in all five 90\% training-row draws (R1)", "the twin ahead in each").

**Opened before?** Yes. Results opened 2026-09-24 05:23 UTC (5fd7904, P39); first change 9 h 02 min later.

**Notes:** AN:155 status "PARAPHRASED (unrecorded post-result change)"; AN risk R1 "high". REG:164-166 (PH item 2) and REG:184 (DG item 2): a body paraphrase "is legal only if C59 (a) records that the body keeps a paraphrase. Better: use R1's verb". SX:372 (below) still prints the categories, so the codes survive in the supplement, but the registered sentence does not appear anywhere in the paper or supplement (G-01 broken, AN:190).

---

## V2-03: the start control, Delta0 = R3 (the `[START-CONTROL]` and `[START-CONTROL-DECISION]` fills)

**Registered text:**
- V2:117: `R3: "The two arms differed by less than 0.005 MAP@7 in every draw."`
- V2:48-49 (what the control is): `W0 contrasts (secondary, S1 draws at c=2; full-data S1/S2 uncapped and c=2): Delta0_s = N - W0, DeltaStart_s = W0 - W (calibrated), plus raw MAP@7 and share of cells stored at 1.0.`
- CASE:44 (G2 row of `[START-CONTROL-DECISION]`): `| G2: W0 removes most of the gap (Δ0 is R3, or R2, while Δ is R1/R4) | Started at its own weighted prior the same weight [was within 0.005 MAP@7 of the twin / led the twin] (Δ0 a to b), so what the twin measures here is the pair of choices — the weight and the initial score — and both have to be reported together. |`
- HAND:66 (R3 row, option A adopted per HAND:3-5 and :70): `| R3 | "Started at its own weighted prior the same weight comes within the margin of its twin" | "so the initial score is part of what the comparison measures" | none (this is the allowed reading) |`
- FCS:101-103:
```
    elif w0 == "R3":
        body = r"Started at its own weighted prior the same weight comes within the margin of its twin (\Supp{S8}), so the initial score is part of what the comparison measures."
        dec = rf"Started at its own weighted prior the weighted arm was within $0.005$ $\mapseven$ of the twin ({_range('SlgbmWzero')}), so the weight and its initial score have to be reported together."
```
- DEV:79 C43 (b): "its R3 start-control sentences are the reading the hand wording allows. Compared with G2 of `docs/ecir_capsel_case_sentences.md` (Delta0 R3 while Delta is R1), the script's decision sentence has the same factual clause and the same conclusion and omits G2's clause "what the twin measures here is the pair of choices"; the hand wording approved on 2026-09-21 governs, and nothing was re-worded."

**E27 print:**
- E27:166 (last sentence of `\paragraph{The start is part of the configuration.}`): `Started at its own weighted prior the same weight comes within the margin of its twin (\Supp{S8}), so the initial score is part of what the comparison measures.`
- E27:209 (last two sentences): `A registered start control ran W0 in the same Santander LightGBM draws. Started at its own weighted prior the weighted arm was within $0.005$ $\mapseven$ of the twin (\nCapselSlgbmWzeroMin{} to \nCapselSlgbmWzeroMax{}), so the weight and its initial score have to be reported together.`

**d13 state** (PARAPHRASED): M:226 `In the start control the Santander LightGBM W0 stayed within the margin in every draw (R3, $\nCapselSlgbmWzeroMin$ to $\nCapselSlgbmWzeroMax$), the twin ahead in each.` Neither "have to be reported together" nor "part of what the comparison measures" occurs in M (grep). M:155 (`\paragraph{The start is part of the configuration.}`) now ends: `These are single full-data runs, outside any plan except the start control (repeated W0 draws, \cref{sec:decision}).`

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC): the diff rewrote E27:166 (`-\paragraph{The start is part of the configuration.} LightGBM's initial score ignores ...` / `+\paragraph{The start is part of the configuration.} LightGBM's initial score ignores \texttt{scale\_pos\_weight}, so both arms start at $\operatorname{logit}\hat\pi_j$. Started at its weighted prior instead (W0, \cref{tab:start}), ...`) and deleted the E27:209 paragraph; `git log -S'Started at its own weighted prior the same weight comes within the margin'` lists 5fd7904 (added) and a0e54b8 (removed). Draft-4 wording 176b104 (15:40:24 UTC); d13 wording aa707a2 (2026-09-25 05:32:05 UTC).

**Opened before?** Yes (09-24 05:23 UTC).

**Notes:** AN:156 "PARAPHRASED (unrecorded)"; REG:183 "V2-03 (decision form, DG:88) ... match their registered texts exactly" and REG:192 (MC restores both forms verbatim). The d13 clause "the twin ahead in each" is a new post-result reading (R3 with a direction), absent from every registered form.

---

## V2-04: PREREG_v2 section 11 Recipe step 2 verdict (the `[RECIPE-VERDICT]` fill)

**Registered text:**
- V2:104-105:
```
11. Mapping to the recommendation (Recipe step 2)
R1 or R4 -> "for MAP@7 at the validation-selected cap, keep the unweighted twin" for that setting.
```
- CASE:51-55:
```
## `[RECIPE-VERDICT]` (Recipe step 2)

| Category | Sentence |
|---|---|
| R1 or R4 | In our replication the twin met that bar in every draw at both selected caps with a twin, so we would not keep the weight for this utility. |
```
- FCS:70-73:
```
def recipe_verdict(cats: dict[str, str]) -> str:
    vals = set(cats.values())
    if vals <= {"R1", "R4"}:
        return r"In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility."
```
- HAND:43-44: `Uniform cases, for reference (the script's sentences, unchanged): all in R1/R4: "the twin met that bar in every draw of every setting, so we would not keep the weight for this utility"; ...`
- CASE:12: `` - `[RECIPE-VERDICT]` — main.tex, Recipe step (2). ``

**E27 print** (E27:229, inside `\paragraph{Recipe: a practical audit.}`, step (2)):
> `(2)~\textbf{If label-specific weights are considered, choose the cap on the validation period and compare with a twin trained at the same cap, from the same start rule and for the same number of rounds, calibrated under the same protocol but fitted separately}; keep the weight only if it beats that twin on the utility fixed in advance, here $\mapseven$. In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility, for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.`

**d13 state:** absent ("met that bar": E27:229 only). M:255 Recipe (2) now reads:
> `(2)~\textbf{For label-specific weights, choose each arm's cap and budget on validation and compare with a twin tuned the same way and calibrated separately under the same protocol}. \FxRecipeRule{} (3)~\textbf{Name the start in the verdict} and run the weighted arm, and its twin, from the weighted prior too (LightGBM: pass the weight as sample weights, not as \texttt{scale\_pos\_weight}; XGBoost: the automatic intercept).`

`\FxRecipeRule` resolves to FXT:17 `\newcommand{\FxRecipeRule}{\nFxRecipeRule}` when `factorial_numbers.tex` exists (it does not yet), else FXT:53 `\newcommand{\FxRecipeRule}{[FX] keep the weight only if it beats its twin on one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin.}` (= C46 (5), AN:146 S6-12).

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC). `git log -S'In our replication the twin met that bar'` lists 5fd7904 (added) and a0e54b8 (removed). a0e54b8's replacement Recipe (2): `(2)~\textbf{If label-specific weights are considered, choose each arm's cap and budget on the validation period and compare with a twin tuned the same way, from the same start rule, calibrated under the same protocol but fitted separately}; keep the weight only if it beats that twin on the utility fixed in advance, here $\mapseven$ and rare-label recall (\cref{sec:decision} reports where it did).` The `\FxRecipeRule` macro entered at 176b104 (15:40:24 UTC).

**Opened before?** Yes (09-24 05:23 UTC; removed 9 h later).

**Notes:** AN:157 "MISSING (unrecorded)"; AN risk R2 "high". AN:157 dependency: "A single-utility (MAP@7) verdict beside C46 (5)'s two-utility rule: must be scoped 'for MAP@7 at the validation-selected cap' to coexist". Competing forms: section 6 below.

---

## V2-05: PREREG_v2 section 11 W0 qualifier appended to V2-04

**Registered text:**
- V2:109-111:
```
W0 secondary: if Delta0 is R2 or R3 while Delta is R1 or R4, the recommendation is qualified:
"...for the weight as LightGBM applies it by default; started at its weighted prior the weight [was not
worse / helped]".
```
- CASE:76-83:
```
## Section 11 qualification of the Recipe (2) verdict (added 2026-09-19, C41 (d))

PREREG_v2_capsel section 11: if Delta0 (N − W0, Santander LightGBM draws) is R2 or R3 while Delta is R1 or R4, the
recommendation is qualified. `code/fill_case_sentences.py` has no branch for it; `code/apply_section11_qualifier.py`
appends the registered wording to the Recipe (2) verdict sentence after the fill (run it with `--dry-run` first):

- Delta0 R3: "..., for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse."
- Delta0 R2: "..., for the weight as LightGBM applies it by default; started at its weighted prior the weight helped."
```
- S11Q:28-31:
```
QUALIFIER = {
    "R3": ", for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.",
    "R2": ", for the weight as LightGBM applies it by default; started at its weighted prior the weight helped.",
}
```
- DEV:77 C41 (d): "(d) When section 11 of the plan applies (Delta0 in R2 or R3 while Delta is R1 or R4), its qualification is appended to the Recipe (2) verdict sentence in the registered wording; `code/fill_case_sentences.py` has no branch for it and selects the start-control sentences by the category of Delta0 alone, while `docs/ecir_capsel_case_sentences.md` also names Delta and DeltaStart (G1 to G3): the two are compared at the dry run on 2026-09-24 and any disagreement is resolved by the plan's wording and recorded here."
- DEV:79 C43 (b): "The section-11 qualification was appended to the Recipe (2) verdict (`code/apply_section11_qualifier.py`), ..."

**E27 print:** E27:229, the tail of the V2-04 sentence: `..., for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.`

**d13 state:** absent ("not worse": E27:229 only).

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC); `git log -S'started at its weighted prior the weight was not worse'` lists 5fd7904 and a0e54b8 only.

**Opened before?** Yes (09-24 05:23 UTC).

**Notes:** AN:158 "MISSING (unrecorded)"; "moves with V2-04". The condition held (Delta = R1, Delta0 = R3: C43 (a)).

---

## V2-06: the Conclusion verdict clause (the `[CONCLUSION-VERDICT]` fill)

**Registered text** (author-approved adjunct, not a plan sentence):
- CASE:68-74:
```
## Conclusion, last clause

Mirror the abstract sentence, scoped: "for MAP@7 at validation-selected caps, <outcome>; a registered tail-utility
test is indeterminate." (Changed 2026-09-19 from "utilities that reward rare labels are untested", which contradicted
Section 6's report of the registered G3a test; deviation C41 (e). `code/fill_case_sentences.py` writes the
`[CONCLUSION-VERDICT]` clause "and in the pre-registered replication ..." itself; the sentence before the placeholder
ends with a comma so that the lowercase clause reads on.)
```
- FCS:81-84:
```
def conclusion_verdict(cats: dict[str, str]) -> str:
    vals = set(cats.values())
    if vals <= {"R1", "R4"}:
        return r"and in the pre-registered replication the twin led in every draw."
```
- HAND:40 (non-uniform hand form): `| `[CONCLUSION-VERDICT]` | "and in the pre-registered replication the twin led in every draw {A}, the two arms stayed within $0.005$ $\mapseven$ {B}, the direction depended on the training draw {C}, the weighted arm led {D}, and too few draws were analysed {E}." |`
- DEV:77 C41 (e): "(e) The conclusion template of that document ("utilities that reward rare labels are untested") is replaced by "a registered tail-utility test is indeterminate", which is what Section 6 reports; the abstract says the same."

**E27 print** (E27:252, the Conclusion's last sentence before Reproducibility):
> `Keeping a weight therefore takes a twin under the same cap, start rule, budget and calibration protocol, and a verdict that names the start, and in the pre-registered replication the twin led in every draw.`

**d13 state:** absent. M:276 (whole Conclusion):
> `From the default start a booster does not realize the shift its weight promises: uncapped, its scores saturate into ties no per-label map can order; capped, the inverse over-corrects toward prevalence (\cref{thm:correction}(c)), a small popularity effect (PREREG\_v3). From its weighted prior, which LightGBM reaches when the weight is passed as sample weights, it nearly realizes the shift on Santander. Whether the weight pays is decided per configuration, against a twin tuned and calibrated on its own. \FxKeepVerdict{} \FxInterpStart{} \emph{Reproducibility}: \url{\anonurl}.\label{end:body}`

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC); `git log -S'in the pre-registered replication the twin led in every draw'` lists 5fd7904 and a0e54b8. a0e54b8's Conclusion ended: `Whether the weight pays is a comparison with a twin under one start, budget and calibration protocol, each arm tuned and calibrated on its own. \FxThesis{} \FxInstacart{} \emph{Reproducibility}: ...`

**Opened before?** Yes (09-24 05:23 UTC).

**Notes:** AN:159 "MISSING (fixed before T_a in the case document; not a plan sentence)" -> "Record in the post-result print deviation". REG:194 (MC:140 restores it "identical to FCS:84 / E27:252").

---

## V2-07: the Figure 3 title (the `[FIG3-TITLE]` fill)

**Registered text** (author-approved adjunct):
- FCS:113-116:
```
def fig3_title(cats: dict[str, str]) -> str:
    vals = set(cats.values())
    if vals <= {"R1", "R4"}:
        return r"At the validation-selected caps the unweighted twin led its weighted arm in every training draw."
```
- HAND:41: `| `[FIG3-TITLE]` | "At the validation-selected caps the twin led in every draw {A}, the arms stayed within the registered margin {B}, the direction depended on the draw {C}, and the weighted arm led {D}." |`; HAND:48: `the Figure 3 title for all R2: "the weighted arm led its twin in every setting".`

**E27 print** (E27:211-220, the figure block; caption E27:215-218):
> `\caption{\textbf{At the validation-selected caps the unweighted twin led its weighted arm in every training draw.} Registered. One row per 90\% training-row draw at the validation-selected cap: the calibrated`
> `$\mapseven$ of the twin minus that of the weighted arm under the deployment protocol, with that draw's paired`
> `cluster bootstrap (\nCapselBootB{} resamples; customers on Santander, users on Instacart). Cross (Santander LightGBM): the twin minus W0 (the registered start control $\Delta_0$). Open marker: the released full-data pair, a reference and not a draw. Band: the registered margin of $0.005$ $\mapseven$; the annotation names the category the`
> `rule returns (values: \Supp{Table~S-D}).}`
> `\label{fig:capsel}`

**d13 state:** the PREREG_v2 figure is only a fallback that leaves the body once `fig_factorial_map_ecir.pdf` exists; the registered title is gone. M:237-249:
```
\IfFileExists{../shared/figures/fig_factorial_map_ecir.pdf}{%
\begin{figure}[t]
\centering
\includegraphics[width=\textwidth]{figures/fig_factorial_map_ecir.pdf}
\caption{\textbf{Right of the grey band the twin led by more than the margin in that draw; left of it the weighted arm did.} d: twin minus weighted arm, calibrated $\mapseven$, per 50\% draw with its 95\% paired cluster bootstrap interval; band: the margin of $0.005$. Boxes and verdicts as in \cref{tab:factorial} (rare-label draws: \Supp{S8}).}
\label{fig:factorial}
\end{figure}}{%
\begin{figure}[t]
\centering
\includegraphics[width=\textwidth]{figures/fig3_capsel_ecir.pdf}
\caption{\textbf{[FX placeholder: the factorial figure replaces this one.]} PREREG\_v2 draws at the selected caps.}
\label{fig:factorial}
\end{figure}}
```

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC): diff line `-\caption{\textbf{At the validation-selected caps the unweighted twin led its weighted arm in every training draw.} Registered. ...` and `+\caption{\textbf{[FX placeholder: the factorial figure replaces this one.]} PREREG\_v2 draws at the selected caps.}`; `git log -S'led its weighted arm in every training draw'` lists 5fd7904 and a0e54b8.

**Opened before?** Yes (09-24 05:23 UTC).

**Notes:** AN:160 "AT RISK"; SX:372 "Figure~3 of the main text draws every draw" becomes false once the factorial figure exists (section "Supplement sentences" below). AN risk R5.

---

## V2-08: the step 3d sentences (approved 2026-09-22; applied by PSR for category R3)

**Registered text** (author-approved adjunct, unregistered):
- RUNBOOK:424-429: `### 2i. The two outcome-dependent sentences of step 3d, per category (author's ruling of 2026-09-22: APPROVED as written)` / `` `patch_startrec.py <tree> <R1|R2|R3|R4|R5|incomplete>` in the prepared folder (manifest revision 5, stamped before T_a) writes them, after the fills and after `patch_fixes.py`. The author approved this wording on 2026-09-22, so on the day the category is passed to the script and nothing is re-worded; what is applied is recorded under deviation C41 (d). A sentence is changed only if it turns out to be false for the categories obtained, as section 3a requires. ``
- RUNBOOK:437-444:
```
* Section 6: the bare pointer to the per-draw figure becomes the draws' reading in the category's own words.
  R1 and R4 "and the twin led it in every draw of the control"; R3 "and the two stayed inside the registered
  margin in every draw of the control"; R2 "and W0 led its twin in every draw of the control"; R5 "and the
  direction depended on the draw in the control"; incomplete "and the control's draws did not resolve the
  direction". The clause says "the control", because the start control is registered for the Santander LightGBM
  pair alone.
* The Conclusion: "though **on the full data** the Instacart twin still leads (single runs)", so a single-run
  reading cannot be taken for the registered verdict.
```
- PSR:34-41 (`DRAWS = {... "R3": "and the two stayed inside the registered margin in every draw of the control", ...}`); PSR:21 `Record the sentence it prints under deviation C41 (d), with this file's date.`
- DEV:79 C43 (b): "`patch_startrec.py R3` wrote the two outcome-dependent sentences of step 3d as approved on 2026-09-22 (Section 6: "and the two stayed inside the registered margin in every draw of the control"; the Conclusion: "on the full data the Instacart twin still leads")."

**E27 print:**
- E27:223 (contrast (iii)): `(iii)~Each arm at its own best constant (N against W0, the registered start control $\Delta_0$): the twin leads by $\Unsigned{\nStartWzeroDeltaZeroTwoLgbmPoint}$, inside the margin; W0 gains $\nStartWzeroGainTwoLgbm$ on W (customer bootstrap), and the two stayed inside the registered margin in every draw of the control (\Supp{S8}).`
- E27:252: `On both selected-cap pairs the weighted-prior start covers most of that lead, though on the full data the Instacart twin still leads (single runs).`

**d13 state:** both absent ("every draw of the control": E27:223 only; "twin still leads": E27:66,166,223,252 vs M:155 only). M:155 says `... at $c=\nIScapSelected$ the twin still leads W0.` (Section 3, single runs, no "on the full data ... (single runs)" tier marker); M:226 carries "the twin ahead in each".

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC) for both phrases (`git log -S` lists 5fd7904 and a0e54b8 for each).

**Opened before?** Yes (09-24 05:23 UTC).

**Notes:** AN:161 "MISSING (unregistered, fixed before T_a to separate single runs from the registered verdict)" -> "free (unregistered), but the removal should be recorded with V2-02..07". REG:195 (MC:113 restores the Section 6 clause "identical to E27:223").

---

## T-04: the T4 "pays only where" / necessary-condition statement

**Registered text:**
- PLAN:356-360:
```
  - T4 Twin-referenced realized shift: for each capped pair with a same-cap unweighted twin, the median over
    labels of the median over cells strictly inside (0,1) in both arms of logit p^w - logit p^0, divided by
    ln w_j. If every point whose twin-referenced inversion share is at least 50% has a ratio of at least 0.5 and
    no saturation, Fig. 2B uses this axis and the "pays only where" statement stays; otherwise it is removed from
    the abstract and Contribution 2.
```
- DEV:56 C20: `| C20 | T4 | Registered consequence (189925a): if the rule holds, Fig. 2B uses the ratio as its axis and the "pays only where" statement stays in the abstract and Contribution 2 as a necessary condition. The rule held (94eac34). The statement was removed from the abstract at 7b2aa13 (2026-09-15 21:23 UTC) without a record. Prior information: the capped shares and the absence of saturated cells under caps were computed before registration (v0.4.1 macros; round-13 report d20546e); only the ratio was new, and `code/twin_shift.py` was first committed with its result (94eac34). The reconstruction states the necessary condition in the body; any change to Figure 2 is recorded before the figure is edited |`
- DEV:77 C41 (q) (the reading the body must state): "Clarification: Section 6 said that the registered third reading of check T4, 'a realized share of ln w_j below one half, was met in the capped settings'; nearly every reader took this for 'the share was below one half in every capped setting' and found it contradicted by Table 1 (0.69). The registered rule is an implication (every capped pair in which the inverse returns at least half of the twin's lead has a median share of at least one half and no saturated cell) and it held, unchanged, for the 2 qualifying pairs of 11; the body now states the reading in that direction ('the inverse does not pay below a realized share of one half') and the T4 paragraph of the supplement adds the count made after the results (the share is below one half in 8 of the 11 settings, not at Santander LightGBM c = 2 and c = 5 and XGBoost c = 5, and in each of the 8 the inverse lowered MAP@7)."
- DEV:74 C38 (figure placement): "... the cap-sweep figure was placed in the supplement as well, beside the T4 table whose rows it plots ..."
- DEV:14 row 7 (T4 operational definitions, 94eac34).

**E27 print** (E27:205):
> `\paragraph{Two readings need no twin.} Cells stored at $1.0$ cannot be ordered by any per-label monotone map, the inverse included (\cref{prop:separable}(ii)), and dead labels can take over an identity fallback (\cref{sec:repair}, \Supp{S9}). A registered third reading (the inverse does not pay below a realized share of one half) held under caps but is consistent with, not evidence for, a threshold (the inverse helped in \nnInvHelped{} of \nnTwinPoints{}).`

Macros: `\nnInvHelped`=2, `\nnTwinPoints`=11.

**d13 state:** absent. `grep -i -E "one half|realized share|pays only"` over M hits only Table 1 rows/captions (M:133, :148) and the Figure 2 captions (M:173 `\textbf{From the default start no boosted configuration realizes $1\pm0.1$ of $\ln w_j$; from the weighted prior the four Santander ones do.}`, M:179), none of which states T4's necessary condition. a0e54b8 replaced the paragraph with: `\paragraph{Checks that need no twin.} Scores stored at $1.0$ cannot be ordered by any per-label monotone map, the inverse included (\cref{prop:separable}(ii)); labels without calibration positives can take over a pass-through fallback (\cref{sec:repair}); and from the default start a step budget $T\eta c$ below the spread of $\ln w_j$ forces the inverse's prevalence order (\cref{thm:correction}(c)).` In d13 that content sits in Recipe (1)(c) at M:255.

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC); `git log -S'does not pay below a realized share of one half'` lists 2a73e6a (2026-09-21 01:12:48 +0900, C41 (q), added) and a0e54b8 (removed).

**Opened before?** Yes: T4 result 2026-09-15 11:07 UTC (P06); the rule "held (94eac34)" (C20). Removed nine days later.

**Notes:** SX:394 still says "the statement stands in Section~6 of the main text" (quoted below). AN:179 "MISSING (unrecorded)"; risk R4 "high". This is the SECOND unrecorded removal of the same statement: C20 records the first (abstract, 7b2aa13, 2026-09-15 21:23 UTC) and restored it "in the body".

---

## T-05: the T5 common-weight note in Recipe (1)

**Registered text** (PLAN:361-363):
```
  - T5 Santander common-weight arm: one scale_pos_weight for all 24 labels, exp(median ln w_j), otherwise the
    released weighted configuration. Reported: fraction of cells at exactly 1.0, raw and repaired MAP@7. If more
    than 1% of cells saturate, Recipe (1) notes that a common weight also saturates.
```
Result: held (`\nScommonSatOne`=10.67, `\nScommonSatOnePct`=11 on Santander; `\nIScommonSatOne`=21.11 on Instacart). DEV:18 row 11 (T5b smoke test).

**E27 print** (E27:229, Recipe step (1)):
> `(1)~\textbf{Estimate marginals with an unweighted proper loss first}: it is the twin every weight has to beat, it needs no weight and no start to set, and in our runs a weight shared by every label saturated a booster too.`
(also Section 3, E27:133: `\paragraph{A milder weight, and one shared by every label, depart from the prediction too.} ...`)

**d13 state:** MISLOCATED. M:255 Recipe (1): `(1)~\textbf{Estimate marginals with an unweighted proper loss first}: it is the twin every weight must beat and needs no weight or start. Then (a)~add $\ln w_j$ to its logits for the shifted-twin prediction, ...` (no common-weight clause; "shared by every label" occurs nowhere in M). The note now sits in Section 3, M:128: `A weight shared by all labels, which cannot change the population ranking (\cref{prop:odds}(a)), still stores \nScommonSatOnePct\% of the Santander scores at $1.0$.`

**Removal commit + time:** a0e54b8 (14:24:53 UTC) kept the clause in Recipe (1) as `and a weight shared by every label saturated a booster too`; aa707a2 (2026-09-25 05:32:05 UTC, "draft 10c: about 22 lines of unregistered prose cut") removed it (`git log -S'saturated a booster too'` lists d9e227f 2026-09-20 (C41 (m), the E27 wording) and aa707a2).

**Opened before?** Yes: T5 result 2026-09-15 14:47 UTC (P08).

**Notes:** SX:410 still says "Recipe (1) of the main text notes that a common weight saturates too" (below). AN:180 "MISLOCATED"; risk R3. REG:403: the plan fixes "Recipe (1)/(2)" by name, no section number.

---

## T-06: the T6 rule and twin recommendation in Recipe (2)

**Registered text** (PLAN:364-367):
```
  - T6 Cap selection rule: c in {0.3, 0.7, 1, 2, 5} chosen by the weighted arm's validation-period raw MAP@7
    (Santander LightGBM, Santander XGBoost, Instacart). Reported: the selected c, its test raw and repaired MAP@7,
    and the same-cap twin difference where a twin exists. Recipe (2) states this rule; if the selected arm is
    below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin.
```
Records: DEV:13 row 6 (tie rule, 94eac34); DEV:58 C22 (`... the reported leads are those earlier values by construction ... Reported with the flag "prior information seen"`). Result: the twin ahead (held); `\nScapSelected`=2, `\nIScapSelected`=5.

**E27 print** (E27:229, step (2), and E27:207):
> `(2)~\textbf{If label-specific weights are considered, choose the cap on the validation period and compare with a twin trained at the same cap, from the same start rule and for the same number of rounds, calibrated under the same protocol but fitted separately}; keep the weight only if it beats that twin on the utility fixed in advance, here $\mapseven$. In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility, for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.`
> E27:207: `A registered rule that chooses the cap by the weighted arm's validation-period raw $\mapseven$ selects $c=\nScapSelected$ on Santander and $c=\nIScapSelected$ on Instacart; the gaps it reports were known before it was registered, so we replicated its comparison over repeated training draws (\Supp{S8}).`

**d13 state:** MISSING. M:255 Recipe (2) states the factorial's selection (each arm's cap AND budget) plus C46 (5)'s two-utility rule (`\FxRecipeRule`), quoted under V2-04; it neither states T6's rule (the cap chosen by the weighted arm's validation-period raw MAP@7) nor its conditional twin recommendation. The rule survives only as M:226 `At the cap a registered rule chose for W on validation (\cref{tab:start})`.

**Removal commit + time:** a0e54b8 (2026-09-24 14:24:53 UTC) rewrote step (2) to "choose each arm's cap and budget on the validation period" and deleted the verdict sentence; 176b104 (15:40:24 UTC) replaced the utility clause with `\FxRecipeRule`.

**Opened before?** Yes: T6 result 2026-09-15 11:07 UTC (P06), and the PREREG_v2 result it recommended on 09-24 05:23 UTC.

**Notes:** SX:412 still says "Recipe (2) of the main text recommends the twin" (below). REG:167 (PH item 3): "**T-06's content is partial (PH:137).** Recipe (2) never states the rule "if the selected arm is below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin" (plan T6, `docs/ecir_plan.md:364-367`)." META 5.1 item 1: "Also make T-06's conditional explicit in Recipe (2) (REGRESSION.md:167)." AN:181 "Shares Recipe (2) with V2-04 and S6-12".

---

## V3-01 / C44: the R-POP (PREREG_v3) consequence

**Registered text:**
- V3:129-134 (section 8, the P1 consequence as registered):
```
8. Consequence
P1 -> a table and 3-4 sentences enter Section 4 as quantification of the prevalence-order claim the
      Abstract already states, reported as holding in the setting where Theorem 1(c) binds, with the
      Instacart result reported alongside as out-of-domain. One sentence in Related Work and one in the
      Conclusion note that this is the same failure mode as popularity bias [Abd17], phrased as an
      interpretation, not as a new empirical claim. The Abstract, title and Contributions are not changed.
```
- V3:115-119 (categories): `P1  Both conditions hold           -> confirmed` ... `The Instacart direction is reported alongside, labelled out-of-domain.`
- ADD:16-17: `Every Instacart number is therefore reported as an out-of-domain probe, never as a test of the theorem.`; ADD:28 (Case A): `Paper: reported in the same table as Santander, labelled out-of-domain.`; ADD:58: `- No Instacart number is described as confirming or refuting Theorem 1(c).`
- DEV:80 C44, verbatim:
> `| C44 | R-POP (PREREG_v3_rpop) in the paper, and its branch merged (2026-09-24) | The plan was filed on 2026-09-23 on the branch `regpop` (147063e) and measured there: Santander c = 2, the registered criterion, category P1 (796286c); Instacart c = 5, the out-of-domain probe whose reading an addendum fixed before its measurement (2d02676), case A (88e914b, 2026-09-24, workstation B, code at 939dc4d, after the W0 arm was copied from workstation A over the drive and its SHA-256 verified twice). A recomputation of both settings on the same inputs, outside the repository and not logged, reproduced both result files (the double computation of row 2). The branch was merged into ecir27 (f5975f2). Section 8 of the plan sends a P1 outcome to the main text as "a table and 3-4 sentences" in Section 4, with one sentence each in Related Work and the Conclusion. Measured on the built layout: every sentence added to Section 4, from a four-line version down to a one-line version, moved a float and put eight body lines past page 12, and a clause in the Conclusion alone put four. By the author's decision of 2026-09-24 the report and its table are in the supplement (a paragraph after P4, Table S-R, ledger rows P36 to P40), and the main text carries one clause in its Conclusion ("a popularity bias that a registered check confirms on Santander", citing Abdollahpouri et al. 2017), paid for by one parenthesis of the Limitations' scope paragraph (the Santander MLP pair saturating without any boosting start, which Supp. Table S-L still carries); there is no Related Work sentence. The Instacart result appears in the same table labelled out-of-domain, as the addendum requires, and the main text names no Instacart value. No metric, arm, cap, row set, criterion or category changed. A claim added to scripts/check_claims.py keeps the Conclusion's clause tied to a strict P1 on Santander and to that scope. |`

**E27 print** (E27:252, Conclusion): `... capped, the inverse over-corrects toward prevalence (\cref{thm:correction}(c)), a popularity bias~\cite{Abdollahpouri2017PopBias} that a registered check confirms on Santander (\Supp{S8}).` (added by 7dc7749, 2026-09-24 11:32:32 UTC, five minutes before the baseline tag.)

**d13 state** (CHANGED against C44):
- M:276 (Conclusion): `... capped, the inverse over-corrects toward prevalence (\cref{thm:correction}(c)), a small popularity effect (PREREG\_v3).` -- no citation, no "registered check", no "on Santander".
- M:253 (Section 6, `\paragraph{Rare labels and popularity.}`), last sentence: `Subtracting $\ln w_j$ moves the lists toward popular labels, as \cref{thm:correction}(c) implies: a registered check (PREREG\_v3) measured the mean training prevalence of the inverse's listed labels \nRpopSArpGainPct\% above the twin's on Santander at $c=\nScapSelected$, with no slot left for the rarest third, a small effect, since the twin gives that third only \nRpopSApltNPct\% of its slots.` (`\nRpopSArpGainPct`=1.7, `\nRpopSApltNPct`=0.06, `\nRpopSCategory`=P1.)
- SX:468 (R-POP paragraph) and Table S-R (SX:470-483) remain as C44 placed them; SX:468 says: `Consequence in the plan's words, for this outcome: ``a table and three to four sentences'' in the main text's section on the textbook inverse, and one sentence each in Related Work and the Conclusion. The table and this report are here instead, and the main text carries one clause in its Conclusion, because every line added to that section moved a float and pushed the body past its page limit (deviation C44).` -- which no longer describes the body (it now has a Section 6 sentence with numbers plus a different Conclusion clause).

**Change commits + times:**
1. a0e54b8 (2026-09-24 14:24:53 UTC): Conclusion -> `a popularity effect a registered check confirms on Santander` (citation, "bias" and `\Supp{S8}` dropped).
2. 176b104 (15:40:24 UTC): Conclusion -> `a popularity effect a registered check measured on Santander`; the Section 6 sentence "a registered check (PREREG_v3) measured the mean training prevalence ..." added (`git log -S'measured the mean training prevalence'` -> 176b104 only).
3. cbe2edf (2026-09-25 02:24:06 UTC, draft 9): Conclusion -> `a small popularity effect (PREREG\_v3)`.

**Opened before?** Yes: Santander P1 09-23 07:54 UTC (P37), Instacart case A 09-24 10:04 UTC (P40); C44 itself filed 09-24 10:04 with the result. All three changes are after both results and after C44.

**check_claims.py** (`C:/dev/odds-shift-slippage/scripts/check_claims.py`; the oss-d13 copy differs only at lines 141-145, an unrelated shared-start claim; BODY = `publications/ecir/main.tex`, :35). Lines 242-261 verbatim:
```
@claim("popularity-bias-confirmed-on-santander")
def popularity_bias_confirmed_on_santander():
    """The Conclusion's registered popularity check is confirmed on Santander, and only claimed there.

    PREREG_v3_rpop (R-POP): the body may say that a registered check confirms the over-correction toward prevalence
    as popularity bias on Santander only while the Santander result is category P1 with both conditions strict; the
    Instacart probe is out of the theorem's domain and must not be named as a confirmation.
    """
    body = _body()
    if "registered check confirms" not in body:
        return None  # the sentence is not in the body
    if "registered check confirms on Santander" not in body:
        return "the body names the registered popularity check without scoping it to Santander"
    f = ROOT / "artifacts" / "results" / "regpop" / "rpop_santander_mds2.json"
    if not f.exists():
        return "the body cites the registered popularity check, but rpop_santander_mds2.json is missing"
    v = json.loads(f.read_text(encoding="utf-8"))["verdict"]
    if v.get("category") != "P1" or not (v["cond1_ARP_INV_gt_N"] and v["cond2_APLT_INV_lt_N"]) or any(v["ties"].values()):
        return f"the Santander R-POP verdict is {v}, not a strict P1"
    return None
```
The check was live at E27 (the body contained "registered check confirms on Santander") and at a0e54b8 (same phrase); from 176b104 on, the body says "measured", so `:251-252` return None and the claim passes vacuously. AN (ANCHORS.md:257) D12: "**A claim check now passes by default.** `scripts/check_claims.py:246-266` returns None when "registered check confirms" is absent. Draft 13's rewording of the R-POP clause therefore escapes it; the check passes because its text window is gone." AN risk R10 (medium); AN 4.5 item 4: "Amend C44 for the R-POP clause (M:253, M:276) and restore or adapt `check_claims.py` (D12)." REG:400 (section-number map): "Section 4" (R-POP) "superseded by C44 (DEV:80)"; the candidates propose "C59 amends C44". META 5.1 item 6: "PREREG_v3's addendum (V3-02) names "Theorem 1(c)" wherever an Instacart number appears, so the vehicle is C59."

---

## Supplement sentences that describe the E27 body (now false or at risk)

All four are unchanged since 95c8670 (same text at the same line numbers in `git show 95c8670:publications/ecir/supplement_extra.tex`), i.e. they were written for the E27 body and never updated for the d13 body. The built `supplement.tex` carries them at +322 (AN:30).

**SX:372** (paragraph `What the replication returned (computed 2026-09-24, after the analysis freeze).`), the sentence at issue and its context:
> `\emph{Registered}: under the primary protocol the category is \nCapselSlgbmCategory{} on Santander LightGBM, \nCapselSxgbCategory{} on Santander XGBoost and \nCapselIcCategory{} on Instacart, and the test-split protocol gives \nCapselSlgbmTsCategory{}, \nCapselSxgbTsCategory{} and \nCapselIcTsCategory{}; the start control $\Delta_0$ (Santander LightGBM) is \nCapselSlgbmWzeroCategory{} under the primary protocol ($\nCapselSlgbmWzeroMin$ to $\nCapselSlgbmWzeroMax$ over the draws) and \nCapselSlgbmWzeroTsCategory{} under the test-split one. Figure~3 of the main text draws every draw.`
True while M:237-249 falls back to `fig3_capsel_ecir.pdf`; false once `fig_factorial_map_ecir.pdf` exists (V2-07). The same paragraph also labels the PREREG_v2 section 7 secondaries `\emph{Not registered (dated 2026-09-21)}` (V2-09, a C58 matter, AN:162).

**SX:394** (paragraph `T4: the realized shift against a same-cap twin.`), the sentences at issue:
> `Registered rule: if every capped pair whose share reaches half has a ratio of at least $0.5$ and no saturated cell, the figure of the main text uses the ratio as its axis and the statement that the inversion pays only where the shift was realized and nothing saturated stays in the abstract and the contributions, as a necessary condition; otherwise the statement is removed. It holds for the \nnTwinShareAtLeastHalf{} such pairs of \nnTwinPoints{}. Since the rule was registered the figure has moved to this supplement (Figure~\ref{fig:regime}) and the statement stands in Section~6 of the main text, in neither its abstract nor its contributions (deviations C20, C38); ...`
and later in the same paragraph: `The registered rule read the other way round is the same implication (a ratio below one half implies that the inversion does not pay), which is how Section~6 of the main text states it; only the following count was made after the results: the ratio is below one half in \nnRatioBelowHalf{} of the \nnTwinPoints{} capped settings, and in each of them the inverse lowered $\mapseven$.`
False in d13: no section of M states it (T-04).

**SX:410** (paragraph `T5: one weight for all labels.`):
> `\paragraph{T5: one weight for all labels.} The common weight is the exponential of the median $\ln w_j$ over labels. Rule: if more than a hundredth of the cells sit at $1.0$, Recipe (1) of the main text notes that a common weight saturates too. On Santander it leaves \nScommonSatOne\% of cells at $1.0$ and a raw score of $\nScommonRaw$, repaired to $\nScommonPlIsoPrior$; on Instacart \nIScommonSatOne\% and $\nIScommonRaw$, repaired to $\nIScommonPlIsoPrior$. A 20-label smoke test of the Instacart arm was seen before its full run.`
False in d13: Recipe (1) at M:255 has no such note; the note is in Section 3 (M:128).

**SX:412** (paragraph `T6: the cap chosen on the validation period.`):
> `\paragraph{T6: the cap chosen on the validation period.} Rule: the cap with the best validation-period raw $\mapseven$ of the weighted arm; if the calibrated selected arm trails its same-cap twin beyond the paired interval, Recipe (2) of the main text recommends the twin. Table~\ref{tab:cap_select} gives the validation scores, the selected cap, its calibrated test score and the twin's lead; the twin leads on both datasets that have a twin at the selected cap; XGBoost's selected cap had none when the rule was registered (its $c=2$ twin was trained later, for the replication; the start-control paragraphs above report it). Prior information: the test-split leads of every twin at every cap (Table~\ref{tab:twins_ci}) and the test-period raw order of the caps were known when the rule was registered, so the reported leads are not blind; the selection itself reads validation-period scores only.`
False in d13: Recipe (2) at M:255 recommends nothing about the twin (T-06).

Related d13 statements that also overstate: M:251 `every registered sentence, verbatim: \Supp{S8}` (AN risk R19: false for the PREREG_v2 and T-series sentences, which are in neither M nor S8); M:271 `\cref{sec:decision} and \Supp{S8} print every statement.`; SX:494 `\paragraph{The registered sentences, verbatim (deviation C55).} The main text's Section~6 prints the keep-weight sentence (C51 (4), C53) and C46 (4)'s utilities sentence, and its Introduction and Conclusion print C46 (4)'s budget and start sentences; every other registered statement of the factorial is printed here as generated from the analysis files, labelled with the rule that fixes it.` (factorial only; nothing for PREREG_v2/T/R-POP). SX:468's "the main text carries one clause in its Conclusion" (quoted under V3-01) is also stale.

---

## Competing forms of V2-04/V2-05, and T-06's conditional

Three texts exist for the Recipe (2) verdict; they are NOT identical:

| source | text |
|---|---|
| **E27:229** (printed 2026-09-24, C43 (b) "printed as written") | `In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility, for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.` |
| **FCS:73** (`recipe_verdict()`, R1/R4 branch) + **S11Q:29** (R3 qualifier) | `In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility.` + `, for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse.` (S11Q:56 `new = verdict[:-1] + QUALIFIER[d0]` -> identical to E27:229) |
| **CASE:55** (table of 2026-09-18) | `In our replication the twin met that bar in every draw at both selected caps with a twin, so we would not keep the weight for this utility.` |
| **CASE:82** (qualifier, added 2026-09-19) | `"..., for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse."` (identical to S11Q:29) |
| **HAND:43-44** (uniform case, "the script's sentences, unchanged") | `"the twin met that bar in every draw of every setting, so we would not keep the weight for this utility"` |
| **V2:105** (the plan's mapping phrase, not a sentence) | `"for MAP@7 at the validation-selected cap, keep the unweighted twin"` |

How they differ:
- CASE:55 says "in every draw **at both selected caps with a twin**"; FCS:73 / HAND:43-44 / E27:229 say "in every draw **of every setting**". Everything else in the main clause is identical. The qualifier (CASE:82 = S11Q:29 = E27:229 tail) is identical in all three.
- CASE:55 was written 2026-09-18 when only two settings had a twin at the selected cap (SX:412: "XGBoost's selected cap had none when the rule was registered (its $c=2$ twin was trained later, for the replication ...)"); FCS was committed with the same date and HAND (2026-09-21, author-approved) names the script's form as the one to print. C43 (b) confirms the script ran "unchanged and its sentences are printed as written". So the printed and hand-approved form is FCS:73's; CASE:55 is the superseded table text.
- REG:160-163 (PH item 1): PH:137's form `"for MAP@7 at the validation-selected cap keep the unweighted twin, as the registered draws did, for the weight as LightGBM applies it by default, while started at its weighted prior the weight was not worse."` "mixes the plan's mapping phrase (V2:105) with the filled sentence, inserts "as the registered draws did", and turns ";" into ", while". Fix: print the E27:229 sentence verbatim. Put the AN-recommended scoping ("for MAP@7 at the validation-selected cap") in the free text around it, not inside it."
- REG:179-182 (DG item 1): DG:96 quotes the CASE:55 form "at both selected caps with a twin" and calls it "restored verbatim" (DG:233); "Fix: restore FCS:73's form, and have C59 record that CASE:55 and FCS:73 disagree."
- META 5.1 item 1 (META:425): "The printed form is E27:229 / FCS:73: [the sentence]. MECH:126 has it verbatim. ... Print the E27:229 sentence verbatim; put any scoping ("for MAP@7 at the validation-selected cap") in the free text around it. C59 must record that CASE:55 and FCS:73 disagree and which form is restored. Also make T-06's conditional explicit in Recipe (2) (REGRESSION.md:167)."

T-06's conditional (REG:167): `3. **T-06's content is partial (PH:137).** Recipe (2) never states the rule "if the selected arm is below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin" (plan T6, `docs/ecir_plan.md:364-367`).` The plan text is PLAN:366-367: `Recipe (2) states this rule; if the selected arm is below its twin beyond the paired interval, Recipe (2) recommends the unweighted twin.` At E27:229 the recommendation was carried by the V2-04 sentence ("so we would not keep the weight for this utility") after "keep the weight only if it beats that twin on the utility fixed in advance, here $\mapseven$"; d13's Recipe (2) prints C46 (5)'s two-utility rule instead and no verdict.

Coexistence constraint (AN:157): a restored V2-04 is a single-utility (MAP@7, validation-selected cap, PREREG_v2) verdict standing beside C46 (5)'s two-utility factorial rule (S6-12, `\FxRecipeRule`), so it "must be scoped 'for MAP@7 at the validation-selected cap' to coexist" -- in the surrounding free text, not inside the registered sentence (REG:163).

---

## C44 and check_claims.py (summary)

- C44 (DEV:80, quoted in full above) fixed, after both R-POP results: report + Table S-R in the supplement; one Conclusion clause `"a popularity bias that a registered check confirms on Santander"`, citing Abdollahpouri et al. 2017; no Related Work sentence; no Instacart value in the main text; a claim in `scripts/check_claims.py` tying the clause to a strict P1 on Santander.
- E27:252 printed exactly that clause with `\cite{Abdollahpouri2017PopBias}` and `(\Supp{S8})`.
- d13 prints instead M:276 `a small popularity effect (PREREG\_v3)` (no citation) and M:253's Section 6 sentence with numbers (`\nRpopSArpGainPct\%` = 1.7, `\nRpopSApltNPct\%` = 0.06). Changes at a0e54b8 (14:24 UTC), 176b104 (15:40 UTC), cbe2edf (09-25 02:24 UTC); none recorded; SX:468 still says "the main text carries one clause in its Conclusion".
- `check_claims.py:242-261` (quoted above) asserts: if the body contains "registered check confirms", it must contain "registered check confirms on Santander" and `rpop_santander_mds2.json` must hold `category == "P1"`, `cond1_ARP_INV_gt_N` and `cond2_APLT_INV_lt_N` true, no ties; otherwise it returns None (passes). Since 176b104 the body says "measured", so the check is vacuous (AN D12, ANCHORS.md:257).
- The M:253 sentence still respects ADD:58 (no Instacart R-POP number in the body; V3-02 OK per AN:184) and PREREG_v4 section 7's "different comparisons" rule (S6-16 OK per AN:150).

---

## Sources read

Registered files and adjuncts (all in `C:/dev/odds-shift-slippage`, branch ecir27 at f5cb446):
- `prereg/PREREG_v1.md:120-135`; `prereg/PREREG_v2_capsel.md:8-11, :44-50, :83, :100-125`; `prereg/PREREG_v3_rpop.md:110-172`; `prereg/PREREG_v3_rpop_ADDENDUM_instacart.md` (all 64 lines); `prereg/deviations.md:1-19, :56, :58, :59, :71, :74, :77 (C41), :79 (C43), :80 (C44), :81-93 (row headers; C58 grepped)`; `docs/ecir_plan.md:334-370`.
- `docs/ecir_capsel_case_sentences.md` (all 90 lines); `docs/ecir_capsel_hand_wording.md` (all 90 lines); `code/fill_case_sentences.py` (all 152 lines); `code/apply_section11_qualifier.py` (all 70 lines); `docs/ecir_capsel_analysis_runbook.md:424-449`; `C:/dev/capsel_run_2026-09-24/pf/patch_startrec.py:1-60`; `docs/handoff_2026-09-26_next_session.md:30-45`; `C:/dev/capsel_run_2026-09-24/C55_draft.md` (first 700 characters).
- `scripts/check_claims.py:32-35, :230-275` (ecir27) and its diff against `C:/dev/oss-d13/scripts/check_claims.py`.
- E27: `git show 95c8670:publications/ecir/main.tex` lines 164-168, 203-232, 245, 250-254 (+ greps over the whole blob); `git show 95c8670:publications/ecir/supplement_extra.tex` (greps at :372, :394, :410, :412); `git show 95c8670:publications/shared/figures/numbers.tex` (the macros listed).
- d13 (`C:/dev/oss-d13`, 627d2d7, clean): `publications/ecir/main.tex:84, :128, :155, :205, :219, :222-228, :237-249, :250-256, :265-278` (+ greps); `publications/ecir/supplement_extra.tex:370-374, :392-396, :408-414, :466-469, :485-487, :494, :544-636`; `publications/ecir/fx_text.tex:1-60`; `publications/shared/figures/numbers.tex` (the macros listed).
- Git: `git show -s` / `TZ=UTC git show -s --date=iso-local` for 5fd7904, 95c8670, a0e54b8, 176b104, 05f1508, cbe2edf, aa707a2, 627d2d7, 7dc7749, 2a73e6a, d9e227f; `git branch -a --contains`; `git worktree list`; `git log 95c8670..627d2d7 -- publications/ecir/main.tex`; `git log --all -S'<phrase>' -- publications/ecir/main.tex` for 20 phrases; `git show a0e54b8 -- publications/ecir/main.tex` and `git show 176b104 -- publications/ecir/main.tex` (grepped for the anchor lines); `git -C C:/dev/ecir27-held diff --stat`.
- Stage 1 files: `fable_stage1/out/08_PREREG_ANCHOR_MAP.md:1-260, :369-397, :451-479`; `fable_stage1/agents/w3_19_regression/REGRESSION.md:140-199, :395-414`; `fable_stage1/agents/w3_20_meta/META.md:421-436` (section 5.1) and its heading list; `docs/audits/2026-09-27_stage1/agents/w0_04_prereg/ANCHORS.md:163, :257, :374, :444, :488` (via grep).

## Sources NOT read

- `prereg/PREREG_v4_factorial.md`, `PREREG_v5_factorial.md`, `PREREG_v6_factorial.md` (not needed: their results are sealed or outside C59's scope).
- `prereg/deviations.md` rows C1-C19, C21, C24-C34, C36-C37, C39-C40, C42, C45-C57 in full (C58 only grepped; C42 (e)/(g)/(i) only via AN and HAND).
- The rest of `08_PREREG_ANCHOR_MAP.md` (sections 3.3 after D2, 4.1-4.4, 5, "Sources"), `REGRESSION.md` outside the two windows, `META.md` outside 5.1, and the three architecture candidates (PH, DG, MC) themselves.
- `C:/dev/oss-d13/scripts/make_factorial_display.py`, `make_ecir.sh`, `publications/shared/make_fig_capsel.py`, `docs/audits/2026-09-20_review_rounds.md`, `docs/audits/2026-09-26_*`, `docs/audits/2026-09-27_stage1/` beyond the greps above.
- The uncommitted `main.tex` in `C:/dev/ecir27-held` (9 changed lines; not part of any commit).
- `artifacts/results/regpop/rpop_santander_mds2.json` and `artifacts/results/canonical/*_capsel_draws.json` (opened PREREG_v2/R-POP results; not needed, the macros in numbers.tex suffice).
- The EasyChair record; anything on Drive.

## Forbidden areas (confirm none opened)

None opened, listed, grepped, previewed or hashed:
- `C:/dev/capsel_run_2026-09-24/fx_results/`, `fx_logs/*.json`, `fx_logs/analysis_*.log`, `fx_logs/queue_*.out`, `fx_display_real_partial/` -- the one `find` over `C:/dev/capsel_run_2026-09-24` pruned `fx_results`, `fx_logs`, `fx_display_real_partial` and `eb_results` before descending.
- `G:/マイドライブ/06_研究/00_msc_Thesis/transfer/eb_results/factorial/` -- not touched.
- `C:/dev/msc-thesis/experiments/*factorial*` -- not touched.
- No file that prints a Santander, bookmarks or Instacart result of PREREG_v4/v5/v6 was opened; `factorial_numbers.tex` does not exist in oss-d13 (FXT comment) and was not looked for elsewhere. The `\Fx*` placeholders quoted from `fx_text.tex` are the `[FX]` dummies, not results.
- Nothing was sent to an external service. No repository file was edited; the only files written are `c59_facts.md`, `e27_main.tex` and `e27_supp.tex` in the scratchpad.

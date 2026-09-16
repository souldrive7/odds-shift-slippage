# Handoff — 2026-09-17, ECIR reconstruction (blueprint C'') after unit U1

Start here. Then read, in this order:
1. `docs/audits/reaudit_2026-09-17/plan_A11_A14_ja.md` — the verified re-audit result and blueprint C'' (Japanese; the
   paper text it proposes is English). Sections A0-A10 of the original session plan contained errors that A11 retracts;
   they are not copied here.
2. `docs/audits/reaudit_2026-09-17/fact_base.md` — verified facts, stale statements, and facts that must not be used.
3. `docs/audits/reaudit_2026-09-17/findings_digest.md` and `provenance_inventory.md` — auditor findings (all P0/P1
   items passed a refutation pass unless marked otherwise) and which machine computed what.
4. `docs/audits/reaudit_2026-09-17/grill_author_gpt_supervisor.md` — the author's revision plan (with GPT and the
   supervisor's comments). Blueprint C'' follows it except where the re-audit found it unsafe (A11-A13 say where).

Everything below was verified from files on 2026-09-17.

## 1. State

| | |
|---|---|
| Branch | `ecir27`; version before the reconstruction tagged locally as `ecir27-pre-reconstruction-2026-09-17` (= f6eeba5) |
| U1 commit | the commit that adds this file (see `git log -1`) |
| Build | `make_ecir.sh` passes: body ends on page 12, v0.4.1 macros unchanged (1,142 keys, 0 moved), supplement 18 pages |
| Not done | nothing pushed to `dev` since f6eeba5 (CI has not seen U1); EasyChair still holds the 2026-09-14 title and abstract |

Build command on this machine (the script `cd`s into `publications/ecir`, so PYTHON must be absolute):

```
export PATH="/c/Users/sould/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH"
export PYTHON="C:/dev/odds-shift-slippage/.venv/Scripts/python.exe"
bash publications/ecir/make_ecir.sh
```

If it stops with "numbers.tex was stale; regenerated", run it again (the gate regenerates and fails once by design).

## 2. What U1 changed (no main-text prose)

- `publications/shared/make_tables.py`
  - `_ci_str` keeps the sign of values that round to zero (Santander c=5 twin gap now prints `-0.000`).
  - New block "ECIR reconstruction (2026-09-17 re-audit)": `nCapWeighted` 15, `nSantTwinSettings` 8, `nSantOverPromised` 8, `nIcapTwinSettings` 3, `nIcapUnderPromised` 2, `nTwinRawTrail` 11, `nTwinMismatchWeightedAhead` 2, `SmdsFiveciTwinRawVsIso`, `XSmdsFiveciTwinRawVsIso`, `nInvHelped` 2, `seedTwinGapMin/Max` +0.028/+0.031, `IseedTwinGapMin/Max` +0.025/+0.026, `ScapSelTwinGapPoint` +0.015, `IScapSelTwinGapPoint` +0.036, `SlabelFreeAtBound` 15, `Mprior{Sraw,SplIsoPrior,Nraw,NplIsoPrior}`, `ISstackerDelta`. All are re-aggregations with asserts; deviation C29 labels them "chosen after the results".
- `publications/shared/make_fig_mulan.py` (ECIR branch only): Figure 3 legend on two rows of one-line entries; the axis label no longer overlaps it.
- `publications/ecir/supplement_extra.tex`, `publications/ecir/derive_supplement.py`:
  - **Machine names.** workstation A (EB), workstation B (AW), university compute server (pod).
  - **Instacart twins.** The "reproduces bit for bit" claim is removed.
  - **Registered wording and consequences.** T1 (lr 3e-4; the Santander T1 result), T2 (rule quoted: the share stays in the abstract), T4 (full consequence plus prior information), T6 (prior information), G1a (registered sentences), G3a (F2 not run), XGB-default (reading D), P4 (three draws trained, three stored; registered label).
  - **Table S-P.** Three categories, plus rows 2f24467, d4a45ab, 73ef212, 7b2aa13, 6503ae2, 92cbfe8, b53eb3d. The MULAN split is attributed to 7b2aa13.
- `prereg/deviations.md`: C20-C30 (re-audit record).
- `docs/audits/reaudit_2026-09-17/`: the re-audit files (user-profile paths replaced for the safety scan).

## 3. What remains (units U2-U7 of plan A13.7)

Decisions assumed unless the author overrides (plan A9/A13): title "When Weighted Odds Fail: Measuring Class-Weight
Slippage in One-vs-Rest Top-K Ranking"; abstract keeps 96% (validation-fitted) and moves 97%, the 9/2 split, the
stacker, the theorem sentence, the common weight and the library sentence to the body; T2 share restored in the
abstract; new macros approved; RQ numbering by section order with a mapping to grill numbering; MULAN 84/25 to S6;
Figure 2 row for XGBoost c=2 in grey if Figure 2C is adopted; register wording as in Table S-P's three categories.

**U2 — title, abstract, keywords, Table 1, and the printed errors in main.tex**
- **Title.** `main.tex:20,51`; `derive_supplement.py` title replacement; `scripts/export_anonymous_mirror.py:106`.
- **Abstract.** Use the plan A13.3 draft (257 words, 0 shared 4-grams with the arXiv abstract), about 240 words, macros as `$\nX$` or `\nX{}`, `\%` escaped.
  - After building, re-check the overlap against `docs/audits/reaudit_2026-09-17/arxiv_abstract_verbatim.txt`.
  - "led in none" must mean "ahead beyond its interval in none".
  - "every Santander setting loses less than predicted" is `\nnSantOverPromised{}` of `\nnSantTwinSettings{}`.
- **Keywords.** Replace the arXiv-identical set, e.g. top-K recommendation · one-vs-rest ranking · class weights · score normalization · probability calibration · gradient boosting.
- **Printed errors (all verified):**
  - `main.tex:59,70`: remove "(odds-shift)".
  - `main.tex:66`: Hu 2008 / Abdollahpouri 2017 are not inverse-popularity reweighting; quote both branches of the XGBoost tuning advice.
  - `main.tex:164`: "because at 60 rounds" → "without a leaf-step cap" (the capped twin reaches `\nISmdsFiveNraw` at 60 rounds).
  - `main.tex:219`: S-P description → three categories.
  - `main.tex:219`: G3a "inconclusive" → "indeterminate".
  - `main.tex:224`: "was never ahead" → interval wording, scoped to capped settings, Instacart MLP exception named (its twin fails to learn).
  - "minority" → "uncapped".

**U3 — cuts first (keep the page gate green)**
- Contributions number-free.
- Theorem sketch detail to S9.
- Stacker compressed to 2–3 sentences with both datasets and registered words.
- MULAN §5 compressed (selection-rule detail to S6).
- Captions shortened.
- Common-weight sentence folded; keep Recipe (1)/(2) numbering, which S8 cites.
- Fix hand-typed cross-references in `supplement_extra.tex` and `derive_supplement.py:100` in the same commit.

**U4 — additions**
- Intro: RCut / results-merging lineage; delta sentence (per-label maps not claimed as new); XGBoost/LightGBM documentation branches.
- Definition: signed decomposition as an equation, relative to the twin.
- Section order, with the RQ mapping: RQ1 decomposition and sign; RQ2 serving-time maps; RQ3 inversion under caps (Thm 1(a) sufficient only, Wang 2026 parallel); RQ4 twin decision.
- **Figure 2.** Draft B and C in the scratchpad and choose by five-second readability.
  - If C: new script, `ALLOW_FILES` in the exporter, REPRODUCE build block, and C20 extended **before** the figure edit.
  - Twin verdict described as not registered, pooled after the results, nested, one run per setting.
  - Mismatched-calibrator reversal at Santander c=5 as "chosen after the results".
  - Three-draw replication (`\nseedTwinGapMin`-`\nseedTwinGapMax`, `\nIseedTwinGapMin`-`\nIseedTwinGapMax`), uncapped only.
  - T6 prior information.
- Label-free offset only with its caveat (`\nSlabelFreeAtBound` of `\nnLabels` labels at the search bound; fitted on test-row scores). It is not a headline.

**U5 — macros final by 09-24; U6 — Related Work (Crossref-verified bib entries; see findings digest B4), Discussion, Limitations, Conclusion.**
- **Limitations:** capped settings single runs; 5 of 11 settings pair arms from different machines; P-TopFreq 0.303 is the best of four variants chosen on evaluation rows (plain `\nIptfMap`).

**U7 — terminology and anonymity (before the 10-01 mirror refresh)**
- README heading and TL;DR, `pyproject.toml:8`, `src/oddslip/README.md:3`, REPRODUCE lines with "arXiv Fig. 2"/"first version", with the matching exporter anchors.
- Scanner patterns: `odds.?shift.slippage`, `oddslip` in PDF text, bare `arXiv` with exceptions, `first version`, `v0.4.x`.
- Consider a new 4open repository ID without "oddslip" (decide by 09-21; the URL length can move the body end).

## 4. Constraints (unchanged)

- Body must end on page 12.
- No hand-typed result numbers; plain integers and number words bypass `verify_numbers.py`, so use macros.
- v0.4.1 macros and v0.4.1-tracked figures and tables are frozen.
- Experiments stop 09-24; numbers freeze 09-26.
- `supplement.tex` is generated.
- Regenerate `SHA256SUMS.txt` alone, never in the same response as an edit.
- Push only to `dev`; never push `ecir27` to `origin` before 2026-12-07.
- Author actions still open: EasyChair title/abstract paste by 2026-09-21 23:59 GMT (treat as final; used for bidding).

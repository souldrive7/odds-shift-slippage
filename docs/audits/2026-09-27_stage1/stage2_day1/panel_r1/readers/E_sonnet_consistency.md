# Consistency Reader — Report E (sonnet)

Scope: `PANEL/X/submission.pdf` (16 pp., body ends p.12) and `PANEL/X/supplement.pdf` (36 pp.), read in full. No other material consulted.

---

## A. Verdict agreement

The registered-rule paragraph ("Under the registered rule (lead on MAP@7 or rare-label recall...)") is printed **verbatim identically** in the Abstract (p.1), Section 6 "The factorial: result" (p.9), and the Conclusion (p.12). The milder-weight sentence is likewise verbatim across Section 6 (p.9) and Conclusion (p.12). This matches the paper's own claim (p.12): "The printed sentences ... follow PREREG_v4–v6 ... every statement" printed verbatim from the registration files (Supp. Table S-P). No disagreement was found in the verdict *sentences* themselves.

Table:

| Setting | Abstract (p.1) | Section 6 result para. (p.9) | Conclusion (p.12) | Table 2 "kept" cols (p.9) |
|---|---|---|---|---|
| Santander LightGBM, default start | keeps twin | keeps twin | keeps twin | N/N |
| Santander LightGBM, weighted prior | keeps twin | keeps twin | keeps twin | N/N |
| Santander XGBoost, both starts | undecided | undecided | undecided | "–" / incomplete |
| corel5k, bibtex, corel16k, enron, bookmarks — default start | keeps twin (all five) | keeps twin (all five) | keeps twin (all five) | N/N (all five) |
| bibtex, weighted prior | keeps weight | keeps weight | keeps weight | N/**W0** (at B\*; N at B60) |
| corel5k, corel16k, enron, bookmarks, weighted prior | keeps twin | keeps twin | keeps twin | N/N |
| Instacart, default start | keeps twin | keeps twin | keeps twin | N (of "N/W0") |
| Instacart, weighted prior | keeps weight | keeps weight | keeps weight | W0 (of "N/W0") |
| Santander LightGBM, milder weight, both starts | (Section 6 only) undecided | undecided | undecided | ?/? |
| 4 smaller benchmarks, milder weight, both starts | (Section 6 only) keeps twin | keeps twin | keeps twin | (Supp. Table S-H: R5/R3 marks) |

**Finding A1 (AMBIGUITY).** The Introduction (p.2–3) states the *same* Santander-XGBoost cell as **"was analysed in too few draws on Santander XGBoost"**, while the Abstract's later paragraph and Section 6/Conclusion call the identical cell **"undecided."** Table 2 marks it with a dash and the supplement (Table S-F, S-H) calls it **"incomplete."** Four different labels — "too few draws" / "undecided" / "incomplete" / "–" — are used for one pending cell across the document. This is the paper's own registered pending case (Santander XGBoost, per the task's stated caveat), so it is not a flaw in the finding itself, but a reader searching the text for "the undecided cell" will not find a single consistent term. Severity: AMBIGUITY.

**Finding A2 (COSMETIC).** The named set of "five benchmarks" (corel5k, bibtex, corel16k, enron, bookmarks) is identical everywhere it is enumerated (Intro p.2–3, Abstract p.1, Section 6 p.9, Conclusion p.12, Table 2 p.9). No membership drift was found — checked explicitly because the task flagged this as a common failure mode; it does not occur here.

**Finding A3 (AMBIGUITY).** Table 2's "kept" column reports a per-budget pair (B60/B\*) for the five benchmarks and Santander, but a per-start pair (W/W0) for Instacart, using the same "X/Y" notation for two different splits depending on the row. See E5 below for the concrete misreading this produced.

---

## B. Sign and direction of slippage

Definition 1 (p.3): "*The slippage of cell (i, j) is s_ij = (f_ij^N + ln w_j) − f_ij^W, positive for a shortfall and negative for an overshoot.*" Section 2 (p.3) states the general convention: "*Signed differences are twin minus weighted, positive when the weighted arm did worse.*" Table 1's Δ column, Figure S4's "d = twin − weighted arm," and Table S33's slippage definition ("*slippage: the shifted twin minus the weighted arm's raw score, positive when the arm loses more than predicted*") all match this convention. Table S32's "Δ0 = N − W0" and its gloss "(a negative margin value means W0 leads)" are likewise consistent.

**Finding B1 (AMBIGUITY).** The paper defines a *second*, metric-level quantity that it also calls "slippage": p.4, "Ranking consequence" paragraph: "*the second is the ranking consequence of slippage, positive when the trained ranker loses more than the promise predicts. Its sign need not match s_ij's, see Section 5 ... (the registered plans' word for this metric-level term is slippage, Supp. S8).*" The paper itself then demonstrates the disagreement, p.6: "*Capped Santander arms fall short of ln w_j (positive slippage) yet lose less than the shifted twin predicts in all 8 runs with a twin (every interval below zero).*" So a reader who has only seen Definition 1 (score-level, p.3) will, on reaching Section 5's positive-slippage example, expect the list to have gotten worse — the opposite of what is reported. The paper discloses the mismatch explicitly, but the same English word "slippage" carries two conventions with different signs across pages 3–6, and only page 4's aside tells the reader to expect that. Severity: AMBIGUITY (self-disclosed, but genuinely a place the sign must be tracked in two registers).

**Finding B2 (COSMETIC).** The realized-share quantity r_j is introduced twice with algebraically equivalent but visibly different formulas: p.4, "*r_j is the median over test rows of (f_ij^W − f_ij^N)/ln w_j*" (weighted minus twin), versus Definition 1's slippage built from (twin + ln w) minus weighted. The two are consistent (s = ln w·(1 − r)) but a reader must do the algebra; no table states the identity directly.

No other sign inconsistencies were found between the text, Table 1/2 headers, figure captions (Fig. 1, Fig. 2, Fig. S2–S6), and the supplement's Tables S32/S33/S36 — all consistently read "twin minus weighted arm, positive = twin ahead / arm did worse."

---

## C. Numbers in prose not printed in any table or figure

| Number | Location (page) | In a submission table/figure? | In the supplement? |
|---|---|---|---|
| "2Tηc = 12 nat" | p.4, cap-arithmetic paragraph | No — derived only in prose | No table gives this exact constant |
| "18% to 23% ... a registered range" | p.5 | No | Yes, prose only: Supp. "P4: the promised-shift share across training draws" gives "18% and 23% (mean 21%, standard deviation 2.0)" — still prose, never tabulated in either document |
| "on Instacart the promise predicts 32% of the drop" | p.5 | No | Not located in the supplement either |
| "median of 0.19 to 0.75 of ln w_j on Santander ... 0.02 to 0.35 on Instacart" | p.4 | Only approximately visible as scatter positions in Fig. 2 | Yes — exact per-cap values in Supp. Table S36 |
| "mean within-label AUC is 0.65 to 0.77 (twins: 0.91 to 0.93)" | p.7 | Not as a stated range | Only single cap-point AUCs appear (Supp. Table S4/S25); the range itself is not reproduced verbatim anywhere |
| "a customer split moves the calibrated weighted score by +0.0004" | p.11, Limitations | No | Supp. "T3" section states a *bound* — "a change of at most 0.01" — not the same number; the specific +0.0004 is prose-only |

**Finding C1 (AMBIGUITY — rounding).** p.6: "*a registered check (PREREG_v3) measured the mean training prevalence of the inverse's listed labels 1.7% above the twin's on Santander at c = 2.*" Supp. Table S-R gives, for that exact cell, ARP(INV) = 0.470% and ARP(N) = 0.463%. The relative difference from those two printed values is 0.470/0.463 − 1 ≈ 1.5%, not 1.7%. The "0.06%" figure in the same sentence does match Table S-R's APLT(N) = 0.060% exactly. The 1.7% figure is consistent with the underlying (unrounded) data but does not reproduce cleanly from the rounded table values as printed.

No case was found of the same number appearing twice in the body with two different values (beyond the rounding case above).

---

## D. Title and headings

**Finding D1 (CONTRADICTION).** The submission's title (p.1) is:
> "Does a Class Weight Pay? A Matched-Twin Audit of **Class-Weight Slippage** in Boosted One-vs-Rest Top-K Ranking"

The supplement's title page reads:
> "Online Supplement for: Does a Class Weight Pay? A Matched-Twin Audit of **Start Rule and Step Budget** in Boosted One-vs-Rest Top-K Ranking"

The subtitle differs verbatim ("Class-Weight Slippage" vs. "Start Rule and Step Budget") and this alternate title is repeated in the supplement's running header on every one of its 36 pages — it is not a one-off typo. Table S-P's deviation log (row P34, "deviation C41(l)–(q)") records that the title and abstract were revised, but nothing reconciles this with the supplement's unrevised title page.

**Finding D2 (AMBIGUITY).** Section 3's heading is "**From the Default Start the Promise Is Not Kept**" (p.4), but the section's own third subsection, "*From the weighted prior the arms begin on the promise and stay close to it (largely built in)*" (p.5), reports the opposite finding for the other start condition, inside the same section. The heading names only "the default start," so this is not a strict contradiction, but a reader who reads only the heading (or cites Section 3 as "the promise is not kept") will miss that the same section documents the promise being kept from the weighted prior.

All other section headings that state a claim (RQ1–RQ3, "Keep the Weight?," "What Can Be Remedied") were checked against their section's own findings/table and agree.

---

## E. Misreadings the paper invites

**(1) Direction/sign/denominator of slippage — INVITES the misreading, self-corrected only two pages later.**
Quote (p.3, Definition 1): "positive for a shortfall." Quote (p.6, Section 5): "Capped Santander arms fall short of ln w_j (positive slippage) yet lose *less* than the shifted twin predicts in all 8 runs." A reader who has internalized "positive = shortfall = worse" from Definition 1 and has not separately registered the p.4 aside ("Its sign need not match s_ij's") will wrongly conclude that positive score-level slippage implies the ranked list got worse. It does not, on Santander, capped.

**(2) The "start" read causally — the section title invites it; the Discussion explicitly blocks it.**
Section 4's title: "**RQ2: The Start Sets Slippage's Initial Value**" (p.5) and phrases like "*from the weighted prior it keeps the weight*" read, on a skim, as "the start determines the verdict." The paper directly forecloses this in Discussion (p.10): "*The start is a boundary condition of that configuration, not a cause of the verdict... the audit... says which configuration paid there.*" A reader who stops at Section 4/6 without reaching p.10 would wrongly conclude "the default start causes the weight to fail."

**(3) "Replication" read as re-training/independent reproduction rather than resampled training rows.**
p.8: "*The registered word replication names five 90% subsamples of one training set at the cap a registered rule chose for W on validation... The full-data runs are a reference, not a draw.*" This is stated once, locally, in Section 6; the word "replication" recurs elsewhere (e.g., Supp. "the registered replication (PREREG_v2_capsel)") without re-stating the definition, so a reader who encounters "replication" outside Section 6 (e.g., in the supplement, or if only skimming the abstract, which does not use the word at all) has no cue that it means resampled training rows of the *same* model/config rather than an independent re-run.

**(4) The matched "twin" read as a counterfactual or as the trained weighted model with the weight stripped out — the paper explicitly warns against this, but only on p.4, one page after first defining the twin on p.3.**
p.3 (Section 2) defines: "*N, the matched twin, the unweighted model on the same data and protocol.*" Taken alone, this reads exactly like "take the weighted model and remove the weight." p.4 then explicitly blocks that reading: "*The twin is a reference, not a counterfactual, since a weight also changes the trees [9].*" A reader who reads only the p.3 definition (e.g., stops at Definition 1, which is what a skimmer chasing the slippage formula would do) will not encounter the counterfactual disclaimer.

**(5) A misreading I fell into myself: Table 2's "kept" column (p.9).**
Table 2 uses the same slash notation ("X/Y") for two different splits in adjacent columns of the same row: in the "B60" column, "▼/▽" separates the MAP@7 category from the rare-tercile-recall@7 category; in the immediately adjacent "kept" column, "N/N" or "N/W0" separates the B60 verdict from the B\* verdict (per-budget, not per-metric) — except for the Instacart row, where "kept" instead separates the default-start (W) verdict from the weighted-prior-start (W0) verdict (per-start, not per-budget). On first pass I read the bibtex row's "kept: N/N" (W column) and "N/W0" (W0 column) as a MAP@7/rare-tercile split (by analogy with the B60 column immediately to its left) and only revised this after re-reading the caption line "Kept at B\* (Instacart: its cell) ... N the twin, W or W0 the weight." The caption does disambiguate this correctly, but the visual parallelism between adjacent columns using an identical delimiter for different splits is a genuine misreading trap.

---

## Summary

| Severity | Count |
|---|---|
| CONTRADICTION | 1 |
| AMBIGUITY | 8 |
| COSMETIC | 6 |
| **Total findings** | **15** |

CONTRADICTION: D1 (title mismatch, submission vs. supplement).
AMBIGUITY: A1 (four labels for one pending cell), A3 (kept-column dual notation), B1 (two "slippage" sign conventions), C1 (1.7%/1.5% rounding), D2 (Section 3 heading vs. its own weighted-prior subsection), E2 (start read causally until p.10), E3 ("replication" undefined outside Section 6), E4 (twin-as-counterfactual undefined between p.3 and p.4).
COSMETIC: the six Task-C untabulated numbers (12 nat; 18–23%; 32%; the two realized-share ranges; the AUC range; +0.0004 vs. "at most 0.01").

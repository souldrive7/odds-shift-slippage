# 05 Literature and novelty map

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W1-09 Literature and Novelty Auditor (`agents/w1_09_literature/NOVELTY.md`); references verified on primary/catalogue pages; UNVERIFIED items excluded from the ruling. Theory-side novelty check in `agents/w1_07_theory/THEORY.md` agrees.

**Integrator digest**
- Ruling: category (2), elements known, the combination and its operation in boosted one-vs-rest top-K ranking new. Known: ln w population shift (Elkan 2001; Saerens 2002); post-hoc offset / logit adjustment (Menon 2021); loss-calibration test of a weighted learner (Caplin, Martin & Marx 2022; JET 2025 missing from the bib); weights fading in training (Byrd & Lipton 2019; Kini 2021); start = best constant (Friedman 2001; Buhlmann & Hothorn 2007); restricted steps (Zhang & Yu 2005). Not found: per-label realized shift against a matched twin; in merged OvR top-K lists; the T*eta*c bound against ln w_j; Theorem 1(c) prevalence order; keep/drop audit against an identically calibrated twin.
- The start rule is public (docs, LightGBM issue #6807, XGBoost PR #12549 merged 2026-09-11): never claim it as a discovery. XGBoost 3.2.0's automatic intercept equals the weighted prior only for w = n_-/n_+ (packs/FABLE_NOTES N-01; THEORY.md).
- Terms: keep "class-weight slippage" with a disambiguating clause (statistics sense = a location shift; finance sense matches); alternatives "realization gap", "shift shortfall". "Promised shift" and "shifted twin" occur only in the author's preprint (anonymity fingerprint; decision request).
- Citation errors in draft 13: main.tex:78, :188 (misattributed), :80, :112, :260, :262 (smaller); references.bib:149 and RW_audit.md:358 misdescribe Caplin et al. Missing (ranked): Caplin JET 2025, Kini 2021, Zhang & Yu 2005, Prentice & Pyke 1979, Rifkin & Klautau 2004, Buhlmann & Hothorn 2007, Drummond & Holte 2000, Zadrozny-Langford-Abe 2003, Ferrari Dacrema 2019, Manmatha 2001.

---

## Full report (verbatim, w1_09_literature/NOVELTY.md)

# W1-09 Literature and Novelty Auditor: NOVELTY.md

Agent W1-09, Stage 1 (ECIR 2027 redesign around class-weight slippage). Date 2026-09-26.
Read-only on everything except this folder. No incident: no sealed file was opened (see "Forbidden areas").
All web queries were topic-only (no local paths, no project author names, no git history, no private text).
"Verified" below means the title, authors, venue and year (and DOI/pages where given) were read on a primary or
catalogue page fetched in this session (publisher, DOI registry, PMLR/NeurIPS/JMLR/arXiv, OpenAlex, Project Euclid,
NIST); "bib-verified" means verified by an earlier session per the annotation in the .bib and not re-fetched here;
"PARTIAL" and "UNVERIFIED" are marked and are not used in the ruling.

Terms follow COMMON_RULES section 4. Draft 13 = `C:/dev/oss-d13/publications/ecir/main.tex` (cited as `main.tex:line`).

---

## 0. Verdict in brief

- **Ruling: category (2).** The elements are known (population odds identity, post-hoc offset, "does a weighted
  learner report the weighted optimum?", weights fading or failing in finite training, start = best constant of the
  loss, restricted step sizes). What no verified work does is the *combination and its operation*: measure the
  realized per-label shift against an unweighted matched twin, in boosted one-vs-rest rankers whose labels are merged
  into one top-K list, bound what a capped booster can realize by T*eta*c from an API-fixed start, and turn this into a
  keep/drop audit against an identically calibrated twin.
- **The closest work is closer than draft 13 says.** Caplin, Martin & Marx (arXiv 2022) already define a test of
  whether a class-weighted binary learner reports the weighted-optimal score ("loss calibration"), and find that their
  network *does* (the promised distortion is realized) and that the analytic inversion *restores* calibration. Their
  peer-reviewed companion (J. Economic Theory 2025) shows that changing the loss weights changes *what the network
  learns*. With the Stage 1 score-level definition, class-weight slippage is the boosted, multi-label,
  twin-referenced analogue of a departure from loss calibration. The paper must say so.
- **The start rule cannot be claimed as a discovery.** Friedman (2001) and Buhlmann & Hothorn (2007) state the start
  as a choice (best constant of the loss, or 0); LightGBM documents `boost_from_average` "for faster convergence";
  a LightGBM issue (2025) shows the two API routes giving different initial scores; and an XGBoost pull request
  merged on 2026-09-11 adds "an exact class-weighted intercept when `scale_pos_weight != 1`". This supports the
  Stage 1 framing (start rule = boundary condition, never a cause) and bears on a factual claim at `main.tex:116`.
- **Term conflicts are real but not fatal.** "Slippage" in statistics means *a location shift of one population
  relative to the others* (Mosteller 1948; the "slippage configuration" of ranking-and-selection), i.e. nearly the
  *promised shift* itself, the opposite role to ours. The finance meaning (expected minus executed price) matches
  ours. "Promised shift", "shifted twin" and "class-weight slippage" have no outside use found; their only web hits
  are the author's own public preprint, which makes them an identifying fingerprint independent of the word
  "odds-shift". Recommendation: keep "class-weight slippage" with one disambiguating clause (section 3).
- **Draft 13 misdescribes or over-extends several citations** (section 5b), and its Definition 1 is metric-level
  (`main.tex:103-111`; `main.tex:133` "slippage is metric-level"), which contradicts the Stage 1 fixed term
  (score-level, never a metric difference).

---

## 1. Per-lineage map

Bib status key: **cited** = in `C:/dev/oss-d13/tex/bibliography/references.bib` (64 entries) and cited in draft 13 at
the given line; **uncited** = in that .bib, not cited; **missing** = not in the .bib.

Bib facts: the main checkout's `C:/dev/odds-shift-slippage/tex/bibliography/references.bib` (branch ecir27) has 58
entries; the six keys Wydmuch2021PSPLT, Schultheis2023GenUtil, Steck2011Popularity, Zhang2021PDA,
Luo2025GBDTImbalance and Krichene2020Sampled exist only in the d13 tree (d13 commit 05f1508). Draft 13 cites 56
distinct keys (body only; the supplements cite a subset of the same keys); every cited key resolves in the d13 .bib.
In the d13 .bib but uncited: Abdelrahman2025SmartCal, Hu2008Implicit, Instacart2017, Kang2020Decoupling,
Matsubara2024WGBoost, Sato2024TopN, Steck2018Calibrated, Thies2026LabelRankingCalib.

The "not covered" lines refer to six items:
(a) boosted one-vs-rest top-K; (b) per-label weights merged into one list; (c) finite-training realized shift;
(d) matched-twin measurement; (e) start rule as an API-fixed boundary; (f) step-budget bound.

### L1. Cost-sensitive learning and class weighting

| Work (verified) | URL / DOI | What it shows | Bib |
|---|---|---|---|
| C. Elkan. The Foundations of Cost-Sensitive Learning. IJCAI 2001, pp. 973-978. | OpenAlex record (IJCAI 2001, 973-978, abstract); ACM DL 10.5555/1642194.1642224 (HTTP 403, not read) | Rescaling theorem for the negative-class proportion; abstract: changing the class balance has little effect on classifiers produced by standard Bayesian and decision-tree learners; recommends learning on the data as given and deciding from probabilities. | cited `main.tex:80,100,260` |
| B. Zadrozny, J. Langford, N. Abe. Cost-sensitive learning by cost-proportionate example weighting. ICDM 2003, pp. 435-442. | doi:10.1109/ICDM.2003.1250950 (Crossref) | Reduction: weight examples by cost, then learn with any cost-insensitive learner. The canonical justification of example weights. | missing |
| C. Drummond, R. C. Holte. Exploiting the Cost (In)sensitivity of Decision Tree Splitting Criteria. ICML 2000, pp. 239-246. | https://mlanthology.org/icml/2000/drummond2000icml-exploiting/ | Splitting criteria that are insensitive to costs / class distribution do as well as or better than cost-sensitive ones: a tree grown under a weight need not respond to it as the population argument predicts. | missing |
| H. Masnadi-Shirazi, N. Vasconcelos. Cost-Sensitive Boosting. IEEE TPAMI 33(2):294-309 (online 2010, issue 2011). | doi:10.1109/TPAMI.2010.71 (OpenAlex) | Cost-sensitive AdaBoost/RealBoost/LogitBoost from two optimality conditions (optimal decision rule; emphasis near the cost-sensitive boundary). | cited `main.tex:260` |
| N. Nikolaou, N. Edakunni, M. Kull, P. Flach, G. Brown. Cost-sensitive boosting algorithms: Do we really need them? Machine Learning 104(2-3):359-384, 2016. | doi:10.1007/s10994-016-5572-x (OpenAlex) | 15 variants; "once calibrated, they perform equivalently"; recommends original AdaBoost + calibration + shifted threshold. | cited `main.tex:260` |
| J. Luo, Y. Yuan, S. Xu. Improving GBDT performance on imbalanced datasets: an empirical study of class-balanced loss functions. Neurocomputing 634:129896, 2025. | doi:10.1016/j.neucom.2025.129896 (OpenAlex); arXiv:2407.14381 | Weighted CE, focal, asymmetric losses in LightGBM/XGBoost/SketchBoost; binary, multi-class, multi-label; gains in F1. | cited `main.tex:260` |

- **Overlap.** The population shift ln w (Elkan) and the weighting reduction (Zadrozny et al.) are the promised
  shift; Elkan and Drummond-Holte already say tree learners may not respond to a changed class balance as the
  population argument predicts, an early qualitative form of slippage for trees.
- **Not covered.** (a)-(f). All of it is binary and decision-centred (threshold, F1, expected cost); none measures a
  realized per-label score shift, merges labels into a list, or bounds the realizable shift.

### L2. Prior-probability / label-shift correction

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| M. Saerens, P. Latinne, C. Decaestecker. Adjusting the Outputs of a Classifier to New a Priori Probabilities: A Simple Procedure. Neural Computation 14(1):21-41, 2002. | doi:10.1162/089976602753284446 (Crossref) | Posterior re-adjustment to new priors (the odds rescaling) and EM estimation of new priors. | cited `main.tex:80,100,260` |
| Z. C. Lipton, Y.-X. Wang, A. Smola. Detecting and Correcting for Label Shift with Black Box Predictors. ICML 2018, PMLR 80:3122-3130. | https://proceedings.mlr.press/v80/lipton18a.html | BBSE: estimates the shift from a black-box, possibly miscalibrated predictor's confusion matrix; corrects by importance-weighted retraining. | cited `main.tex:260` |
| A. Alexandari, A. Kundaje, A. Shrikumar. Maximum Likelihood with Bias-Corrected Calibration is Hard-To-Beat at Label Shift Adaptation. ICML 2020, PMLR 119:222-232. | https://proceedings.mlr.press/v119/alexandari20a.html (bib-verified) | EM prior adjustment works when the predictor is calibrated first (bias-corrected temperature scaling). | cited `main.tex:260` |

- **Overlap.** The inverse (subtract ln w_j) is the prior-shift adjustment with known priors; Alexandari et al. show
  it works only on calibrated scores, the probability-level cousin of "the inverse pays only where the shift was
  realized".
- **Not covered.** (a)-(f). The shift here is a deliberate training intervention, not a test-time prior change; no
  twin; nothing about finite boosting.

### L3. Logit adjustment and its relatives

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| A. K. Menon, S. Jayasumana, A. S. Rawat, H. Jain, A. Veit, S. Kumar. Long-tail learning via logit adjustment. ICLR 2021. | arXiv:2007.07314 (comment: ICLR 2021) | Logit adjustment by label frequencies "either applied post-hoc to a trained model, or enforced in the loss during training"; unifies earlier proposals. Softmax, multiclass, balanced error. | cited `main.tex:112,260` |
| J. Byrd, Z. C. Lipton. What is the Effect of Importance Weighting in Deep Learning? ICML 2019, PMLR 97:872-881. | https://proceedings.mlr.press/v97/byrd19a.html | "while importance weighting impacts models early in training, its effect diminishes over successive epochs"; L2 and batch norm partly restore it. | cited `main.tex:82` |
| G. R. Kini, O. Paraskevas, S. Oymak, C. Thrampoulidis. Label-Imbalanced and Group-Sensitive Classification under Overparameterization. NeurIPS 34, 2021 (pp. 18970-18983 per search listing). | https://proceedings.neurips.cc/paper/2021/hash/9dfcf16f0adbc5e2a55ef02db36bac7f-Abstract.html | Weighted cross-entropy fails "when training deep nets to the terminal phase of training"; for linear classifiers in that phase only multiplicative, not additive, logit adjustments change the margins (VS loss). | missing |
| K. Cao, C. Wei, A. Gaidon, N. Arechiga, T. Ma. Learning Imbalanced Datasets with Label-Distribution-Aware Margin Loss. NeurIPS 32, 2019. | https://papers.nips.cc/paper/8435-learning-imbalanced-datasets-with-label-distribution-aware-margin-loss | LDAM; a schedule that "defers re-weighting until after the initial stage": when a weight enters training matters. | missing |
| Z. Wang et al. Beyond Logit Adjustment: A Residual Decomposition Framework for Long-Tailed Reranking. COLM 2026 (arXiv:2604.01506). | arXiv (bib-verified) | Classwise plus pairwise residual on a shortlist. | cited `main.tex:183` |

- **Overlap.** "Promised shift = post-hoc additive offset" is the binary, per-label analogue of Menon et al.'s
  post-hoc logit adjustment. "Trained weights do not deliver the promised effect" is the finding of Byrd & Lipton and
  Kini et al. for over-parameterized networks (the weight's effect vanishes toward interpolation).
- **Not covered.** (a), (b) (all are a single softmax), (c) for boosting (their mechanism is interpolation / implicit
  bias, not a start and a clipped step budget), (d), (e), (f).

### L4. Case-control sampling, negative sampling and their corrections

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| R. L. Prentice, R. Pyke. Logistic disease incidence models and case-control studies. Biometrika 66(3):403-411, 1979. | doi:10.1093/biomet/66.3.403 (Crossref) | Fitting the prospective logistic model to case-control data gives the same odds-ratio estimates; only the intercept absorbs the sampling. The classic statement that a correctly specified logistic model realizes the promised shift exactly, in the intercept. | missing |
| C. F. Manski, S. R. Lerman. The Estimation of Choice Probabilities from Choice Based Samples. Econometrica 45(8):1977-1988, 1977. | doi:10.2307/1914121 (OpenAlex) | Weighted (WESML) estimation under choice-based sampling: weighting as the alternative to intercept correction. | missing (optional) |
| G. King, L. Zeng. Logistic Regression in Rare Events Data. Political Analysis 9(2):137-163, 2001. | doi:10.1093/oxfordjournals.pan.a004868 (Crossref) | Prior correction after choice-based sampling; weighting as its alternative; rare-event bias. | cited `main.tex:80,260` |
| W. Fithian, T. Hastie. Local case-control sampling: Efficient subsampling in imbalanced data sets. Annals of Statistics 42(5):1693-1724, 2014. | doi:10.1214/14-AOS1220 (Crossref, Project Euclid) | Subsampling "corrected by a post-hoc analytic adjustment to the parameters"; consistent for the risk-minimizing coefficients under misspecification, "unlike standard case-control sampling". | missing |
| X. He et al. Practical Lessons from Predicting Clicks on Ads at Facebook. ADKDD 2014, pp. 1-9. | doi:10.1145/2648584.2648589 (bib-verified; content from knowledge per its annotation) | Boosted trees + LR; re-calibration after negative downsampling. | cited `main.tex:80,260` |
| X. Yi et al. Sampling-Bias-Corrected Neural Modeling for Large Corpus Item Recommendations. RecSys 2019, pp. 269-277. | doi:10.1145/3298689.3346996 (OpenAlex) | Streaming item-frequency estimate to correct in-batch (sampled) softmax bias (logQ). | cited `main.tex:260` |
| Y. Bengio, J.-S. Senecal. Adaptive Importance Sampling to Accelerate Training of a Neural Probabilistic Language Model. IEEE TNN 19(4):713-722, 2008. | doi:10.1109/TNN.2007.912312 (OpenAlex) | Importance-sampled softmax with an adaptive proposal. | missing (optional) |
| G. Blanc, S. Rendle. Adaptive Sampled Softmax with Kernel Based Sampling. ICML 2018, PMLR 80:590-599. | https://proceedings.mlr.press/v80/blanc18a.html | Sampled softmax is biased as the sampling distribution departs from the output distribution; adaptive kernel sampling reduces the bias. | missing (optional) |

- **Overlap.** The analytic correction after sampling is the same log offset as the inverse; Prentice-Pyke and
  Fithian-Hastie say *when* it is exact (correct specification) and when not (misspecification), which is the
  population-model side of slippage.
- **Not covered.** (a)-(f). Sampling, not class weights (equivalent only at the population optimum); no
  finite-boosting realization; no cross-label list; no twin.

### L5. Boosting start (initial score / base score)

| Work / artifact | URL / DOI | What it shows | Bib |
|---|---|---|---|
| J. H. Friedman. Greedy Function Approximation: A Gradient Boosting Machine. Annals of Statistics 29(5):1189-1232, 2001. | doi:10.1214/aos/1013203451 (bib-verified, Project Euclid) | F_0 = argmin over constants of the loss; shrinkage. | cited `main.tex:96` |
| P. Buhlmann, T. Hothorn. Boosting Algorithms: Regularization, Prediction and Model Fitting. Statistical Science 22(4):477-505, 2007. | doi:10.1214/07-STS242 (OpenAlex; arXiv:0804.2752 full text) | Generic FGD: "Initialize f^[0] with an offset value. Common choices are f^[0] = argmin_c n^-1 sum L(Y_i, c) or f^[0] = 0"; BinomialBoosting default offset log(p/(1-p))/2. The start is an explicit, documented choice. | missing |
| LightGBM documentation, Parameters (`boost_from_average`, `scale_pos_weight`, `max_delta_step`). | https://lightgbm.readthedocs.io/en/latest/Parameters.html | `boost_from_average`: "adjusts initial score to the mean of labels for faster convergence"; `max_delta_step`: final max leaf output = learning_rate * max_delta_step. | missing (software doc) |
| LightGBM source, `binary_objective.hpp`, `BoostFromScore`. | https://raw.githubusercontent.com/microsoft/LightGBM/master/src/objective/binary_objective.hpp | The initial score averages labels with per-row `weights_` only; `label_weights_` (where `scale_pos_weight` acts) enter gradients and Hessians, not the start. | not citable as literature |
| LightGBM issue #6807 "Class/Sample weights vs is_unbalance/scale_pos_weight" (opened 2025-01-30, open). | LightGBM issue 6807 on GitHub (microsoft/LightGBM; the URL is shortened in this record) | Log lines: sample weights `pavg=0.500000 -> initscore=0.000000`; `scale_pos_weight/is_unbalance` `pavg=0.054960 -> initscore=-2.844622`. Practitioners already see that the two routes differ in the start. | missing (non-peer-reviewed) |
| XGBoost documentation, Intercept tutorial. | https://xgboost.readthedocs.io/en/stable/tutorials/intercept.html | "Since 2.0.0, XGBoost supports estimating the model intercept (named base_score) automatically"; objectives without a closed form are "estimated with one step Newton method". | not cited (XGBoostDocs key covers other pages, `main.tex:80`) |
| XGBoost issue #12547 (opened 2026-09-09) and PR #12549 "Restrict scale_pos_weight to logistic objectives" (merged 2026-09-11 to master). | https://github.com/dmlc/xgboost/pull/12549 (GitHub API record) | PR body: "Preserves the existing exact intercept for unweighted logistic objectives and adds an exact class-weighted intercept when `scale_pos_weight != 1`"; p0 = sum(w~ y)/sum(w~) with w~ = w * scale_pos_weight for positives. No release named. | missing; check provenance before any citation |

- **Overlap.** That the start is the best constant of the loss, that it is a choice, and that the two LightGBM API
  routes start at different constants are all public before this paper. The "weighted prior" is Friedman's F_0 of
  the weighted loss. XGBoost's maintainers have just made the class-weighted intercept exact.
- **Not covered.** (c), (d): no source measures how the start changes the *realized* shift of a finite booster or its
  cross-label ranking consequence; (f): no bound; (b): no list.

### L6. Finite iterations, shrinkage, early stopping, leaf-step clipping

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| L. Mason, J. Baxter, P. L. Bartlett, M. Frean. Boosting Algorithms as Gradient Descent. NIPS 12 (1999). | https://proceedings.neurips.cc/paper_files/paper/1999/hash/96a93ba89a5b5c6c226e49b88973f46e-Abstract.html | Boosting as functional gradient descent; convergence under weak conditions. | missing (optional) |
| T. Zhang, B. Yu. Boosting with early stopping: Convergence and consistency. Annals of Statistics 33(4):1538-1579, 2005. | doi:10.1214/009053605000000255 (Crossref, Project Euclid) | Numerical convergence to the span minimum; early stopping for consistency; "the importance of restricting the greedy search step-sizes". | missing |
| S. Rosset, J. Zhu, T. Hastie. Boosting as a Regularized Path to a Maximum Margin Classifier. JMLR 5:941-973, 2004. | https://www.jmlr.org/papers/v5/rosset04a.html | Shrunken, early-stopped boosting approximately follows an l1-constrained path; in the separable case it converges to an l1-margin maximizer. | missing (optional) |
| XGBoost documentation, Notes on Parameter Tuning, "Handle Imbalanced Dataset". | https://xgboost.readthedocs.io/en/stable/tutorials/param_tuning.html | For AUC: balance via `scale_pos_weight`; for "predicting the right probability": "you cannot re-balance the dataset" and set `max_delta_step` "to a finite number (say 1) to help convergence". | cited `main.tex:80` (XGBoostDocs) |

- **Overlap.** That a finite, step-restricted booster sits on a regularization path rather than at the population
  minimizer is standard; so "a finite booster may not reach the weighted optimum" is not new. The XGBoost docs
  explicitly separate "rank with weights" from "probabilities without reweighting, with a cap".
- **Not covered.** (b), (d), (e); (f) as a *feasibility bound on the weight's realized shift*: |F - F_0| <= T*eta*c
  is elementary once leaves are clipped; its use against ln w_j, and the prevalence-order consequence of the inverse
  (Theorem 1(c), `main.tex:165`), were not found anywhere.

### L7. Probability calibration under class weights and imbalance

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| A. Caplin, D. Martin, P. Marx. Calibrating for Class Weights by Modeling Machine Learning. arXiv:2205.04613 (v2, 2022-07-31; no journal-ref). | https://arxiv.org/abs/2205.04613 ; full text of v2 read | Prop. 2: weighted-optimal score map for a strictly proper loss; the "loss calibration curve" overlays observed calibration with that map; on CheXNeXt "while the algorithm becomes increasingly miscalibrated with higher weights, it is always very close to being loss-calibrated", and the analytic correction (Cor. 1, eq. 12) "successfully induces calibration". Sect. 4: equivalence with Dal Pozzolo et al.'s undersampling correction. | cited `main.tex:82` |
| A. Caplin, D. Martin, P. Marx. Modeling machine learning: A cognitive economic approach. Journal of Economic Theory 224:105970, 2025. | doi:10.1016/j.jet.2025.105970 (OpenAlex, RePEc) | Varying the loss (class weights) of a CNN: "changes in the loss function impact learning" (what is learned, not only how it is reported), with systematic deviations from capacity-constrained optimal learning. | missing |
| A. Niculescu-Mizil, R. Caruana. Predicting Good Probabilities with Supervised Learning. ICML 2005, pp. 625-632. | doi:10.1145/1102351.1102430 (bib-verified; Crossref re-fetch rate-limited) | Boosted trees are poorly calibrated; Platt/isotonic repair them. | cited `main.tex:188` |
| R. van den Goorbergh, M. van Smeden, D. Timmerman, B. Van Calster. The harm of class imbalance corrections for risk prediction models. JAMIA 29(9):1525-1534, 2022. | doi:10.1093/jamia/ocac093 (Crossref) | "imbalance correction may even worsen model performance": corrected models overestimate minority probability without better discrimination. | cited `main.tex:260` |
| B. C. Wallace, I. J. Dahabreh. Class Probability Estimates are Unreliable for Imbalanced Data (and How to Fix Them). ICDM 2012, pp. 695-704. | doi:10.1109/ICDM.2012.115 (bib-verified) | Imbalance itself makes estimates unreliable; balanced bagging. | cited `main.tex:260` |
| A. Dal Pozzolo, O. Caelen, R. A. Johnson, G. Bontempi. Calibrating Probability with Undersampling for Unbalanced Classification. IEEE SSCI 2015. | doi:10.1109/SSCI.2015.33 (Semantic Scholar metadata; content via Caplin et al. Sect. 4) PARTIAL | Posterior correction after undersampling (odds rescaling). | missing (optional) |
| Z. Liu. The Hidden Cost of Resampling. arXiv:2606.29720 (2026). | https://arxiv.org/abs/2606.29720 | Resampling degrades tree-ensemble calibration; recalibration restores it (bib: a class_weight control barely moves calibration). | cited `main.tex:260` |

- **Overlap (the largest).** Caplin et al. (2022) are the nearest single work: a test of whether the trained weighted
  learner realizes the promised distortion, plus the analytic inversion. Their JET (2025) companion says weights change
  what is learned. Calibrate-then-decide is Nikolaou et al.'s and Niculescu-Mizil & Caruana's lesson.
- **Not covered.** (a), (b), (d) (they compare against binned observed frequencies, not a twin; the twin needs no
  labels and isolates the weight's effect from the base learner's error), (e), (f); and they report a learner that
  *is* loss-calibrated, whereas default-start boosters are the case where it is not.

### L8. One-vs-rest score comparability and multi-label ranking

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| R. Rifkin, A. Klautau. In Defense of One-Vs-All Classification. JMLR 5:101-141, 2004. | https://www.jmlr.org/papers/v5/rifkin04a.html | OvA is as accurate as any other scheme "assuming that the underlying binary classifiers are well-tuned regularized classifiers". Its premise is exactly what a per-label weight disturbs. | missing |
| B. Zadrozny, C. Elkan. Transforming Classifier Scores into Accurate Multiclass Probability Estimates. KDD 2002, pp. 694-699. | doi:10.1145/775047.775151 (bib-verified) | Calibrate each binary score, then combine. | cited `main.tex:188,262` |
| A. K. Menon, A. S. Rawat, S. J. Reddi, S. Kumar. Multilabel reductions: what is my loss optimising? NeurIPS 32, 2019. | https://papers.nips.cc/paper/9245-multilabel-reductions-what-is-my-loss-optimising | Five reductions including one-versus-all; each consistent for precision@k or recall@k; none for both. | cited `main.tex:78` |
| K. Dembczynski, W. Kotlowski, E. Hullermeier. Consistent Multilabel Ranking through Univariate Loss Minimization. ICML 2012. | https://icml.cc/Conferences/2012/papers/661.pdf (full text) | Univariate (per-label) logistic/exponential surrogates are consistent for **rank loss**. | cited `main.tex:78` |
| M.-L. Zhang, Y.-K. Li, X.-Y. Liu, X. Geng. Binary relevance for multi-label learning: an overview. Frontiers of Computer Science 12(2):191-202, 2018 (online 2017). | doi:10.1007/s11704-017-7031-7 (OpenAlex; no abstract) PARTIAL-content | Survey of binary relevance. | missing (optional) |
| Y. Yang. A Study of Thresholding Strategies for Text Categorization. SIGIR 2001, pp. 137-145. | doi:10.1145/383952.383975 (bib-verified) | Rank-based vs per-category thresholds. | cited `main.tex:262` |
| F. Charte, A. J. Rivera, M. J. del Jesus, F. Herrera. Addressing imbalance in multilabel classification: measures and random resampling algorithms. Neurocomputing 163:3-16, 2015. | doi:10.1016/j.neucom.2014.08.091 (Semantic Scholar metadata; no abstract) PARTIAL-content | Multi-label imbalance measures and resampling. | missing (optional) |

- **Overlap.** OvR ranking by marginals is justified (Menon 2019; Dembczynski 2012) provided the binary scorers are
  well tuned and comparable (Rifkin & Klautau; Zadrozny & Elkan).
- **Not covered.** (c)-(f); and (b) as a *deliberate, known, per-label distortion* (ln w_j) whose realized part is
  measured.

### L9. Result merging and score normalization in IR

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| E. A. Fox, J. A. Shaw. Combination of Multiple Searches. TREC-2, NIST SP 500-215, 1994. | https://www-nlpir.nist.gov/projects/irlib/pubs/sp500215/sp500215_text/23_243.txt PARTIAL (venue and authors verified; CombSUM/CombMNZ definitions not in the fetched excerpt) | Combining similarity values of several runs (origin of CombSUM/CombMNZ by standard attribution). | missing |
| J. P. Callan, Z. Lu, W. B. Croft. Searching Distributed Collections with Inference Networks. SIGIR 1995, pp. 21-28. | doi:10.1145/215206.215328 (OpenAlex) | Collection selection and merging of per-collection rankings (CORI). | cited `main.tex:78,262` |
| M. Montague, J. A. Aslam. Relevance Score Normalization for Metasearch. CIKM 2001, pp. 427-433. | doi:10.1145/502585.502657 (OpenAlex) | Techniques for normalizing relevance scores "have significant effect on overall performance" of metasearch. | cited `main.tex:262` |
| R. Manmatha, T. Rath, F. Feng. Modeling score distributions for combining the outputs of search engines. SIGIR 2001, pp. 267-275. | doi:10.1145/383952.384005 (OpenAlex) | Per-engine score distributions (exponential non-relevant, normal relevant) to map scores to probabilities before combining. | missing |
| L. Si, J. Callan. A semisupervised learning method to merge search engine results. ACM TOIS 21(4):457-491, 2003. | doi:10.1145/944012.944017 (OpenAlex) | Learned per-database maps from database-specific to database-independent scores. | cited `main.tex:78,262` |
| H. Nottelmann, N. Fuhr. From Retrieval Status Values to Probabilities of Relevance for Advanced IR Applications. Information Retrieval 6(3-4):363-388, 2003. | doi:10.1023/A:1026080230789 (bib-verified) | Learned per-system maps to probabilities of relevance. | cited `main.tex:262` |

- **Overlap.** Ranking labels by separately fitted scores is structurally result merging; per-source monotone maps
  (normalization, learned probability maps) are the separable calibrators of `main.tex:188`.
- **Not covered.** (c)-(f). Merging assumes unknown source distortions; a class weight is a *known* distortion whose
  realization can be checked against a twin. That asymmetry is the IR hook (section 6).

### L10. Popularity bias, tail recommendation, calibrated recommendation

| Work | URL / DOI | What it shows | Bib |
|---|---|---|---|
| H. Abdollahpouri, R. Burke, B. Mobasher. Controlling Popularity Bias in Learning-to-Rank Recommendation. RecSys 2017, pp. 42-46. | doi:10.1145/3109859.3109912 (OpenAlex) | Regularizer trading accuracy for long-tail coverage in LTR. | cited `main.tex:262` |
| H. Steck. Item Popularity and Recommendation Accuracy. RecSys 2011, pp. 125-132. | doi:10.1145/2043932.2043957 (OpenAlex) | Popularity-stratified accuracy tunable toward the tail; a training refinement; users appreciate "only a small, if any" tail bias. | cited `main.tex:262` |
| Y. Zhang, F. Feng, X. He, T. Wei, C. Song, G. Ling, Y. Zhang. Causal Intervention for Leveraging Popularity Bias in Recommendation. SIGIR 2021, pp. 11-20. | doi:10.1145/3404835.3462875 (OpenAlex) | PDA: remove popularity confounding in training, inject desired popularity at inference. | cited `main.tex:262` |
| H. Steck. Calibrated Recommendations. RecSys 2018, pp. 154-162. | doi:10.1145/3240323.3240372 (OpenAlex) | "Calibration" = the list's genre proportions match the user's history; a different sense of the word. | uncited |
| M. Sato. Calibrating the Predictions for Top-N Recommendations. RecSys 2024, pp. 963-968. | doi:10.1145/3640457.3688177 (OpenAlex) | Probability calibration on the top-N items, by rank group with rank-dependent weights. | uncited |
| T. Joachims, A. Swaminathan, T. Schnabel (WSDM 2017); Y. Saito et al. (WSDM 2020). | doi:10.1145/3018661.3018699; doi:10.1145/3336191.3371783 (bib-verified) | Propensity weighting of biased feedback. | cited `main.tex:262` |
| M. Wydmuch, K. Jasinska-Kobus, R. Babbar, K. Dembczynski. Propensity-scored Probabilistic Label Trees. SIGIR 2021, pp. 2252-2256; E. Schultheis et al. Generalized Test Utilities for Long-Tail Performance in XMC. NeurIPS 36, 2023. | doi:10.1145/3404835.3463084 (OpenAlex); arXiv:2311.05081 | Optimal lists for PSP@k / macro-recall@k rescale unweighted marginals at inference. | cited `main.tex:262` |

- **Overlap.** The inverse's direction (toward popular labels, Theorem 1(c)) is popularity bias; plug-in rescaling
  of unweighted marginals is the XMC analogue of the shifted twin.
- **Not covered.** (c)-(f); whether a *training* weight in a *booster* delivers the tail shift it promises.

### Extra lineages asked for

| Work | URL / DOI | Relevance | Bib |
|---|---|---|---|
| W. Krichene, S. Rendle. On Sampled Metrics for Item Recommendation. KDD 2020, pp. 1748-1757. | doi:10.1145/3394486.3403226 (OpenAlex) | Audit of a common shortcut against the exact quantity ("inconsistent with their exact version"); corrections. | cited `main.tex:82` |
| M. Ferrari Dacrema, P. Cremonesi, D. Jannach. Are We Really Making Much Progress? A Worrying Analysis of Recent Neural Recommendation Approaches. RecSys 2019, pp. 101-109. | doi:10.1145/3298689.3347058 (OpenAlex) | Reality check: baselines tuned alike. The matched twin "tuned on its own" is this lesson. | missing |
| S. Rendle, W. Krichene, L. Zhang, J. Anderson. Neural Collaborative Filtering vs. Matrix Factorization Revisited. RecSys 2020, pp. 240-248. | doi:10.1145/3383313.3412488 (OpenAlex) | With proper tuning a dot product beats learned similarity. | missing (optional) |
| Y. Ji, A. Sun, J. Zhang, C. Li. A Re-visit of the Popularity Baseline in Recommender Systems. SIGIR 2020, pp. 1749-1752. | doi:10.1145/3397271.3401233 (OpenAlex) | SIGIR short on an evaluation pitfall (the MostPop baseline). | missing (optional) |
| M. Li, S. Jullien, M. Ariannezhad, M. de Rijke. A Next Basket Recommendation Reality Check. ACM TOIS 41(4), 2023. | doi:10.1145/3587153 (bib-verified) | Instacart; frequency baselines beat learned models. | cited `main.tex:82,116` |
| Santander product recommendation in academic venues | web search | No peer-reviewed study of Santander with class-weighted boosters and MAP@7 was found (only Kaggle write-ups). | n/a |

### Lineages with no citation yet in draft 13

- L6 finite boosting theory (early stopping, step-size restriction): none (only the XGBoost docs). Add Zhang & Yu 2005.
- L4 the classic case-control intercept result: only King & Zeng; Prentice & Pyke 1979 and Fithian & Hastie 2014 missing.
- L8 the OvR classic: Rifkin & Klautau 2004 missing.
- L1 the weighting reduction and tree insensitivity: Zadrozny-Langford-Abe 2003 and Drummond & Holte 2000 missing.
- L3 the "weights fail in training" line beyond Byrd & Lipton: Kini et al. 2021 and Cao et al. 2019 missing.
- L7 the peer-reviewed Caplin companion (JET 2025) missing; only the arXiv-only Caplin 2022 carries the positioning.
- L5 the start as an explicit choice beyond Friedman: Buhlmann & Hothorn 2007 and the library documentation missing.
- L9 score-distribution modelling (Manmatha 2001) and the CombSUM origin (Fox & Shaw 1994) missing (optional).

---

## 2. Novelty ruling

**Ruling: (2) elements known; the combination and its operation in boosted one-vs-rest top-K ranking are new.**

Not (1): the concept "the trained weighted learner need not deliver the population shift" and a diagnostic for it
already exist (Caplin et al.'s loss calibration). Not (3): the core measurement in this setting is in no verified
work, so the contribution need not be reduced to evaluation alone; but the empirical and boundary-condition parts
must carry the weight, not the bare concept.

Justification by the three nearest works:

1. **Caplin, Martin & Marx 2022 (arXiv; companion JET 2025).** Known from them: the weighted-optimal score map (their
   Prop. 2 is the probability form of logit q = logit p + ln w), a test of whether the trained learner reports it
   (loss calibration), and the analytic inversion. Not done: boosting; one-vs-rest with many labels merged into one
   list; a matched unweighted twin as the reference (they use binned observed frequencies); a learner that fails the
   test (theirs passes); any bound or start condition.
2. **Byrd & Lipton 2019 (with Kini et al. 2021).** Known: a trained learner's response to a weight departs from the
   population prediction and can vanish with training. Not done: the mechanism in finite boosting (start, clipped
   steps), where the realized shift can fall short *or overshoot* (saturation), and the ranking consequence across
   labels.
3. **Menon et al. 2021 (with Wydmuch et al. 2021, Schultheis et al. 2023).** Known: the post-hoc additive offset of an
   unweighted model as the principled alternative to loss weighting; plug-in rescaling of unweighted marginals is
   optimal for tail utilities. Not done: using that post-hoc shift of a twin as the *reference* against which a
   trained weighted booster's realized shift is measured, per label and row.

Two further constraints on the claim:
- **Start rule** (L5): public in the textbook (Friedman; Buhlmann & Hothorn), in the library docs, in a 2025 LightGBM
  issue and a 2026-09-11 XGBoost PR. Claimable only as "we report the realized shift under each start", never as
  "we found that the start matters", and never causally (Stage 1 rule).
- **Step-budget bound** (Theorem 1(b), `main.tex:164`): elementary once leaves are clipped; claim it as a feasibility
  check computable before training (Stage 1 already frames it so). Theorem 1(c) (`main.tex:165`, prevalence order
  after the full inverse) was not found anywhere and is the most defensible "new statement" in the paper.

**Differentiation sentences (reviewer-acceptable, with qualifiers)**

- Caplin: "Caplin et al. test whether a class-weighted binary network reports the score that minimizes its weighted
  loss (loss calibration), find that their network does, and restore calibration by inverting that map
  [Caplin2022; Caplin2025JET]. We measure the same promised-versus-realized gap per label and per row against an
  unweighted twin trained on the same data, which needs no labels and holds the base learner fixed, in boosted
  one-vs-rest rankers whose labels are merged into one top-$K$ list, where the realized shift can fall short of
  $\ln w_j$ or overshoot it."
- Byrd & Lipton / Kini: "Importance weights lose their effect as over-parameterized networks train toward zero error
  [Byrd2019; Kini2021]; in a finite booster the weight's effect on a label's score is instead bounded by where the
  booster starts and by its step budget $T\eta c$, and it can fall short or overshoot."
- Menon / XMC plug-ins: "Post-hoc logit adjustment and plug-in rescaling apply a label-dependent offset to an
  unweighted model at inference [Menon2021; Wydmuch2021PSPLT; Schultheis2023GenUtil]; we use that offset only as the
  reference point for a weighted booster, not as the recommended predictor."
- Start: "That a booster starts at the best constant of its loss is textbook [Friedman2001GBM; Buhlmann2007], and the
  libraries document how a class weight enters that constant; we do not claim the start as a finding, we report the
  realized shift under each start as a boundary condition."
- Cost-sensitive boosting / GBDT imbalance: "These works design or tune weighted boosters for one thresholded binary
  decision or for F1 [MasnadiShirazi2011; Nikolaou2016; Luo2025]; we ask whether the per-label shift is realized when
  labels are ranked against each other."
- Case-control: "For a correctly specified logistic model the sampling or weighting offset is realized exactly in the
  intercept [PrenticePyke1979; KingZeng2001]; a finite booster is not such a model, and slippage measures by how much
  it departs."

**Caveat for the score-level definition.** With slippage defined as $(f^N_{ij}+\ln w_j)-f^W_{ij}$ (Stage 1), the
nearest work moves from Menon (a list-level reference, as in draft 13's metric-level Definition 1) to Caplin (a
score-level test). The twin as reference is then the main methodological difference and must be argued explicitly
(no labels needed; holds data, configuration and base error fixed). Theorem 1 already defines
$\delta_j=D_j-\ln w_j$ as "the residual" (`main.tex:162`), which is minus the Stage 1 slippage; one name and one sign
must be chosen.

---

## 3. Term conflicts

| Term | Outside use found | Conflict? |
|---|---|---|
| slippage | **Statistics** (verified): F. Mosteller, "A k-Sample Slippage Test for an Extreme Population", Ann. Math. Statist. 19(1):58-65, 1948, doi:10.1214/aoms/1177730290: whether one population has "slipped to the right of the rest", i.e. a location shift. **Ranking and selection** (search listing only, UNVERIFIED): the "slippage configuration" (the best alternative better by the indifference-zone amount, all others equal) is the standard least-favourable configuration, e.g. Sequential Analysis 33(4), doi:10.1080/07474946.2014.961854. **Finance**: slippage = expected minus executed trade price (industry glossaries, not a primary source). **Robotics**: wheel/grasp slippage. **ML/IR**: no technical use found. | **Material but manageable.** In statistics "slippage" names the shift itself, which is our *promised* shift, the opposite role. A statistically trained ranking reviewer may read "slippage of label j" as "label j's scores moved". The finance sense (promised vs realized) is ours. |
| matched twin / twin | Epidemiology (co-twin control, matched twin studies); ML "twin networks", "twin SVM", XAI "twin systems", "digital twin". None means "the same learner without the intervention". | Low. "Matched twin" reads naturally as "identical except for one factor". |
| shifted twin | No outside use found. | None. |
| promised shift | Only web hit: the author's own public preprint. | None in meaning; **identifying fingerprint** under double-blind review. |
| realized shift | Generic; in ML only the author's preprint. | None in meaning; fingerprint when combined with "promised shift". |
| shortfall (used at `main.tex:82`) | Finance "implementation shortfall" (Perold 1988, J. Portfolio Management 14(3):4-9; publisher page redirected to login, UNVERIFIED) = paper minus realized return. | None; supports the metaphor, but one-directional. |

**Renaming candidates, ranked (only if the author wants to reduce the statistical collision):**
1. **Keep "class-weight slippage"** and add one clause at first use: "(the gap between the shift a class weight
   promises and the shift the trained ranker realizes; unrelated to the location 'slippage' of classical slippage
   tests)". Recommended: the Stage 1 terminology is fixed, the finance sense matches, the collision is with another
   community; cost about one line.
2. **"realization gap"** ("the weight's realization gap"): neutral, signed, pairs with "realized shift", no
   collision found; loses continuity with the preprint, which under double-blind review is arguably a benefit.
3. **"shift shortfall"**: intuitive, echoes implementation shortfall, but one-directional; the uncapped default-start
   arms overshoot, and a negative shortfall reads badly.

Anonymity note (not a naming conflict): "promised shift", "realized shift" and "slippage" together retrieve the
author's preprint as the top web hit even without "odds-shift". Whether that is acceptable is a venue-policy question
for the integrator; renaming (candidate 2) would reduce but not remove it.

---

## 4. Known vs what remains

| Known result | Who (verified) | What remains open for this paper |
|---|---|---|
| A positive-class weight w moves the population minimizer of a proper loss by ln w in log-odds. | Elkan 2001; Saerens et al. 2002; Caplin et al. 2022 Prop. 2 | Nothing at the population level; used as the promised shift. |
| Undo it analytically (intercept / prior correction) after sampling or weighting. | Prentice & Pyke 1979; Manski & Lerman 1977; King & Zeng 2001; He et al. 2014; Dal Pozzolo et al. 2015 (PARTIAL) | Whether the undo restores a cross-label order for a finite booster; Theorem 1(c)'s prevalence order after the full inverse. |
| Test whether a trained weighted learner reports the weighted optimum; invert it if so. | Caplin et al. 2022 (a CNN passes) | A learner family that fails (default-start boosters), measured against a twin rather than binned frequencies, per label and row. |
| Weights change what a network learns, not only how it reports. | Caplin et al. 2025 (JET) | The boosted analogue: the weight changes the trees, so a twin-referenced realized shift is needed. |
| Weights' effect fades or fails in over-parameterized training; timing matters. | Byrd & Lipton 2019; Kini et al. 2021; Cao et al. 2019 | The finite-boosting mechanism: start and T*eta*c; shortfall and overshoot (saturation). |
| Tree learners are insensitive to class balance / costs in splitting. | Elkan 2001 (abstract); Drummond & Holte 2000 | Quantifying it per label in a merged list. |
| Post-hoc logit adjustment vs loss weighting; post-hoc preferred. | Menon et al. 2021 | Post-hoc shift of a twin as a reference for measuring a weighted booster. |
| Plug-in rescaling of unweighted marginals is optimal for tail utilities. | Wydmuch et al. 2021; Schultheis et al. 2023 | Whether a training weight realizes that rescaling. |
| The boosting start is the best constant of the loss (or 0), a choice. | Friedman 2001; Buhlmann & Hothorn 2007; LightGBM docs | How the realized shift behaves under each start; a same-start twin where one exists. |
| Library routes start weighted boosters differently; XGBoost now computes an exact class-weighted intercept. | LightGBM issue #6807 (2025); XGBoost PR #12549 (2026-09-11) | Naming the start in every verdict; checking the pinned library versions (5b-g). |
| Early stopping / restricted steps regularize boosting. | Zhang & Yu 2005; Rosset et al. 2004; Friedman 2001 | A usable bound on the weight's realizable shift (T*eta*c vs ln w_j) as a pre-training check. |
| Calibrating arms alike and tuning baselines alike changes verdicts. | Nikolaou et al. 2016; Ferrari Dacrema et al. 2019 | Showing it for weighted vs unweighted boosted rankers in a registered keep/drop audit. |
| Per-source score normalization matters for merging. | Montague & Aslam 2001; Manmatha et al. 2001; Si & Callan 2003 | A known per-source distortion (ln w_j) whose realized part is measurable. |
| Popularity shifts in lists; users accept little tail bias; popularity can be injected at inference. | Abdollahpouri et al. 2017; Steck 2011; Zhang et al. 2021 | The inverse's popularity direction as a proved consequence of a small step budget (Theorem 1(c)). |

---

## 5. Reviewer-expected citations and misdescriptions

### 5a. Missing citations, ranked (all verified above)

1. **Caplin, Martin & Marx, J. Economic Theory 224:105970 (2025).** Peer-reviewed companion of the closest work;
   answers the worry that the closest reference is arXiv-only (`C:/dev/capsel_run_2026-09-24/RW_audit.md:39`).
2. **Kini et al., NeurIPS 2021.** The standard ML citation that weighted cross-entropy loses its effect at
   interpolation; an ML reviewer will pair it with Byrd & Lipton.
3. **Zhang & Yu, Ann. Statist. 2005.** Anchors the step-budget view in boosting theory ("restricting the greedy search
   step-sizes"); today L6 has no theory citation.
4. **Prentice & Pyke, Biometrika 1979** (or Fithian & Hastie 2014). When the promised shift is realized exactly
   (intercept only, correct specification) and when not (misspecification); a statistician reviewer expects it.
5. **Rifkin & Klautau, JMLR 2004.** The OvR reference; its premise ("well-tuned" binary classifiers) is what a per-label
   weight disturbs.
6. **Buhlmann & Hothorn, Stat. Sci. 2007** (plus the LightGBM `boost_from_average` documentation). The start as a
   documented choice; pre-empts "the start is a bug fix".
7. **Drummond & Holte, ICML 2000.** Tree splitting's insensitivity to class distribution; mechanism-level support for
   "a weight changes the trees less than promised".
8. **Zadrozny, Langford & Abe, ICDM 2003.** The weighting reduction behind per-label example weights.
9. **Ferrari Dacrema et al., RecSys 2019.** The canonical "tune baselines alike" reality check, for the twin tuned on
   its own.
10. **Manmatha et al., SIGIR 2001.** Score-distribution modelling for merging; strengthens the IR framing.
11. Optional: Cao et al. NeurIPS 2019 (deferred re-weighting), Rosset et al. JMLR 2004, Dal Pozzolo et al. 2015
    (PARTIAL), Ji et al. SIGIR 2020, Fox & Shaw TREC-2 (PARTIAL).

Budget advice: items 1-3 are the ones a reviewer will name; 4-6 each fit inside an existing sentence (`main.tex:80`,
`main.tex:96`, `main.tex:78`).

### 5b. Draft 13 citations that are misdescribed or over-extended

a. **`main.tex:78`** "one-vs-rest training with a proper loss is consistent for it [precision@K]
   ~\cite{Dembczynski2012Univariate,Koyejo2015Consistent,Menon2019Reductions,Wydmuch2018PLT}". Dembczynski et al. prove
   consistency for **rank loss** (ICML 2012 full text); Koyejo et al. concern instance/micro/macro-averaged thresholded
   multilabel metrics, not precision@k (NeurIPS 2015 abstract). Fix: "consistent for precision@$K$
   [Menon2019Reductions, Wydmuch2018PLT] and, for rank loss, [Dembczynski2012Univariate]"; drop Koyejo2015 here.
   Severity MEDIUM for an XMC reviewer.
b. **`main.tex:112`** "the twin under post-hoc logit adjustment~\cite{Menon2021LogitAdjust}". Menon et al. adjust
   softmax logits by label frequencies for balanced error. Fix: "the per-label binary analogue of post-hoc logit
   adjustment". LOW.
c. **`main.tex:188`** lists Rahimi2020IntraOrder and Tae2026MRP among calibrators that map "label $j$ by a
   non-decreasing $g_j$ independently of the other labels". Intra order-preserving functions act on the whole logit
   vector to preserve its top-k (only their "diagonal sub-family" is element-wise; arXiv:2003.06820 abstract); Tae &
   Lee score per-item reliability of a fixed predicted label on multiclass relevance grades (bib annotation,
   `C:/dev/oss-d13/tex/bibliography/references.bib:175`). Fix: cite Rahimi as the non-separable contrast (or "its
   diagonal sub-family"); drop or re-describe Tae. LOW-MEDIUM.
d. **`main.tex:260`** "which label-shift adaptation, rare-event regression, click prediction, retrieval and logit
   adjustment apply~\cite{Lipton2018LabelShift,...,Yi2019SamplingBias,...}". Lipton et al. correct by importance-weighted
   retraining, not by adding the log-odds shift; Yi et al.'s logQ corrects sampled-softmax bias by the item sampling
   probability (a sampling correction). Fix: "apply the same log-prior correction, to test-time priors or to
   sampling". LOW.
e. **`main.tex:262`** "the optimal list rescales unweighted marginals at inference ... like the shifted twin". The
   plug-ins rescale *probabilities* by 1/propensity or 1/prior; the shifted twin rescales *odds* by $w_j$; they agree
   only for small probabilities. Fix: "a similar rescaling (of probabilities rather than odds)". LOW.
f. **`main.tex:80`** "the XGBoost documentation sets it to $n_-/n_+$ when only a ranking metric matters and advises a
   finite \texttt{max\_delta\_step} when probabilities matter". For probabilities the tuning page says "you cannot
   re-balance the dataset" *and* set a finite `max_delta_step`; "a cross-label top-$K$ list needs both" is the draft's
   inference, not the docs'. Fix: quote "cannot re-balance" (it supports the paper). LOW-MEDIUM.
g. **`main.tex:116`** "XGBoost's own automatic intercept starts a weighted arm at its weighted prior and so runs W0".
   XGBoost PR #12549 (merged 2026-09-11 to master) "adds an exact class-weighted intercept when
   `scale_pos_weight != 1`", which implies that released versions before it did not compute that intercept exactly
   (the intercept tutorial says non-closed-form intercepts are "estimated with one step Newton method"). The draft's
   runs used XGBoost 3.2 (`C:/dev/odds-shift-slippage/docs/audit_response_ecir_2026-09.md:43`). Not a citation
   problem but a factual risk: the claim may hold only approximately for the version used, or the pre-PR intercept may
   ignore the weight. Hand to the code/tools auditor to check in the pinned version before the sentence is kept.
   HIGH (factual).
h. **Caplin et al. descriptions outside the body.** `main.tex:82` ("who repair a binary classifier's probabilities by
   modelling the learner") is accurate. But the bib annotation (`C:/dev/oss-d13/tex/bibliography/references.bib:149`:
   "it is prior work on the failure of the naive inversion") and the earlier audit's alternative Introduction sentence
   (`C:/dev/capsel_run_2026-09-24/RW_audit.md:358`: "show the inversion failing on one binary classifier") are wrong:
   Caplin et al. report that their weighted network "is always very close to being loss-calibrated" and that the
   analytic correction "successfully induces calibration" (arXiv v2, Sect. 2, Figs. 3-4). No sentence may say Caplin
   shows the inversion failing. HIGH (a reviewer who knows the paper will catch it).
i. **Definition vs fixed term.** `main.tex:103-111` defines slippage as $\Msh-M_w$ (a metric difference) and
   `main.tex:133` says "slippage is metric-level"; COMMON_RULES section 4 and the Stage 1 kickoff
   (`C:/dev/capsel_run_2026-09-24/fable_stage1/STAGE1_KICKOFF_GPT.md:52,65`) define it as score-level, never a metric
   difference. Not a citation error; flagged because it changes the nearest work (section 2 caveat).

---

## 6. ECIR / IR framing

What makes this an IR paper rather than an ML paper: the object is a **merged ranked list built from separately fitted
per-label scores**, judged by top-K utilities, with a popularity consequence. Three IR literatures give it that
identity:

1. **Result merging and score normalization.** Per-label boosters are "sources"; the class weight is a *known*
   per-source distortion; slippage is the part of that distortion the source did not realize; separable calibration is
   the per-source normalization map. Core: Montague & Aslam, CIKM 2001 (doi:10.1145/502585.502657); Si & Callan, TOIS
   2003 (doi:10.1145/944012.944017); Manmatha, Rath & Feng, SIGIR 2001 (doi:10.1145/383952.384005); Callan et al.,
   SIGIR 1995 (doi:10.1145/215206.215328).
2. **Tail utilities in XMC and recommendation.** Plug-in rules that rescale unweighted marginals at inference are the
   IR-side counterpart of the shifted twin: Wydmuch et al., SIGIR 2021 (doi:10.1145/3404835.3463084); Jain et al., KDD
   2016 (doi:10.1145/2939672.2939756).
3. **Popularity bias.** Theorem 1(c) makes the inverse a popularity re-injection whose strength is fixed by the step
   budget, the lever PDA tunes deliberately: Zhang et al., SIGIR 2021 (doi:10.1145/3404835.3462875); Abdollahpouri et
   al., RecSys 2017 (doi:10.1145/3109859.3109912); Steck, RecSys 2011 (doi:10.1145/2043932.2043957).
4. **Audit genre** (the placement the earlier AC gave): Krichene & Rendle, KDD 2020 (doi:10.1145/3394486.3403226);
   Ferrari Dacrema et al., RecSys 2019 (doi:10.1145/3298689.3347058).

Recommended five for the IR identity (all verified): Montague & Aslam 2001; Si & Callan 2003; Wydmuch et al. 2021;
Zhang et al. 2021; Krichene & Rendle 2020 (all already cited). Framing sentence that uses them: "Ranking labels by
separately fitted scores is result merging with a known, deliberate per-source distortion; the matched-twin audit asks
how much of that distortion each source realized."

---

## Sources read

- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/STAGE1_KICKOFF_GPT.md (lines 20-89, and grep for scope)
- C:/dev/capsel_run_2026-09-24/fable_stage1/ADDENDUM_CLAUDE_2026-09-26.md (lines 85-122)
- C:/dev/odds-shift-slippage/tex/bibliography/references.bib (all 582 lines)
- C:/dev/oss-d13/tex/bibliography/references.bib (lines 575-643; compared with the main-repo .bib)
- C:/dev/oss-d13/publications/ecir/main.tex (all 283 lines)
- C:/dev/oss-d13/publications/ecir/supplement.tex, supplement_extra.tex, fx_text.tex (citation keys only)
- C:/dev/capsel_run_2026-09-24/RW_audit.md (all)
- C:/dev/odds-shift-slippage/docs/audit_response_2026-09.md (grep: novelty, Caplin, related work)
- C:/dev/odds-shift-slippage/docs/audit_response_ecir_2026-09.md (grep: novelty, Caplin, base_score)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_briefing/FABLE_BRIEF.md (grep only)
- C:/dev/odds-shift-slippage/docs/audits/2026-09-26_inventory/ (file list and grep only)
- C:/dev/odds-shift-slippage/docs/handoff_2026-09-26_next_session.md (grep only)
- URLs fetched (public literature and public software pages):
  - https://api.crossref.org/works/10.1162/089976602753284446
  - https://arxiv.org/abs/2205.04613
  - https://arxiv.org/pdf/2205.04613v2 (full text via pdftotext)
  - https://www.jmlr.org/papers/v5/rifkin04a.html
  - https://api.crossref.org/works/10.1109/ICDM.2003.1250950
  - https://api.crossref.org/works/10.1214/14-AOS1220
  - https://projecteuclid.org/journals/annals-of-statistics/volume-42/issue-5/Local-case-control-sampling--Efficient-subsampling-in-imbalanced-data/10.1214/14-AOS1220.full
  - https://mlanthology.org/icml/2000/drummond2000icml-exploiting/
  - https://api.openalex.org/works?search=The%20Foundations%20of%20Cost-Sensitive%20Learning&filter=publication_year:2001
  - https://proceedings.mlr.press/v97/byrd19a.html
  - https://arxiv.org/abs/2007.07314
  - https://proceedings.neurips.cc/paper/2021/hash/9dfcf16f0adbc5e2a55ef02db36bac7f-Abstract.html
  - https://papers.nips.cc/paper/8435-learning-imbalanced-datasets-with-label-distribution-aware-margin-loss
  - https://api.crossref.org/works/10.1093/biomet/66.3.403
  - https://api.crossref.org/works/10.1093/oxfordjournals.pan.a004868
  - https://api.crossref.org/works/10.1093/jamia/ocac093
  - https://api.crossref.org/works/10.1214/009053605000000255
  - https://projecteuclid.org/journals/annals-of-statistics/volume-33/issue-4/Boosting-with-early-stopping-Convergence-and-consistency/10.1214/009053605000000255.full
  - https://proceedings.neurips.cc/paper_files/paper/1999/hash/96a93ba89a5b5c6c226e49b88973f46e-Abstract.html
  - https://www.jmlr.org/papers/v5/rosset04a.html
  - https://lightgbm.readthedocs.io/en/latest/Parameters.html
  - https://raw.githubusercontent.com/microsoft/LightGBM/master/src/objective/binary_objective.hpp
  - LightGBM issue 6807 on GitHub (microsoft/LightGBM; the URL is shortened in this record)
  - https://xgboost.readthedocs.io/en/stable/tutorials/intercept.html
  - https://xgboost.readthedocs.io/en/stable/tutorials/param_tuning.html
  - https://github.com/dmlc/xgboost/issues/12547 (GitHub API record)
  - https://github.com/dmlc/xgboost/issues/12547/timeline (GitHub API record)
  - https://github.com/dmlc/xgboost/pull/12549 (GitHub API record)
  - https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/SSCI.2015.33?fields=title,authors,venue,year,externalIds,abstract
  - https://arxiv.org/abs/2606.29720
  - https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/TKDE.2013.39?fields=title,authors,venue,year,externalIds,journal
  - https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.neucom.2014.08.091?fields=title,authors,venue,year,externalIds,journal,abstract
  - https://www-nlpir.nist.gov/projects/irlib/pubs/sp500215/sp500215_text/23_243.txt
  - https://pages.nist.gov/trec-browser/trec3/proceedings/
  - https://api.openalex.org/works?search=Modeling%20score%20distributions%20for%20combining%20the%20outputs%20of%20search%20engines
  - https://api.openalex.org/works/doi:10.1145/502585.502657
  - https://api.openalex.org/works/doi:10.1145/3109859.3109912
  - https://api.openalex.org/works/doi:10.1145/3404835.3462875
  - https://api.openalex.org/works/doi:10.1145/3240323.3240372
  - https://api.openalex.org/works/doi:10.1145/3298689.3347058
  - https://api.openalex.org/works/doi:10.1145/3394486.3403226
  - https://arxiv.org/abs/2504.18133 (checked; not about class weights; not used)
  - https://arxiv.org/abs/2407.14381
  - https://api.openalex.org/works/doi:10.1016/j.neucom.2025.129896
  - https://api.openalex.org/works/doi:10.1109/TPAMI.2010.71
  - https://api.openalex.org/works/doi:10.1007/s10994-016-5572-x
  - https://api.openalex.org/works/doi:10.1145/3404835.3463084
  - https://arxiv.org/abs/2311.05081
  - https://api.openalex.org/works/doi:10.1145/2939672.2939756
  - https://api.openalex.org/works?search=Adaptive%20importance%20sampling%20to%20accelerate%20training%20of%20a%20neural%20probabilistic%20language%20model
  - https://proceedings.mlr.press/v80/blanc18a.html
  - https://api.openalex.org/works/doi:10.1145/3298689.3346996
  - https://arxiv.org/abs/2005.02488 and https://arxiv.org/pdf/2005.02488 (checked; the claimed "initial probability" passage was not in it; not used)
  - https://api.openalex.org/works/doi:10.1007/s11704-017-7031-7
  - https://api.openalex.org/works/doi:10.1145/2043932.2043957
  - https://api.openalex.org/works/doi:10.1145/215206.215328
  - https://api.openalex.org/works?search=A%20Re-visit%20of%20the%20Popularity%20Baseline%20in%20Recommender%20Systems
  - https://api.openalex.org/works?search=Neural%20Collaborative%20Filtering%20vs.%20Matrix%20Factorization%20Revisited
  - https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-19/issue-1/A-k-Sample-Slippage-Test-for-an-Extreme-Population/10.1214/aoms/1177730290.full
  - https://api.openalex.org/works/doi:10.2307/1914121
  - https://proceedings.mlr.press/v80/lipton18a.html
  - https://ideas.repec.org/a/eee/jetheo/v224y2025ics002205312500016x.html
  - https://api.openalex.org/works/doi:10.1016/j.jet.2025.105970
  - https://arxiv.org/abs/2003.06820
  - https://proceedings.neurips.cc/paper/2015/hash/85f007f8c50dd25f5a45fca73cad64bd-Abstract.html
  - https://papers.nips.cc/paper/9245-multilabel-reductions-what-is-my-loss-optimising
  - https://icml.cc/Conferences/2012/papers/661.pdf (full text via pdftotext)
  - https://arxiv.org/abs/2006.13346 (checked; venue not verified; not used)
  - https://api.openalex.org/works?search=Boosting%20algorithms%3A%20regularization%2C%20prediction%20and%20model%20fitting&filter=publication_year:2007
  - https://arxiv.org/pdf/0804.2752 (full text via pdftotext)
  - https://api.openalex.org/works/doi:10.1145/3640457.3688177
  - https://api.openalex.org/works/doi:10.1145/944012.944017
- Web searches (topic-only queries): cost-sensitive decision-tree insensitivity; cost-proportionate weighting; local
  case-control sampling; cost-sensitive learning foundations; VS loss; LDAM; case-control logistic intercept; boosting
  as gradient descent; class weights and boosting initial score; scale_pos_weight calibration; importance weighting
  vanishing; undersampling calibration; CombSUM/CombMNZ; recommender audit genre at ECIR; "slippage" in ML, IR,
  statistics and finance; "matched twin"/"shifted twin"; "realized shift" with logit adjustment; Santander academic
  use; Imbalance-XGBoost; the Caplin companion paper; implementation shortfall.

## Sources NOT read

- The author's public arXiv preprint: NOT ACCESSED by instruction. Its title and a snippet appeared in the results of
  several topic queries; I did not open it; the snippets were used only to note that the terms are unique to it.
- dblp (bot wall), ACM DL pages (HTTP 403), CORE (403), a Semantic Scholar web page (empty): BLOCKED; replaced by
  OpenAlex, Crossref or publisher pages.
- Crossref re-fetch of Niculescu-Mizil & Caruana 2005 and the Semantic Scholar search API: BLOCKED (HTTP 429); the
  earlier bib verification is relied on.
- Perold 1988 publisher page: BLOCKED (login redirect); UNVERIFIED, not used in the ruling.
- The "slippage configuration" paper (Sequential Analysis 33(4)): search listing only, UNVERIFIED.
- Full texts of Menon 2021, Kini 2021, Zhang & Yu 2005, Rifkin & Klautau 2004, Fox & Shaw 1994: NOT ACCESSED
  (abstract or catalogue level only); content claims about them are limited to what those pages state.
- Draft 13 PDFs, mock PDFs, briefing units JSON, panel and rubric files: NOT ACCESSED (not needed for literature).

## Forbidden areas

- I did not open, list, grep or hash anything under fx_results/, fx_logs/ (*.json, analysis_*.log),
  fx_display_real_partial/, the Drive eb_results/factorial/ tree, or any msc-thesis folder containing "factorial".
  No sealed PREREG_v4/v5/v6 Santander, bookmarks or Instacart result was read.
- Near-misses: none with sealed material. Two write-discipline notes: (1) to compare citation keys I wrote four small
  key lists to the shell's /tmp and deleted them immediately; (2) WebFetch saved downloaded public PDFs (Caplin 2022,
  Dembczynski 2012, Buhlmann & Hothorn 2007, an arXiv fraud-detection paper, an IJCAI index) into the Claude
  tool-results cache; I only read them with pdftotext. No other file outside this folder was created or changed.
- External sending: all queries were topic-only; no local path, project author name, git history, unpublished data
  or private review text was sent.

## Confidence

Medium-high: every reference used in the ruling was verified on a primary or catalogue page in this session, and the
two decisive readings (Caplin's full text; the XGBoost PR body) were read verbatim; not "high" because several
contrasts rest on abstracts only, and absence of prior work is a search result, not a proof.

## Biggest concern

The positioning against Caplin et al. has been framed in project records as if they documented a failure of the
inversion (bib annotation at references.bib:149; RW_audit.md:358; and, per a search snippet, possibly the author's
preprint), whereas their own text says their weighted network is loss-calibrated and the analytic inversion succeeds.
Under the Stage 1 score-level definition, class-weight slippage is essentially a departure from Caplin's loss
calibration, measured against a matched twin instead of observed frequencies, for boosted one-vs-rest rankers. A
reviewer who knows Caplin will read an inaccurate contrast as careless or as overclaiming; stated correctly ("they
found a network that realizes the promised shift; default-start boosters need not, and a twin measures the gap without
labels") it becomes the paper's cleanest novelty argument. The second risk is the XGBoost intercept claim at
main.tex:116, which the 2026-09-11 PR suggests may hold only approximately, or not at all, in the version the draft
used.

# Integrator notes (Fable 5.1) — facts established during Stage 1, outside the agent reports

## N-01 XGBoost 3.2.0 automatic intercept vs the weighted prior (synthetic check, 2026-09-26)
Method: synthetic Gaussian features, Bernoulli labels at prevalence 0.2 / 0.02 / 0.002, n = 200,000, `xgb.train` with `binary:logistic`, one round, reading `base_score` from `save_config()`. No project data touched. Pinned/installed: xgboost 3.2.0, lightgbm 4.6.0 (requirements.txt:9-10).
Findings:
- `scale_pos_weight = 1`: intercept = logit(pi) exactly.
- `scale_pos_weight = n_-/n_+` (the paper's weight): intercept = logit 0 = the weighted prior EXACTLY (the balancing weight makes the weighted prior 0, which is also the estimator's starting point). Same for per-row sample weights n_-/n_+.
- other weights (sqrt(n_-/n_+), 2, 3 n_-/n_+): intercept is NOT the weighted prior (e.g. pi = 0.02, spw = 2: logit -1.84 vs weighted prior -3.18; spw = 145: 1.00 vs 1.10, i.e. a one-step estimate bounded at 1.0).
Consequence for the paper: main.tex:116 ("XGBoost's own automatic intercept starts a weighted arm at its weighted prior and so runs W0") is TRUE for the weights the paper uses (n_-/n_+) but the general phrasing is inexact; state it as "for w_j = n_-/n_+ the weighted prior is logit 0, which XGBoost 3.2's intercept estimate returns exactly (checked)". Literature auditor reports XGBoost PR #12549 (merged 2026-09-11, after the 3.2.0 pin) adds an exact class-weighted intercept — future versions differ; pin the version in the paper. No sqrt-weight XGBoost run exists in the registered plans (PREREG_v6 (a) is LightGBM only), so no registered result is affected.
Disposition: wording fix (T3 fact-check); goes into 15/16 and the Stage 2 prompt.

## N-02 Codex availability
Ping at ~11:00 JST 2026-09-26 returned "usage limit, try again at 1:04 PM". One retry allowed in Wave 3 (D-5).

## N-03 Plan-mode side effect on Wave 0/1 agents
Four agents (W0-01, W0-03, W1-12, plus any later) drafted deliverables into plan files because the harness's plan mode was inherited; the integrator moved the content verbatim into the agents' folders (W0-01 wrote its own after a resume). Plan mode was formally exited at ~11:40 JST; later agents write directly.

## N-04 Guardian flags to carry forward
N1: C54 (3)'s "since 2026-09-24 23:55 UTC (before any factorial result)" is after the 22:00 UTC benchmark opening -> correction deviation. N2: `fx_queue_aw.sh:51-52` will print "XGB draws for: <selected configurations>" into queue_aw.out (a selection result) -> decision request before ~09-27/28. N3/N4 applied to COMMON_RULES.

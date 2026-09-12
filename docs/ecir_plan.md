# ECIR 2027 Full Paper — working record (branch `ecir27`)

Started 2026-09-12 from `main` = `4301866` (the arXiv v1 text, tag `v0.4.1` = `5ca000f`, frozen).
Deadlines: abstract 2026-09-21 23:59 GMT, paper 2026-10-05 23:59 GMT, notification 2026-12-07.
EasyChair `ecir27`, track "Full Paper Track". LNCS, 12 pages plus references, appendices inside the 12,
double-anonymous; the arXiv preprint may exist but is not cited.

## Rules

- `ecir27` is not pushed to the public `origin` before the notification; backup and CI run on the private
  remote `dev` (`souldrive7/odds-shift-slippage-dev`).
- New numbers live in **new** result files under `artifacts/results/canonical/`. Every file tracked at
  `v0.4.1` under `publications/shared/figures/` stays byte-identical; new macros are appended. Check:
  `git diff v0.4.1 --numstat -- publications/shared/figures/numbers.tex` shows 0 deletions
  (`publications/ecir/make_ecir.sh` runs it).
- Version stays 0.4.1 until the numbers freeze (target 2026-09-26), then 0.5.0 on this branch; no tag,
  release, Zenodo record or arXiv v2 before 2026-12-07.
- The university GPU pod is used only after asking; nothing in this plan needs it.

## Experiments (new result files)

| # | Part / script | Result file | Answers | Status |
|---|---|---|---|---|
| E1 | `run_experiment.py --part metrics` (santander, instacart, santander_mlp, instacart_mlp) | `<dataset>_metrics.json` | P@7 / R@7 / NDCG@7 beside MAP@7 on every rung; deployment protocol; paired bootstrap | running |
| E1b | `--part mulan_metrics` | `mulan_metrics.json` | the same on the MULAN cells (retrained, drift vs the canonical MAP recorded) | running |
| E2 | `--part ptopfreq --dataset instacart --processed-dir <processed>` | `instacart_ptopfreq.json` | personal-frequency baselines (count / recency / popularity fallback) vs popularity and the model rungs | running |
| E3 | `--part mulan_tau_wide` | `mulan_tau_select_wide.json` | the selection rule on tau in {0,1,2,5,10,20,50,100}; the narrow-grid pick from the same OOF scores | running |
| E4 | `instacart_train/train_matched_pair.py --configs unweighted_mds0.3,unweighted_mds1,unweighted_mds5` then `capsweep_twins.py --dataset instacart --sidecar` | `instacart_capsweep_twins.json` | capped unweighted twins on Instacart (cap vs weight on both datasets) | training queued (night) |
| E5 | `santander_train/train_matched_pair_xgb.py` (10 configs) then `--dataset santander_xgb --part ladder/whatif/capsweep/tie/bootstrap/deploy/metrics` | `santander_xgb_*.json` | a second boosting library: step budget, ladder, inversion regime | training |
| E6 | `santander_train/train_matched_pair.py --features-cache … --save-margins` then `--dataset santander_margin --part margin` | `santander_margin.json` | float32 probability vs float64 vs raw margin: saturation, ties resolved, recovery (second-machine pair) | training |

Rejected after review of the Copilot/Gemini prompt (2026-09-12): tmc2007 / Corel16k (22 / 153 labels, no
scale beyond delicious 983), extra LightGBM seeds (deterministic without subsampling; the three train-row
draws exist), "universal mathematical limit" wording for float32 saturation, a serialization round-trip
control (npz is lossless; E6 covers p32 / p64 / margin). The global-popularity baseline and the
weight-magnitude sweep already exist in the paper.

## Arrays

Transferred from the training host through the shared transfer folder on 2026-09-12 (09:46–09:51) and
verified by `scripts/receive_arrays.py` (SHA-256 against `_meta.inputs`): the canonical Santander
`weighted`, the seven Instacart LightGBM arrays, the four MLP `predictions.npz` and the four all-product
MLP `.npy` memmaps. Three small `run_meta.json` files were still 0 bytes in the transfer folder (sync not
finished); the receiver skips 0-byte sources and the local copies are kept.

## Schedule

| Date | Milestone |
|---|---|
| 09-13–14 | EasyChair abstract registration (current abstract; `publications/ecir/submission/`) |
| 09-13–15 | overnight trainings (E4, E5, E6); arrays verified |
| 09-15–18 | E1 on all four datasets, E4 twins, E5 parts, E6 part; `make_tables.py` additions; ledger and docs |
| 09-21–25 | text integration on 12 body pages; supplement tables |
| **09-26** | numbers freeze; version 0.5.0 |
| 09-27–10-01 | two audit rounds (`docs/audit_response_2026-10.md`) |
| 10-01 | anonymous mirror (separate scrubbed private repo → anonymous.4open.science); `\anonurl` set |
| 10-02 | final `make_ecir.sh`; `submission/` frozen |
| **10-03** | EasyChair upload (PDF only) |

## Record

- 2026-09-12: branch, private dev remote, code for E1–E6, `make_ecir.sh` (all checks green with the
  placeholder), `make_abstract.py` (abstract 1,985 characters, 7 keywords). Submission copies:
  `submission/ecir27_full_2026-09-12.pdf` (16 pages, body to page 12) sha256 `bfbaa347…`,
  `submission/ecir27_supplement_2026-09-12.pdf` (9 pages) sha256 `e4b61e95…`.
- 2026-09-12 E2 result (`instacart_ptopfreq.json`, te split): P-TopFreq with recency tie-break and popularity fallback
  scores MAP@7 0.303 / NDCG@7 0.416, above the LightGBM unweighted raw (0.131) and the weighted+repaired (0.225)
  rungs; popularity 0.056. 6.1% of test rows have fewer than 7 previously bought label products; 63.6% of positive
  cells are repeats. Consequence for the text: the Instacart learners sit below the next-basket repeat baseline
  (they hold prod_cnt as a feature but do not exploit it with 60 trees over 4,000 labels); the matched-pair claims
  are within-pair and unaffected, and the Limitations must say so.
- EasyChair: Submission 75 (Full papers track), registered 2026-09-12 11:17 EasyChair time with the current abstract, no PDF; topics: Machine Learning and LLMs for IR, Recommender systems; student paper yes; GenAI use declared; GPUs: no (all trainers are CPU-only).
- Anonymous mirror URL: (pending)

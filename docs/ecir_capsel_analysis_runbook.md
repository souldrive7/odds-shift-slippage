# Runbook for the selected-cap analysis (2026-09-24, after T_a = 03:00 UTC = 12:00 JST)

Everything below is fixed by `prereg/PREREG_v2_capsel.md`. Nothing here chooses a number, a rule or a sentence:
the script refuses to run before T_a, logs every invocation to `artifacts/results/capsel_invocations.log`, and
prints the category from the registered rule. Do not edit the rule, the margin or the case sentences.

Paths: `E` = `C:\dev\msc-thesis\experiments\santander_product_proxy`, `I` = `…\instacart_product`,
`PY` = `C:\dev\odds-shift-slippage\.venv\Scripts\python.exe`.

## 1. Before the analysis (both machines)

- [ ] Both queues finished; `status.md` (EB) and `capsel_queue.out` (AW) show no failed config.
- [ ] Workstation A holds the Instacart full-data reference pair: `outputs_matched_pair/weighted_mds5` (trained there) and
      `outputs_matched_pair/unweighted_mds5` (trained on workstation B; found missing on A on 2026-09-19 and copied from
      Drive `transfer/aw_to_eb/arrays/instacart_unweighted_mds5/`, SHA-256 07788e8d60885d8b18661480d7770aa944e4b10413dd36f15a31fb4530077f2b,
      the hash `instacart_capsweep_twins.json` records). Without it the `--ref-*` arguments must be dropped and the reference row
      computed on workstation B from a copy of `weighted_mds5`.
- [ ] For every draw arm the arrays load, have the expected shape, are finite and in [0,1] and carry no NUL bytes;
      the analysis asserts the label arrays and the content hashes itself and refuses a draw that fails.
- [ ] AW only: the two computations of every Experiment A arm have identical content hashes. The analysis does
      this itself through `--run2-arrays`; a differing arm excludes that draw (plan section 9).
- [ ] When checking arrays with `scripts/check_capsel_arrays.py --run2`, pass `--configs` with the arms that
      were computed twice (Experiment A, the controls and the full-data pair). Experiment B and the own-cap
      twins are computed once by design, so a bare `--run2` reports them as missing second computations.
- [ ] The descriptive arms of deviation C37 live outside the governed directories (`outputs_capsel_extra`,
      `outputs_rounds_t300`, `outputs_rounds_t600`); never write an unregistered arm into a governed one.
- [ ] The working tree is clean and pushed; the analysis records the commit.
- [ ] Run the analysis from this repository, not from a training worktree. EB trains from `C:\dev\capsel-wt`
      and AW's extra arms come from `C:\dev\capsel-aw` and `C:\dev\capsel-extra`, each at a detached commit;
      checking one of them out to something else mid-queue changes the provenance a running arm records, and
      running the analysis there would record that commit instead of the released one. Check with
      `git worktree list` and `git rev-parse HEAD` before the three commands.

## 2. The three commands

Santander LightGBM (workstation B, run twice and compare the two JSONs):

```
"$PY" code/capsel_draws.py --setting santander_lgbm \
  --draw-arrays $E/outputs_capsel_draws --run2-arrays $E/outputs_capsel_draws_run2 \
  --prior-meta $E/outputs_matched_pair/unweighted/run_meta.json \
  --customer-ids $E/customer_ids/customer_ids_te.npz \
  --ref-weighted $E/outputs_matched_pair/weighted_mds2 --ref-twin $E/outputs_matched_pair/unweighted_mds2 \
  --machine-code B --out artifacts/results/canonical/santander_lgbm_capsel_draws.json
```

Santander XGBoost (the full-data twin at c=2 is the one this replication added):

```
"$PY" code/capsel_draws.py --setting santander_xgb \
  --draw-arrays $E/outputs_capsel_draws_xgb --run2-arrays $E/outputs_capsel_draws_xgb_run2 \
  --prior-meta $E/outputs_matched_pair_xgb/unweighted/run_meta.json \
  --customer-ids $E/customer_ids/customer_ids_te.npz \
  --ref-weighted $E/outputs_matched_pair_xgb/weighted_mds2 --ref-twin $E/outputs_capsel_draws_xgb/unweighted_mds2 \
  --machine-code B --out artifacts/results/canonical/santander_xgb_capsel_draws.json
```

Instacart (workstation A; one computation, as the plan allows):

```
"$PY" code/capsel_draws.py --setting instacart \
  --draw-arrays $I/outputs_capsel_draws \
  --prior-meta $I/outputs_matched_pair/unweighted/run_meta.json \
  --ref-weighted $I/outputs_matched_pair/weighted_mds5 --ref-twin $I/outputs_matched_pair/unweighted_mds5 \
  --machine-code A --out artifacts/results/canonical/instacart_capsel_draws.json
```

Each run also writes `publications/shared/figures/tab_capsel_<setting>_body.tex`.

## 3. Paper

1. `python publications/shared/make_fig_capsel.py` — writes `figures/fig3_capsel_ecir.pdf`; the float in
   `main.tex` picks it up automatically.
2. Nothing to edit for Supp. Table S-D: each analysis writes `figures/tab_capsel_<setting>_body.tex`, and the figure script merges them into `figures/tab_capsel_body.tex`, which the supplement already includes.
3. `python code/fill_case_sentences.py --dry-run`, read the sentences it chose, then run it without the flag.
   It selects among the sentences fixed on 2026-09-18 by the category each JSON reports and writes them into
   `main.tex`; every number in them is a `\nCapsel...` macro. Only the abstract's last result sentence is
   written by hand, from `docs/ecir_capsel_case_sentences.md`.
4. New macros (from the new JSONs only) via `publications/shared/make_tables.py`; v0.4.1 macros stay unchanged.
5. `ALLOW_PLACEHOLDER` must NOT be set: the build now fails while any placeholder or the XXXX mirror slug remains.

## 4. Commit order (the manifest last)

result JSONs and table bodies → `make_tables` → `verify_numbers.py` → `check_release_safety.py` →
`check_result_provenance.py` → `build_primary_arrays.py --check` → `export_public_release.py` → commit → push.
JSON from EB must be LF with no BOM before it is committed.

## 5. If something is off

- A draw is missing or its two computations differ: the category carries `(n = k)`; record it in
  `prereg/deviations.md`. Do not retrain after the cutoff (2026-09-24 14:59:59 UTC).
- The secondary protocol points the other way: print the caveat sentence of the plan, keep the primary category.
- The rule returns R2 or R5: use the matching case sentences; do not soften the registered wording, and update
  Recipe (2) through the mapping in plan section 11.

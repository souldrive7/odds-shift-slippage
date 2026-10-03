# PREREG_v16_resplit

Plain-text plan of a post-result sensitivity analysis, filed on 2026-10-03 (JST) after every result of PREREG_v1-v15 had
been opened (C1-C124) and after a pilot of four configurations with re-partitioning off (section 0 (v)), before any
configuration listed here was trained. Self-registered; nothing here is confirmatory or replaces a registered verdict. Code
committed first.

```text
PREREG_v16_resplit - 5x2 cross-validation on the four benchmarks: re-partitioned replicates (training and test rows
disjoint within each pair), with the selection step repeated inside each replicate
Filed: 2026-10-03 (JST), before any configuration below was trained.

0. What was known at filing
(i)   Everything PREREG_v15 section 0 lists, deviations C1-C124, every opened result (Tables 1-3 of revision B9, Supp. S-G
      to S-AB), and the authors' inventory of the evidence of 2026-10-03 00:20 JST (not in this repository), whose
      section 1 lists, for the objection "five overlapping 50% subsamples of one training set, one test set, one seed",
      every existing check: the registered 50% draws h0..h4 (any two share about 25% of the fit rows; one test set; the
      selection fixed on the full fit), PREREG_v2's 90% draws, the complementary halves of PREREG_v12 (b) and v13 (a) (one
      test set, no selection, n = 2), the second learner seed of PREREG_v15 (inert on the benchmarks), and no evaluation on
      any test rows other than each benchmark's MULAN test file and no replicate that repeats the selection step.
(ii)  The registered verdicts of the four benchmarks as printed in Table 2 of revision B9
      (publications/shared/figures/tab_verdict_plain_body.tex): kept arm, utilities on which it led, MAP@7 median of twin
      minus weighted.
        corel5k   default start (W vs N): twin, MAP@7, +.0223; weighted prior (W0 vs N): twin, MAP@7, +.0176; control N0
                  ahead on neither
        bibtex    W vs N: twin, rare, +.0116; W0 vs N: weight, both, -.0112; control ahead on both
        corel16k  W vs N: twin, MAP@7, +.0102; W0 vs N: twin, MAP@7, +.0107; control ahead on neither
        enron     W vs N: twin, neither, +.0120; W0 vs N: twin, neither, +.0089; control ahead on neither
        After the results (Table 2's last rows, PREREG_v11): bibtex against the tuned control: control kept (by the rule's
        default), neither, +.0020.
      The registered categories behind them (MAP@7 | rare-tercile recall@7; "R5*" = R5 with the twin not worse by more
      than the margin), artifacts/results/factorial/mulan_<dataset>_factorial.json and
      crossed/mulan_<dataset>_v11_n0twin.json:
        corel5k   B60: W-N R1 | R3; W0-N R5 | R3; W0-N0 R5 | R3.    B*: W-N R1 | R3; W0-N R4 | R3; W0-N0 R5* | R3
        bibtex    B60: W-N R4 | R1; W0-N R5* | R5; W0-N0 R4 | R4.   B*: W-N R5* | R1; W0-N R2 | R2; W0-N0 R5* | R5*
        corel16k  B60: W-N R1 | R5*; W0-N R5* | R3; W0-N0 R5* | R3. B*: W-N R1 | R3; W0-N R1 | R5*; W0-N0 R1 | R5*
        enron     B60: W-N R5 | R5*; W0-N R5 | R5*; W0-N0 R5* | R5*. B*: W-N R5* | R5*; W0-N R5 | R5; W0-N0 R5* | R5
      The keep rule (C49) at B* reads 11 of these 12 contrasts as "twin" and one (bibtex, W0 vs N) as "kept".
      Registered selections (cap/trees; B60, B*): corel5k W 1/60, 2/600; W0 inf/60, 5/600; N 2/60, 2/60; N0 1/60, 1/60.
      bibtex W 5/60, 0.7/300; W0 1/60, 0.7/180; N 5/60, 0.7/480; N0 inf/60, inf/120. corel16k W 1/60, 5/600; W0 inf/60,
      1/600; N 2/60, 2/60; N0 2/60, 2/60. enron W 5/60, 0.7/180; W0 5/60, 0.7/300; N 2/60, 2/60; N0 2/60, 2/60.
(iii) The complementary halves (PREREG_v13 (a), C78; artifacts/results/factorial/halves/), MAP@7 twin minus weighted at
      B*, halves k0 / k1: W vs N corel5k +.0250/+.0225, bibtex +.0053/+.0112, corel16k +.0062/+.0133, enron
      +.0259/+.0138; W0 vs N corel5k +.0206/+.0143, bibtex -.0174/-.0130, corel16k +.0079/+.0154, enron +.0074/+.0101;
      W0 vs N0 corel5k +.0236/+.0138, bibtex -.0098/-.0081, corel16k +.0113/+.0199, enron +.0077/+.0072. As printed in
      Section 3.2: the weight from the default start trailed the twin in 10 of 10 halves (five settings), and the weight
      from the weighted prior was ahead only on bibtex.
(iv)  The second learner seed (PREREG_v15 (b), C93): on the four benchmarks 1,380 of 1,380 registered checkpoints
      reproduced byte for byte under random_state 2 (artifacts/results/factorial/seed/mulan_v15_seed_check.json; 1,390 of
      1,390 with bookmarks); LightGBM uses the seed only for its bin sample, which these fits do not reach. A seed is
      therefore not a source of replicates here; rows are.
(v)   The pilot (2026-10-03 08:37 and 08:51 JST, workstation B, scratch outputs, this plan's code before its commit):
      code/mulan_resplit.py --pilot with re-partitioning off (the registered split of mulan_factorial.load_dataset, the
      same run_config the replicates use, 8 processes, one LightGBM thread each) retrained enron fx_w_c0.7_full,
      fx_w0_c5_full, fx_n_c2_full and fx_n0_c2_full; all 40 checkpoints equal the content SHA-256 (p_te + p_va) that the
      registered analysis files record (mulan_enron_factorial.json, crossed/mulan_enron_v11_n0twin.json), e.g.
      fx_n0_c2_full/T60 714b5490aa616ca5, fx_w0_c5_full/T600 9552770ccdc0bcd3, and the labels hash 5ebbb3e5f9243d35.
      The registered fits were made on workstation A, so for these configurations workstation B reproduces A's arrays.
      No replicate was trained and no metric was computed.
(vi)  Sizes, from the cached MULAN files (no fit): pooled rows n, the halves, the fit rows of a replicate (3/5 of a
      half) against the registered fit rows, and the registered test file:
        corel5k   n 5,000; halves 2,500/2,500; fit 1,500 (0.56 of 2,700); registered test file 500 rows
        bibtex    n 7,395; halves 3,697/3,698; fit 2,218 (0.76 of 2,928); test file 2,515
        corel16k  n 6,932; halves 3,466/3,466; fit 2,079 (0.67 of 3,112); test file 1,744
        enron     n 1,702; halves 851/851; fit 510 (0.76 of 673); test file 579
      Each replicate's fit rows are at least the registered draws' 0.5 of the registered fit rows; each test half is
      larger than the benchmark's MULAN test file.
(vii) Expectations written before filing (the inventory, section 3 (a1)): the default-start contrasts are likely to
      favour the twin again (W trailed in 10 of 10 halves); the weighted-prior contrasts on bibtex are open (R5 against
      the tuned N0 in the draws; W0 ahead of N0 on both halves). No category or keep verdict is predicted.
(viii) Nothing about any replicate: no model has been fitted on any partition of the pooled rows, and no test row
      outside each benchmark's MULAN test file has been scored by any arm.

1. Questions
Q13 With fresh test rows and the selection step repeated inside each replicate, do the registered categories and keep
    verdicts of the four benchmarks recur over ten re-partitioned replicates: W vs N and W0 vs N (PREREG_v4), W0 vs the
    tuned N0 (PREREG_v11), at B* and at B60, on MAP@7 and rare-tercile recall@7?
Q14 How large is each contrast's variation across the replicates (median, range, 5x2cv F statistic)?

2. Rows (code/mulan_resplit.py)
For each benchmark (corel5k, bibtex, corel16k sample 001, enron; the MULAN files pinned by SHA-256 as in PREREG_v4) the
MULAN train and test files are pooled: the train file's rows, then the test file's, each in file order (n rows). For
r = 0..4: perm = np.random.default_rng(100 + r).permutation(n); A_r = perm[: n // 2], B_r = perm[n // 2 :].
Replicate rep{r}A trains on A_r and is tested on B_r; rep{r}B trains on B_r and is tested on A_r: ten replicates, five
pairs. Inside the training half the registered rule of a MULAN train file applies unchanged (mulan_factorial.prepare):
the first floor(3m/5) rows of np.random.default_rng(42).permutation(m) are the fit rows, the rest the validation rows
(selection and isotonic calibration), m = the half's size. Within each replicate the fit, validation and test rows are
disjoint, and the two replicates of a pair swap training and test rows; rows are shared across pairs. No row draws.

3. Arms, grid, learner
W, W0, N exactly as PREREG_v4 and N0 exactly as PREREG_v11 (no weight, boost_from_average False), each on PREREG_v4's
grid: caps {0.3, 0.7, 1, 2, 5, uncapped}, 600 trees, learning rate 0.05, 31 leaves, random_state 42, predictions at the
checkpoints 60, 120, ..., 600, fitted on the replicate's fit rows (configurations fx_{w,w0,n,n0}_c{cap}_full): 24 per
replicate, 240 per benchmark, 960 in all. Labels without a positive in the fit rows are constant (prior fallback), as
registered. The fits run through mulan_factorial.run_config, unchanged, in a process pool with one LightGBM thread per
label (--n-jobs of at least 2, the registered thread setting).

4. Within each replicate (code/resplit_analysis.py, which calls factorial_analysis.analyse unchanged)
Selection: B60 and B* per arm on the replicate's validation rows, raw MAP@7 over rows with a positive, the registered
tie rule (fewer trees, then the smaller cap, uncapped the largest); N0's by the same rule over its own fits (PREREG_v11
section 3). Protocol: per-label isotonic regression with the prior fallback, fitted on the replicate's validation rows,
applied to its test half; test rows with at least one positive. Prior and rare tercile: the replicate's own
fx_n_cinf_full/run_meta.json (prevalence on its fit rows), as the registered analyses use the full fit's. Metrics: MAP@7
and rare-tercile recall@7. Contrasts, delta = twin minus weighted (positive = the twin leads), each arm at its own
selected cell ("own"): W vs N, W0 vs N (one analyse call, roles as registered) and W0 vs N0 (a second call with N0 in
the twin's role, PREREG_v11's --roles "w=w,w0=w0,n=n0"), at B* (primary) and B60 (secondary). Per replicate: the point
estimate and the paired row-bootstrap interval (B = 2000, seed 42; 95% and 90%).

5. Over the replicates (fixed now)
(a) Category per (benchmark, contrast, budget, metric): capsel_draws.categorize's rule with the ten replicates in place of
    the five draws, margins 0.005 MAP@7 and 0.02 rare-tercile recall@7 (PREREG_v4 section 5). categorize() reads "five" as
    the complete set (b = 0, no suffix) and any other count as a shortfall (b = max - min, "(n = k)"); here the complete
    set is ten, so resplit_analysis.categorize_over() is categorize's code with "n == 5" read as "n == 10" (identical to
    categorize for five values: tests/test_resplit.py). With all ten replicates: b = 0. With 3-9: b = max - min and
    "(n = k)". Below 3: incomplete. The literal categorize() output on the same ten values (which would treat ten as a
    shortfall) is recorded in the output as a check and is not printed.
(b) Summary: median, minimum and maximum of the ten point estimates; numbers positive, above the margin, below minus the
    margin, and with the 95% interval above or below zero.
(c) Alpaydin's combined 5x2cv F (Neural Computation 11(8), 1999): F = sum_{i,j} p_ij^2 / (2 sum_i s_i^2), p_ij the point
    estimate of replicate rep{i}{A,B}, s_i^2 = sum_j (p_ij - mean_j p_ij)^2, and its upper tail under F(10, 5), on MAP@7
    and on rare-tercile recall@7, per contrast, budget and benchmark. All ten replicates needed; undefined when every
    pair has two equal estimates. Reported as a number with its tail probability; no threshold, no decision, no word
    of section 8's list.
(d) Keep reading: the registered keep rule (C49, factorial_calsel.keep_verdict) applied to the B* categories of (a) per
    benchmark and contrast ("kept", "twin" or "undecided"), and compared with the registered reading of 0 (ii) (12
    readings; 11 "twin", 1 "kept" registered).
(e) Multiplicity: 48 categories and 48 F statistics (4 benchmarks x 3 contrasts x 2 budgets x 2 utilities) and 12 keep
    readings; no adjustment; the counts in section 7 are the only aggregates across benchmarks.
The registered verdicts stand whatever the outcome; every result of this plan is "planned after the results" and is
reported beside them, not in their place.

6. Pilot gate and checks
(a) Pilot gate (kill point K1): after the code commit and before any replicate is trained on a machine, that machine runs
    code/mulan_resplit.py --pilot on enron with the four configurations of 0 (v) against the registered hashes; all 40
    checkpoints must be identical. Otherwise that machine trains nothing under this plan.
(b) Workstation B's double computation (the standing rule for numbers computed on workstation B): every configuration B
    trains is computed twice into two output roots, and every checkpoint's content SHA-256 must agree
    (mulan_resplit.py --compare-root); B's analysis is run twice and the two outputs must be identical apart from the
    time stamp, provenance and root label (resplit_analysis.py --compare). A benchmark that does not agree is not used
    from B (section 10).
(c) Every load verifies the MULAN files against their pins; every run refuses a dirty tree and records the code commit,
    this file's commit, the machine code, library versions, thread settings and the replicate's index hashes.
(d) The analysis is sealed: categories, selections and point estimates go to <dataset>_resplit.json and
    <dataset>_resplit.log, not to the console; the opening deviation records both files' SHA-256 and the manifests'
    before either is read.

7. What prints where (scripts/make_resplit_display.py, committed with the code, before any result exists)
Macros (publications/shared/figures/resplit_numbers.tex): \nRsReplicates (10), \nRsPairs (5), \nRsBenchDone,
\nRsCategories, \nRsCatSame, \nRsKeeps, \nRsKeepSame; per benchmark, contrast, budget and utility \nRsCat..., \nRsMed...,
\nRsMin..., \nRsMax..., \nRsF..., \nRsP...; per benchmark and contrast \nRsKeep... and \nRsRegKeep...; the sentences
\nRsBodySentence and \nRsLimitSentence. Counts cover the benchmarks with all ten replicates only.
Body, Section 3.2 (Robustness), once, after the second-seed sentence (the paragraph's clause "the other checks were filed
after the results" covers it):
  four complete: "Re-tuned in \nRsReplicates{} re-partitioned replicates (training and test rows disjoint within each
                 pair) per benchmark, \nRsKeepSame{} of \nRsKeeps{} keep verdicts stood (\Supp{Table~S-RS})."
  one to three:  the same with "on \nRsBenchDone{} benchmarks" in place of "per benchmark".
  none:          nothing is printed.
  Measured on 2026-10-03 (llncs, T1, two-digit counts): 679 pt and 688 pt against two lines of 347 pt.
Limitations ("Strength of the evidence"), only if page 12 has the line, otherwise in the supplement paragraph:
  "The re-partitioned replicates share rows across pairs, cover the four benchmarks only and were filed after the
   results." (one to three complete: "cover \nRsBenchDone{} benchmarks only").
Supplement: Table S-RS (tab_resplit_body.tex; a B* block, then a B60 block; per benchmark and contrast the registered
category and the category over the replicates for both utilities, the median [min, max], F (p); at B* the registered and
the replicate keep reading), and one paragraph: the design of sections 2-5, the sizes of 0 (vi), the pilot's hashes, the
double computation's counts, the reading of categorize in 5 (a), and "planned after the results".
Nothing else changes with the outcome: no registered sentence, macro, Table 2 value, margin, rule or category; no other
sentence of the abstract, Introduction, Section 3 or Conclusion is added or reworded because of this plan's results. A
keep reading over the replicates that differs from the registered one is reported in Table S-RS and counted in the
sentence; it is not a new verdict.

8. Wording (fixed now)
First mention in the body and in the supplement: "re-partitioned replicates (training and test rows disjoint within each
pair)"; afterwards "replicates"; the design "5x2 cross-validation". Every report says "planned after the results" or
"filed after the results". Not used for this plan: "replication", "independent" for replicates, seeds or training sets,
"significant(ly)", "confirmed", "causes", "explains", "never", "fails", "equivalent" (R3 is "within the margin in every
replicate"). The F statistic is "the 5x2cv F statistic" with its tail probability, without a threshold word. Per-category
sentences, if any are printed in the supplement, take PREREG_v4 section 6's forms with "replicate" for "draw".

9. Execution
Machines (each benchmark on one machine): workstation A (EB) trains and analyses bibtex and enron (--n-jobs 14);
workstation B (AW) trains corel5k and corel16k twice (--n-jobs 20, sequentially, roots run1 and run2) and analyses run1
twice. Alternative fixed now, chosen by the author before training and recorded in a deviation: all four on workstation A
(order enron, bibtex, corel16k, corel5k).
Wall time at A's recorded rate (240 configurations each): corel5k about 80 min, bibtex about 125, corel16k about 72, enron
about 38; A about 2.7 h (bibtex and enron) or 5.2 h (all four); B about 2.5 h per computation at A's rate.
Order: code commit (4003417fbdc7); this file's commit; the branch pushed to the development remote (the author's
approval); pilot gate on each machine; training; manifests and, on B, the comparison of the two roots; sealed analyses;
transfer of A's outputs through the shared drive; opening deviation (files' SHA-256, written before any is read);
display; write-up. Exact commands: docs/resplit_runsheet_2026-10-03.md (committed with this file).
  A: python code/mulan_resplit.py --pilot --data-dir <cache> --out-root <scratch> --datasets enron --n-jobs 14
       --configs fx_w_c0.7_full,fx_w0_c5_full,fx_n_c2_full,fx_n0_c2_full
       --pilot-expected artifacts/results/factorial/mulan_enron_factorial.json
       --pilot-expected artifacts/results/factorial/crossed/mulan_enron_v11_n0twin.json --pilot-report <file>
     python code/mulan_resplit.py --machine-code A --n-jobs 14 --data-dir <cache> --out-root <A root> --datasets enron,bibtex
     python code/mulan_resplit.py --datasets enron,bibtex --data-dir <cache> --out-root <A root> --manifest <file>
     python code/resplit_analysis.py --dataset <d> --arrays <A root>/<d> --machine-code A --out <d>_resplit.json
  B: the same pilot with --n-jobs 20; training with --machine-code B --n-jobs 20 --datasets corel5k,corel16k into
     <run1> and again into <run2>; mulan_resplit.py --compare-root; two analyses of <run1> and resplit_analysis.py
     --compare.
  Display (after the opening deviation): python scripts/make_resplit_display.py --in artifacts/results/resplit
     --registered artifacts/results/factorial --out publications/shared/figures
Cut-off: every training run and analysis finished by 2026-10-04 06:00 JST (kill point K2).

10. Kill points, missing runs, opening
K1 Pilot gate not 40 of 40 on a machine: that machine trains nothing under this plan; its benchmarks move to the other
   machine only if they can finish by the cut-off; otherwise they are reported as not run.
K2 Cut-off 2026-10-04 06:00 JST: a benchmark without all ten complete replicates by then is reported as not run (its
   partial output is kept in the record, not printed); if no benchmark is complete, nothing of this plan enters the
   paper and a deviation records the stop.
K3 Workstation B's two computations or two analyses disagree: that benchmark is not used from B (rerun on A only if it
   can finish by the cut-off).
A failed configuration is rerun unchanged (same code, configuration and machine); a configuration is not replaced by
another. Each machine's results are opened once, after the deviation recording their SHA-256 is committed; nothing of
the design (rows, arms, grid, rule, margins, summaries, sentences) changes after an opening. A result that contradicts a
registered table is investigated (implementation, versions, rows) before it is reported; an unexplained contradiction is
reported as such and not used.

11. Code (committed before this file, at 4003417fbdc7)
code/mulan_resplit.py (rows, training through mulan_factorial.run_config, pilot gate, manifests, double computation),
code/resplit_analysis.py (per-replicate analysis through factorial_analysis.analyse, categories over the replicates,
5x2cv F, keep reading, sealed output, --compare), scripts/make_resplit_display.py (macros, sentences, Table S-RS rows),
tests/test_resplit.py. code/mulan_factorial.py, code/factorial_analysis.py and code/capsel_draws.py are unchanged.
```

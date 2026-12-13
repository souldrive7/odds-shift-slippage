# prereg/: the plans, the deviations log and their records

This folder holds the analysis plans that were written before the results they govern, the log of every later change,
and the records that let a reader check both. This page says what each file is, which files a third party has anchored
in time and which it has not, and where to find the things the paper refers to.

## What the folder holds

| File | What it is |
|---|---|
| `PREREG_v1.md` | the first plan file: the checks G1a, G3a, XGB-default and P4 |
| `PREREG_v2_capsel.md` | the comparison at the selected leaf-step caps over five training-row draws |
| `PREREG_v3_rpop.md`, `PREREG_v3_rpop_ADDENDUM_instacart.md` | the popularity metrics of the analytic inverse (R-POP), and an addendum on its Instacart reading |
| `PREREG_v4_factorial.md` | the factorial of weight, start and budget: the paper's main registered audit |
| `PREREG_v5_factorial.md`, `PREREG_v6_factorial.md`, `PREREG_v8_factorial.md`, `PREREG_v9_factorial.md` | extensions of the factorial, each filed before the models it lists were trained |
| `PREREG_v10_calsel.md` | two sensitivity analyses, filed after the factorial's results had been read and before their own quantities were computed |
| `PREREG_v11_crossed.md`, `PREREG_v12_folds.md`, `PREREG_v13_halves.md`, `PREREG_v15_seed.md`, `PREREG_v16_resplit.md` | extensions and sensitivity analyses planned after the registered results were known (PREREG_v16: 5x2 cross-validation re-partitioned replicates on the four benchmarks, opened by deviation C126) |
| `deviations.md` | the deviations log: one table row per entry (C1, C2, ...) |
| `ECIR_PLAN_T1-T7_excerpt.md` | the rules T1 to T7 and their amendment, quoted from a working record that is not shipped |
| `prereg_redaction.txt` | what this mirror's copies of the files above replace, with each file's SHA-256 as committed and as shipped |
| `timestamps/` | four OpenTimestamps proofs and a README of their own |

No file here carries the number v7 or v14. A draft v7 was withdrawn before registration (deviation C57).

## How to read it

Each plan is short. It says what will be computed, on which runs, and how the outcome will be worded, and most plans
say at the top what was already known when they were filed.

`deviations.md` is one long table. Each row gives what differed from a registered text, when that was recorded, and
whether any result was affected. The rows are long; search for the entry number (for example `| C46 |`). The
supplement's Section S8 states the deviations that matter for a printed result, and its Table S-P lists the plans and
the dated records the text relies on, in commit order.

## Time anchors: what a third party has dated, and what not

The OpenTimestamps proofs in `timestamps/` cover four files of the PREREG_v2 stage only: the plan
`PREREG_v2_capsel.md`, two draw-diagnostic scripts and the hand wording of the analysis day. `timestamps/README.md`
lists them with their digests and Bitcoin blocks.

PREREG_v4 to PREREG_v16 have no third-party time anchor. Their order rests on two things: the commit order recorded
in the supplement's Table S-P, and the plan digest recorded inside the result files (the `plan` block of an analysis
under `artifacts/results/factorial/` gives the plan's path, its commit and its SHA-256). PREREG_v1 and PREREG_v3 have
no proof in this folder either.

## Where the keep rule is

The rule that decides whether a weighted configuration is kept reads: "keep the weight only if it beats its twin on
one utility fixed in advance and is within the margin or ahead on the other; otherwise keep the twin." It is item (5)
of deviation C46 in `deviations.md`, filed on 2026-09-24 at 15:20 UTC (Table S-P, row P43), while the factorial's
models were training and before any factorial result was read. It is not in `PREREG_v4_factorial.md` itself.

## Digests

Table S-P prints the first 16 hexadecimal digits of each plan file's SHA-256. The full digests are the
`sha256_committed` lines of `prereg_redaction.txt`; for a plan amended after its registration the record also gives
`sha256_as_registered`, the digest Table S-P prints. The copies in this mirror differ from the committed files where
that record says so, which is why it lists `sha256_shipped` as well. This page and the excerpt are listed there too,
although they are not registrations. `REDACTIONS.txt` at the mirror's root is the same record for every other file.

## Process words

Reader panels, review reports, audits, blind tests and assessments named in these files are the authors' internal
pre-submission checks (simulated reviews; no external peer review). 'Submitted' and 'the submission' refer to uploads
of this same submission to the conference system before its deadline; labels such as B3.2 or B7.9 are internal
revision names.

## A gap in the invocation history

The invocation history `artifacts/results/factorial_invocations_history.log` is not complete: it has no line for the
30 analyses under `artifacts/results/factorial/halves/` (plans PREREG_v12 and PREREG_v13) or for four of the seven
files under `artifacts/results/factorial/calsel/` (PREREG_v10), all of which were run on workstation A.

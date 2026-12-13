# Audit of the external review of 2026-09-22

Read-only when it was written; the two sentences its section 1 recommends were approved the same day and are
prepared as `patch_bodyback.py` for the analysis day. Nothing in `publications/` changed.

Base: `ecir27` at f3c49a9, body as built from the V6.6 source with the prepared layers. Candidates live in the
scratch worktree only. All counts below were measured on that build, not quoted from the external review.

## 0. What was verified mechanically

| claim in the external review | measured | verdict |
|---|---|---|
| about 36 `Supp.` pointers | **37** | confirmed |
| about 25 `Supp. S8` pointers | **25** | confirmed |
| about 2 numbered figures in the body | 3 figure environments; the third is conditional on a file that does not exist before the analysis day, so **2** in the current PDF | confirmed |
| about 1 numbered table | **1** | confirmed |
| placeholders remain | **5** (`[REPL-RESULT]`, `[START-CONTROL]`, `[START-CONTROL-DECISION]`, `[RECIPE-VERDICT]`, `[CONCLUSION-VERDICT]`) | confirmed, and by design: they are filled from the registered analysis on 2026-09-24 |

So the external review's arithmetic is right. What follows is whether its inference from that arithmetic is right.

## 1. The decisive test: can the body be judged without the supplement?

Four readers were given the **body PDF alone**, no supplement, and asked the external review's own seven questions.
All four answered **"mostly"**. Every one of them located, quoting the body: the three research questions, the
primary comparison and its protocol, the registered margin of 0.005, the bootstrap and the interval rule, the
registered start control and its narrow registration scope, and the per-dataset verdict.

This is not a new observation for this project: more than forty calibrated blind reviews of this paper over the past
week were all run on the body alone, and not one of them reported a missing definition, a missing protocol or a
missing verdict. Their complaints were framing, single runs and density. The hypothesis that the body is not
self-standing is therefore **not supported** in the strong form the external review states it.

What the four readers could not get from the body, named repeatedly:

| missing from the body | named by | where it is | my reading |
|---|---|---|---|
| the registration ledger (commit, status, whether inputs had been seen; Table S-P) | 4 of 4 | Supp. | belongs in the supplement, but the body should say in one clause what the ledger contains |
| proofs of Proposition 1, Proposition 2, Theorem 1 | 4 of 4 | Supp. S9 | belongs in the supplement; standard for a 12-page LNCS body |
| the five registered outcome categories, and which one the rule returned | 3 of 4 | Supp. / the plan | **should be in the body**: it is the decision rule itself |
| the registered tail-utility test: definition, metric, result | 3 of 4 | Supp. S8 | **should be in the body in one sentence**: the body currently says only "indeterminate" |
| the per-draw values behind the replication figure (Table S-D) | 2 of 4 | Supp. | the figure carries them from 2026-09-24; no change needed |
| the MLP architecture, the bootstrap construction, the 11-benchmark setup | 1-2 of 4 | Supp. S8/S6 | belongs in the supplement |

So the supplement dependency that actually costs review points is **two items**, not twenty-five.

## 2. Is S8 a second results section?

Partly. Of the 25 S8 pointers, I classified every one by reading its sentence:

| function | count | example |
|---|---|---|
| the headline number is in the body, S8 holds the full numbers or the method | 17 | "holds 12.4% of its cells at 1.0 in float64 against 12.1% in float32 (Supp. S8)" |
| method or configuration detail with no number in the body, and none needed | 5 | "a shared-trunk MLP is the third learner (Supp. S8)" |
| a conclusion is stated in the body and its value is only in S8 | **3** | the registered stacker; the tail-utility test; the Instacart start control per setting |

Three pointers of 25 fit the "second results section" description. The impression the external review reports is
real, but it is produced by the **density of pointers**, not by evidence hiding: seventeen of them are
"the full numbers are there", attached to a claim whose number the reader already has.

## 3. Decisions on the ten questions

| # | question | decision | reason |
|---|---|---|---|
| 1 | too much redirection to the supplement | **PARTIAL ACCEPT** | the count is real, the consequence is not; fix the two items of section 1, do not chase the count |
| 2 | S8 is a second results section | **PARTIAL ACCEPT** | true for 3 of 25 pointers; move those three readings into the body |
| 3 | simplify or split Figure 1 | **REJECT for the body, ACCEPT for the caption** | the decomposition panel was measured against alternatives twice this week: replacing it with a schematic lost 4 of 6 readers, and readers call it "the paper's strongest claim to contribution". Splitting it costs a fourth float, about 28 lines, which the page budget does not have. What is fixable without cost is the caption's three-claim bold lead |
| 4 | move Figure 2 next to Theorem 1 | **ACCEPT in principle, defer** | it is the right move and costs nothing in floats; it must be measured on the filled layout, because the paper's page breaks move by up to eleven lines when a float changes page |
| 5 | add a registered-decision figure or table | **REJECT as new work** | the paper already has it: the replication figure prints every draw's difference, the margin band and the category, and it enters the body on 2026-09-24. Adding a second display of the same thing duplicates |
| 6 | split Section 6 into registered decision and diagnostics | **ACCEPT in principle, defer to 09-24** | the diagnosis is right: six paragraphs carry the decision, the start control, the protocol trap, the scope and the recipe. The split is a reordering of existing text, so it costs no page, but it must be done after the fills because the registered sentences land in that section |
| 7 | make evidence status explicit | **PARTIAL ACCEPT** | it is already explicit in words ("registered", "not registered (dated)", "exploratory", "descriptive") and readers can separate the tiers; what is missing is the ledger's summary and the categories, per section 1 |
| 8 | add a main results table to the body | **REJECT as stated, PARTIAL ACCEPT in one form** | Table 1 is the start table and the replication figure is the result display. A five-row protocol table was built and tested: 6 of 6 readers preferred it, significance better in 6 of 6, but it costs about 19 lines and duplicates Figure 1's ladder in one column |
| 9 | fix the significance framing on the finite-model audit | **ACCEPT** | this is the same conclusion the internal work reached: the contributions and Section 6 now name the instrument, and the measured gain came from the display that shows scope, not from the framing words |
| 10 | make the IR-specific cross-label failure explicit | **ACCEPT, cheap** | the body has the ingredients (cross-label comparability, ties that no per-label map can order, MAP@K as the utility) but never says in one sentence that the failure is specifically a cross-label ranking failure that binary classification cannot exhibit |

## 4. What was built and measured against this review

All from released result files; no training, no metric on any draw of the frozen replication.

| candidate | what it adds | page cost | paired result under the calibrated form |
|---|---|---|---|
| the configuration map | every released configuration by the share of the promised shift it realized against its step budget, both starts | +28 lines | round 1: 3 of 3 prefer it, significance 3 of 3, the form's item 3.0 to 4.0, overall -0.67 to +0.33. round 2 after fixes: 3 of 3 prefer it, clarity 2.67 to 3.67, significance 1 of 3, overall unchanged |
| the protocol table | five readings of the released pairs; calibrating only the weighted arm reverses which arm leads on one column | +19 lines | 6 of 6 prefer it, significance 6 of 6, clarity 3 of 3; overall unchanged |
| the three-tier table | what the audit detects before training, after one fit, after a twin, with the value each returns | +22 lines | 2 of 3 prefer it, significance 2 of 3; overall unchanged |
| map and tier table together | both | +41 lines | 2 of 3 prefer it over the map alone |

Every addition is preferred. None of them moves the overall recommendation reliably, and all of them cost more page
than the paper has. That is the honest summary, and it matches the pattern of the whole rehearsal: paired preference
detects presentation gains; the recommendation moves only with evidence.

## 5. Scores, this build, calibrated form

Averaged over the readers of the last three rounds who scored the current build: originality 3.7, research quality
3.3, significance and contribution 3.0, clarity 2.8, interest 3.0, overall -0.7, acceptance probability about 0.25.
The external review's estimate (originality 4.1, quality 4.0 by design but 3.2 as presented, significance 3.4,
clarity 2.9) is close on every axis, and its ranking of the weaknesses is the same as the internal one.

## 6. Comparison with the three ECIR 2025 papers

All three were obtained and read in full (two from open-access PDFs, one from arXiv).

**Otero et al., reliable testing for multiple comparisons.** Stronger than the manuscript: a thin abstract that
names one answer, a small fixed vocabulary reused as headings, three figures on one shared axis grammar. Weaker: no
pre-registration, no confirmatory/exploratory distinction, no Limitations section. Borrow: one axis grammar across
the figures, and a named vocabulary block. Do not borrow: dropping Limitations.

**Fröbe et al., corpus subsampling.** Stronger: a recommendation table on page 2, inside the Introduction, before
any related work; one repeated table shape used four times. Weaker: one pass per cell, no plan, no Limitations.
Borrow: the page-2 recommendation table, and repeating one display shape. Do not borrow: calling a simulation a
theoretical validation.

**Liu et al., repeat-bias-aware optimization.** Stronger: a settings table, a notation block, a self-contained
protocol block. Weaker: descriptive figure captions rather than claim-carrying ones, no uncertainty anywhere in the
results. Borrow: the settings table and the notation block. Do not borrow: the 250-number table and the descriptive
captions.

The common borrowable principle is **one page-2 display that states the recommendation before the machinery**, and
**one repeated display shape**. The manuscript's own scope strip already does the first job for external validity;
the configuration map would do it for the regime.

## 7. What I recommend, in order

1. Two body sentences that close the only real supplement gaps: the five registered categories and what the rule
   returned, and the tail-utility test's definition and result. Both are registered material the body already
   alludes to; both are one sentence.
2. One sentence naming the cross-label ranking failure as the IR-specific one.
3. On the analysis day, split Section 6 into the registered decision and the diagnostics, and move the mechanism
   figure next to Theorem 1. Both are reorderings and cost no page.
4. The configuration map, if a float can be paid for. It is the only display that has moved the form's significance
   item, and it subsumes the mechanism figure.
5. Leave Figure 1 as it is. Two separate tests this week showed that replacing or splitting it loses readers.

# W3-20 Meta-review (area chair): META.md

Agent W3-20 "Meta-reviewer", Stage 1, Wave 3. Written 2026-09-26.
**Not blind.** I used the blind key only to merge the blind and unblinded reports (mapping below).
**Header: no sealed content was exposed while this report was prepared. No incident file was written.**

Candidate map (from `packs/w3_blind/KEY_PRIVATE.txt`; not reproduced further):

| Blind label | Candidate | Outline |
|---|---|---|
| P1 | Phenomenon-first (**PHEN**) | `agents/w2_13_phenomenon/P.md` |
| P2 | Diagnostic-method-first (**DIAG**) | `agents/w2_14_diagnostic/P.md` |
| P3 | Mechanism-first (**MECH**) | `agents/w2_15_mechanism/P.md` |
| P4 | Draft 13 (**D13**) | `packs/P_draft13.md` |

Conventions:
- Paths are relative to `C:/dev/capsel_run_2026-09-24/fable_stage1/` unless absolute.
- Reviewer codes:
  - **A** = blind W3-16A (opus), `agents/w3_16A_reviewer/REVIEW_A.md`, `review_A.json`;
  - **B** = blind W3-16B (sonnet), `agents/w3_16B_reviewer/REVIEW_B.md`, `review_B.json`;
  - **CMP** = comparator W3-17, `agents/w3_17_comparator/COMPARISON.md`;
  - **ADV** = adversarial W3-18, `agents/w3_18_adversarial/ADVERSARIAL.md`;
  - **REG** = regression guard W3-19, `agents/w3_19_regression/REGRESSION.md`, `regression.json`.
- Outline citations use each outline's own file line: `PHEN:15` = `agents/w2_13_phenomenon/P.md:15`; likewise `DIAG:n`, `MECH:n`.
- Scenarios S-A to S-E are as in `packs/EVIDENCE_PACK.md:32-38`. Nothing below states or predicts a sealed result.

---

## 0. Decision on one screen

1. **Recommendation: H′.** This is the comparator's hybrid H (COMPARISON.md:315-333) with ten amendments (section 4.1). H takes:
   - the Phenomenon spine;
   - Mechanism's claim discipline and registration hygiene;
   - three Diagnostic parts.

   The two amendments that matter most:
   - Drop H's import "each remediation candidate is audited as one more configuration". It is false (REGRESSION.md:312-315; ADVERSARIAL.md:111).
   - Attach Mechanism's guaranteed/BUILT-IN labels to the first mention of every result, not only to the §4 list.
2. **Two fatal reasons were raised by all four reviewers, and no architecture removes them** (section 1):
   - **U1:** the protagonist is measured only at tier T3, while the only T1 evidence answers a different question.
   - **U2:** start and weight move together on 6 of 7 settings. The only same-start comparison is one Instacart cell, and on Instacart every model trails a repeat-purchase baseline.

   Only filing C55 (6) before the first sealed file is opened reduces U1 (FATAL to MAJOR for the phenomenon spine; ADVERSARIAL.md:274). Only wording at every print site limits U2.
3. **The two rankings can be reconciled.** Blind: Mechanism first. Unblinded: Phenomenon first.
   - The blind +1 for Mechanism is real, but it rewards claim discipline, and claim discipline transplants. Neither blind reviewer credited the mechanism *lead*: A names it Mechanism's top weakness (REVIEW_A.md:96), and B did not read P3 as mechanism-first at all ("Hybrid, most self-corrected", REVIEW_B.md:94).
   - The unblinded preference rewards outcome robustness. The blind reviewers' own conditional scores support it: Phenomenon stays at -1 under every outcome, and Mechanism falls to -1 when the twin leads everywhere (section 2.2).
4. **The kickoff hypothesis (Phenomenon-first) is modified, not confirmed.** The only policy-blind test refutes it in its pure form. It survives as a spine only with Mechanism's discipline and with its tier printed.
5. **H′ and Mechanism-with-fixes are close.** Flip to Mechanism-with-fixes in either case:
   - C55 (6) is not filed **and** Fig. 1 design C loses its reader test;
   - H′'s measured worst-case layout does not close after its cut-first lines.

   The architecture is fixed before opening. No sealed outcome changes it afterwards (section 4.4).
6. **P4's -2 is about one point of form artefact.**
   - The outline is 4.8 times shorter than the others.
   - Its self-critique is written in an auditor's voice.
   - It contains two transcription errors that a reviewer counted as inconsistencies.

   Its last place is robust (section 2.4).
7. **Must-fix before Stage 2 writes a line:** the eleven named items plus fourteen more, each checked against its source (section 5).
8. **Findings track:** both blind reviewers would support Findings for all three redesigns, so the architecture choice does not decide it. Checkable errors, anonymity and page length do (section 6).

---

## 1. Unresolved fatal reasons raised independently by at least two reviewers

**Independence caveat.**
- A, B, CMP and ADV did not read one another; each report's "Sources NOT read" section says so.
- All four did read outlines whose own §11 states these reasons, and B says so explicitly (REVIEW_B.md:190).
- Convergence therefore shows that no reviewer found a way around these reasons. It does not show four separate discoveries.

### U1. The protagonist is T3, and the registered evidence answers another question

| Reviewer | Words | Where |
|---|---|---|
| A | "class-weight slippage and its step-budget bound, rests on dated single-seed full-data runs on two datasets plus an elementary clipping inequality. The only registered primary evidence answers a narrower, different question: keep or drop against an unweighted twin." | REVIEW_A.md:157 |
| B | "the paper's most citable finding is the one least protected by its own pre-registration" | REVIEW_B.md:190 |
| ADV | "Score-level slippage is measured in single runs; your registered experiment never measures it." (C-2). For PHEN: "FATAL without C55 (6); MAJOR with it" (H-1). | ADVERSARIAL.md:152, :75 |
| CMP | "a tier inversion as the first impression: the protagonist is T3"; "The evidence-level reasons do not move the overall unless the protagonist's tier moves" | COMPARISON.md:82, :162 |

U1 has two parts.
- **(a) Tier.** Every score-level slippage value comes from a dated single full-data run, on two datasets with one weight. The factorial computes no slippage, realized share or saturation (EVIDENCE_PACK.md:123).
- **(b) Decoupling.** The registered audit returns keep/drop verdicts. The bound does not predict them (MECH:82, N2 and N3). Per-label calibration of both arms removes any part of slippage that keeps each label's row order (ADVERSARIAL.md:79, H-5).
  - A calls the PHEN outline "two papers joined together" (REVIEW_A.md:38).
  - Under S-B or S-D, A says, MECH becomes "a mechanism paper with an unconnected audit attached" (REVIEW_A.md:97).

**Does any architecture remove it?** No. Exposure differs by architecture (ADVERSARIAL.md:207-212):
- highest where slippage leads (PHEN: FATAL without C55 (6));
- MAJOR where slippage is an instrument (MECH, DIAG);
- minor to major in D13.

**Only C55 (6) moves part (a).** C55 (6) is a registered descriptive diagnostic:
- realized share and share of scores at 1.0;
- per arm and per draw, at B60 and B*;
- against the same-configuration twin.

Its code and synthetic tests must exist before the first sealed file is opened (COMPARISON.md:305). Even then it stays descriptive, it is censored at the 600-tree budgets, and it does not validate the audit.

**Only wording narrows part (b):** MECH's N3 plus a calibration bridge sentence (defence sentence 3 in section 4.2).

**The honest sentence the paper must contain** (in the Limitations, and in short form in the Fig. 1 and Table 1 captions):
> "Score-level slippage is measured in dated single full-data runs on two datasets with one weight[, and descriptively in every arm of the registered factorial (Supp. Table S-F)]; the registered audit returns a keep-or-drop verdict per configuration, does not measure slippage, and is not predicted by the bound."

The bracketed clause prints only if C55 (6) is filed before opening.

### U2. Start and weight move together; one Instacart cell; a repeat-purchase baseline beats every model

| Reviewer | Words | Where |
|---|---|---|
| A | "with the start confounded with the weight on six of seven settings, and on the one large-label dataset every model trails a repeat-purchase heuristic" | REVIEW_A.md:157 |
| B | "confounds the booster's start with the class weight itself in six of seven factorial settings — only one Instacart cell isolates them, and even there the same-start twin carries its own residual start handicap" | REVIEW_B.md:190 |
| ADV | "One reject reason is shared by all four and cannot be removed before the deadline" (summary 1; C-1, C-3). With w = n−/n+ the weighted prior is logit 0 for every label, so a W0 lead can be read as the zero start's lead. | ADVERSARIAL.md:15, :151, :153 |
| CMP | "No architecture removes the two evidence-level reject reasons" | COMPARISON.md:15 |

**Does any architecture remove it?** No.
- E3 (N0 on other settings) is cancelled.
- Santander N0 exists, but it is DO-NOT-SCORE unless registered first. Even then it is a single run that flips with the protocol (EVIDENCE_PACK.md:28; ADVERSARIAL.md:151).

Architecture changes only how early and how often the scope is stated:
- D13 prints the registered start sentence three times before the caveat (ADV D-1, FATAL).
- MECH states the confound in the abstract, in P1.3 and in design paragraph P5.3, all before any result (MECH:51, :65, :106).
- PHEN states it in the abstract and in P1.5 (PHEN:56-62, :77).
- DIAG does not state it in the abstract (ADV G-10).

**The honest sentences the paper must contain.**
- Where: a short free clause before every copy of the registered start sentence, abstract included; the full form in §6's design paragraph and in the Limitations, beside L-01 and the K7 accompaniment.
- Text:
  > "In the registered audit, start and weight move together on six of the seven settings, so a verdict there belongs to a configuration, a weight with its start. Only on one Instacart cell, uncapped at 60 trees and registered after its full-data result was known, does a twin also start at the weighted prior; that twin starts ln w_j away from the best constant of its own loss, and on Instacart every model, weighted or not, trails a repeat-purchase baseline (Table 1)."

### Fatal reasons specific to one architecture (at least two reviewers each), removed by the choice of architecture

| Candidate | Fatal reason | Raised by | Removed in H′ by |
|---|---|---|---|
| DIAG | An elementary method whose diagnostic steps are never validated; the factorial runs only its last step. | A: "The contribution is a method that is never validated" (REVIEW_A.md:66). B: "elementary and not itself validated", which "is a blunt admission the procedure's *usefulness* ... is under-evidenced" (REVIEW_B.md:77). ADV G-1 (FATAL). CMP: "elementary and unvalidated method" (COMPARISON.md:109). | Not leading with the method; the steps survive only as the Recipe. |
| MECH | The spine is a telescoping bound plus a documented API default, and it is silent on the uncapped collapse and on the verdict. | A: "a bound that reviewers will call a one-line consequence of leaf clipping" (REVIEW_A.md:96). ADV M-1: FATAL-leaning, "cannot be removed" (ADVERSARIAL.md:131). CMP: RR9 amplified (COMPARISON.md:135). | Theorem 1 placed in §4 (pp. 5-6), never the headline. |
| D13 | The start as headline, printed three times before the caveat, against its own controls. | A (REVIEW_A.md:134). B (REVIEW_B.md:164). ADV D-1 (FATAL). CMP (COMPARISON.md:41). | Any redesign. |
| D13 | A page spill under the longest registered text, which is a desk reject. | A (REVIEW_A.md:137). ADV D-21 ("FATAL if it spills"). | Four floats; still to be measured (section 5, item 24). |

### Convergent major reasons that are not fatal alone and remain

| Reason | Raised by | What the paper can do |
|---|---|---|
| Relabeling: slippage is the residual of prior correction or logit adjustment, and Caplin et al. already test realization (their network passes). | ADV H-3 and 3.1, highest for PHEN (ADVERSARIAL.md:77, :166-177). A: "Every ingredient is known" (REVIEW_A.md:22). B: "incremental" (REVIEW_B.md:9). | Claim "we name and operationalize"; defence sentence (1) in section 4.2. |
| Scale: single seeds, no competing imbalance method, benchmarks that are not IR data. | A and B, in their top-quartile gaps (REVIEW_A.md:46; REVIEW_B.md:47). ADV C-9. CMP keeps RR5 and RR10. | One out-of-scope sentence after the Contributions (MECH P1.4). |
| The registration apparatus reads as unfamiliar overhead, and parts of it can be checked and falsified. | ADV C-6. A: registered readings sit only in S8 (REVIEW_A.md:161). B: "apparatus-heavy" (REVIEW_B.md:119). | One teaching sentence, the ledger in S-P, every exception listed (section 5, items 11-12). |

---

## 2. Score table

### 2.1 Blind reviewers, merged by candidate name (cells are A / B)

| Candidate | Orig | Quality | Signif | Relev | Clarity | Repro | Claim–evid | 7-axis mean | Overall (mixed) | Findings | Placement |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PHEN (P1) | 3 / 3 | 3 / 3 | 3 / 3 | 3 / 4 | 3 / 3 | 4 / 5 | 4 / 3 | 3.29 / 3.43 | **-1 / -1** | yes / yes | below the bar, close to bottom quartile / below median |
| DIAG (P2) | 2 / 3 | 2 / 4 | 3 / 3 | 3 / 4 | 4 / 4 | 4 / 5 | 3 / 4 | 3.00 / 3.86 | **-1 / -1** | yes / yes | below the bar / below median |
| MECH (P3) | 3 / 3 | 3 / 4 | 3 / 4 | 3 / 4 | 4 / 4 | 4 / 5 | 4 / 4 | 3.43 / 4.00 | **0 / 0** | yes / yes | bottom quartile / below median |
| D13 (P4) | 2 / 2 | 2 / 2 | 2 / 2 | 3 / 3 | 2 / 2 | 3 / 3 | 2 / 2 | 2.29 / 2.29 | **-2 / -2** | no / n.a. | below the bar / below the bar (as outlined) |

- Both reviewers gave confidence 3 to every candidate.
- Rankings: A has MECH > PHEN > DIAG > D13 (REVIEW_A.md:148-153); B has MECH > DIAG > PHEN > D13 (REVIEW_B.md:181-187).
- **B's placement column is not usable.** B places PHEN and DIAG "below median" of *accepted* papers while scoring them -1 (weak reject). A's placements agree with its overalls.
- B scores about half a point higher than A on every axis. The only pair split beyond one point is DIAG quality (A 2, B 4), where the reasons diverge: A reads the method as unvalidated (REVIEW_A.md:53), B reads it as the claim best matched to its evidence (REVIEW_B.md:55). That split is a genuine difference of opinion.

### 2.2 The blind reviewers' own conditional overalls

Each cell gives three scores: the mixed outcome / twin leads everywhere / weighted arm leads everywhere.

| Candidate | A | B |
|---|---|---|
| PHEN | -1 / -1 / -1 (REVIEW_A.md:41) | -1 / about -1 ("largely unchanged") / about -1 ("does not rise much") (REVIEW_B.md:37) |
| DIAG | -1 / -2 / -1 (REVIEW_A.md:71) | -1 / about -1 / -1 to 0 ("may rise marginally") (REVIEW_B.md:80) |
| MECH | 0 / -1 / 0 (REVIEW_A.md:101) | 0 / -1 ("likely drops") / 0 or higher (REVIEW_B.md:123) |
| D13 | -2 / -1 / -2 (REVIEW_A.md:139) | -2 / about -1 / -2 or lower (REVIEW_B.md:167) |

In both blind reviews, MECH scores at least as high as PHEN in every scenario. They tie when the twin leads everywhere, because "the mechanism and the verdict come apart" (REVIEW_A.md:101).

### 2.3 The other lines of evidence

| Candidate | CMP rank | ADV vulnerability (1 = least) | REG verdict | REG anchors OK / MOVED / REWORDED / MISSING | REG numbers verified / wrong / unverified | REG scope / terminology violations |
|---|---|---|---|---|---|---|
| PHEN | 1 | 1 (ties with DIAG if C55 (6) is not filed) | PASS WITH FIXES | 56 / 15 / 2 / 0 (+ T-06 partial) | 43 / 2 / 2 | 5 / 2 |
| DIAG | 3 | 2 | PASS WITH FIXES | 58 / 14 / 1 / 0 | 33 / 0 / 1 | 7 / 4 |
| MECH | 2 | 3 | PASS WITH FIXES | 61 / 12 / 0 / 0 | 29 / 1 / 1 | 4 / 5 |
| D13 | 4 | 4 | not assessed by REG | ANCHORS: V2-02 and V2-03 paraphrased, Recipe step 2 verdict deleted (EVIDENCE_PACK.md:57) | — | — |

Sources: COMPARISON.md:309-313; ADVERSARIAL.md:24, :263-268; regression.json.

Rank-sum across the four reviewers (4 points for first place, 1 for last):

| Candidate | A | B | CMP | ADV | Sum |
|---|---|---|---|---|---|
| PHEN | 3 | 2 | 4 | 4 | 13 |
| MECH | 4 | 4 | 3 | 2 | 13 |
| DIAG | 2 | 3 | 2 | 3 | 10 |
| D13 | 1 | 1 | 1 | 1 | 4 |

The average does not decide between PHEN and MECH. The decision rests on whose reasons transplant (section 3) and on which lead can be defended in the paper (section 4.2).

### 2.4 Noise caveat, and whether P4's length affected its scores

**Noise.**
- One round of the blind panel has a test-retest sd of about 0.10 overall and about 0.27 on clarity (0-10 legacy scale).
- A single reviewer's integer on the -3..+3 scale moves by one point easily. So the MECH 0 versus PHEN -1 gap counts as within noise for each reviewer taken alone.
- It counts as signal here only because both reviewers moved in the same direction for converging reasons (section 3.2).
- The absolute levels (0, -1, -2) are outline scores. They are a different instrument from the nine full-PDF reviews of drafts 11-13, which scored -1 (EVIDENCE_PACK.md:65).

**P4's length.** P4 is 127 lines and 2,498 words; the other outlines are 275-310 lines and 11,708-12,072 words, so P4 is about 4.8 times shorter. The reviewers were told that length is not a signal, and A says it did not score length (REVIEW_A.md:3). Four facts show the form still cost P4 about one point:
1. **P4 scored -2, while the full draft-13 PDF scored -1** in all nine blind reviews on the calibrated form. Those nine reviewers would also all support Findings, against "no" (A) and "n.a." (B) here.
2. **Two of A's three "internal inconsistencies" in P4 are errors of the outline, not of draft 13.**
   - The outline says "per-label isotonic lifts W to 0.788 vs twin 0.808 uncapped" (`packs/P_draft13.md`, P5.2). Draft 13 compares W and the twin *both calibrated*: main.tex:195 prints `\nSplIsoPrior` against `\nNplIsoPrior` = 0.819 (`C:/dev/oss-d13/publications/shared/figures/numbers.tex:35`). The 0.788 is the seed-mean macro (numbers.tex:915), not the body value.
   - The outline says "all 11 runs"; the draft says 8 Santander runs (ADVERSARIAL.md:63, D-23).
   - A's third inconsistency, the paraphrased PREREG_v2 sentences, is a real draft-13 defect.
3. **P4's §11-12 self-critique uses the auditor's words**, for example "its own controls contradict it" and "53 codes". B used these as "self-admissions, not reviewer inference" (REVIEW_B.md:147). The redesigns' self-critiques were written by their own architects, together with mitigations.
4. **The redesigns had about five times the words to pre-empt objections**: drafted abstracts, scope sentences and outcome tables.

**Conclusion.** P4's last place is robust: CMP and ADV put D13 last on content, and the panel history names the same defects. Its -2 and its Findings "no" should not be read as the redesigns beating draft 13 by one or two points. The redesign's absolute gain over draft 13 is unmeasured.

---

## 3. Reconciling the blind ranking (Mechanism first) with the comparator and adversarial ranking (Phenomenon first)

### 3.1 What each group rewarded

**The blind reviewers** scored the mixed outcome, as the rubric instructs. They had neither the kickoff policy nor the panel history. They rewarded claim discipline:
- MECH's enumerated list of what the bound guarantees, what is BUILT-IN, what is observed and what it does not predict (MECH:76-82; REVIEW_A.md:90; REVIEW_B.md:111-115);
- the confound stated in the design section before any result (MECH:106);
- the PREREG_v2 sentences restored verbatim;
- the none-H template bug caught before opening (REVIEW_B.md:104);
- the page plan with a cut order (REVIEW_A.md:93).

They penalized PHEN for:
- leading with T3 evidence before any T1 evidence appears (REVIEW_B.md:185; claim–evidence 3);
- presenting built-in results as findings (REVIEW_A.md:37);
- "realized most of it" from the weighted prior (REVIEW_A.md:28);
- having no bridge from §§3-5 to §6, "two papers" (REVIEW_A.md:26, :38; REVIEW_B.md:17);
- number density in P5.4-P5.5 (REVIEW_A.md:26);
- its bracket apparatus (REVIEW_B.md:17).

**The comparator** rewarded four things:
- outcome robustness: PHEN's central value is opened and does not depend on the verdict;
- fit with the twin-default rule, since R3 is rarely reachable (COMPARISON.md:17);
- alignment with the policy's protagonist (COMPARISON.md:204);
- avoiding the two deflators that nine earlier reviews applied, "elementary bound" and "API note".

**The adversarial reviewer** rewarded two things:
- which fatal reason can be removed before the deadline: PHEN's can, by C55 (6); MECH's and DIAG's cannot (ADVERSARIAL.md:265-267);
- survival across the scenarios: PHEN is best under S-D, second under S-E, third under S-A (ADVERSARIAL.md:255-259).

### 3.2 Noise or substance

- **The overall gap (MECH 0, PHEN -1 in both blind reviews) is substance about claim discipline, not about the spine.**
  - Both reviewers cite the same MECH features: the guaranteed/BUILT-IN/not-predicted bookkeeping and the early confound. So the one-point gap is signal, not noise (section 2.4).
  - Neither reviewer credits leading with the bound. A lists MECH's spine as its first weakness ("a bound that reviewers will call a one-line consequence of leaf clipping ... before any IR-visible result", REVIEW_A.md:96) and still ranks MECH first. A's MECH-over-PHEN difference sits in clarity (4 vs 3); on claim–evidence A scores them equal.
  - B does not perceive P3 as mechanism-first. It titles P3 "Hybrid, most self-corrected" (REVIEW_B.md:94), and all five of its P3 strengths are bookkeeping items (REVIEW_B.md:111-115).
- **Second place (PHEN or DIAG) is noise or a genuine split.** A puts PHEN second, B puts DIAG second, and on DIAG the two disagree by two points of quality for diverging reasons. This place does not bear on the spine choice. Both unblinded reviewers put DIAG behind PHEN.
- **The clarity gap (PHEN 3, others 4, in both reviews) is partly form and partly substance.**
  - Form: B's "bracket apparatus" complaint is an artefact of the outline; only one variant prints in the paper.
  - Substance: "no bridge" and "two papers" appear in both reviews, and ADV's H-5 and CMP (COMPARISON.md:83) repeat them. H′ must supply the bridge.
- **The unblinded robustness argument is substance, and the blind conditionals corroborate it.** PHEN stays at -1 under every outcome in both blind reviews, while MECH drops to -1 when the twin leads everywhere (section 2.2).
- **But part of the comparator's preference is circular.** Its first reason, "The policy makes slippage the protagonist" (COMPARISON.md:204), cannot count as evidence *for* the kickoff hypothesis. ADV's reasons (removability, scenario survival) do not depend on the policy.
- **The comparator's "reviewers already discount the bound" argument is weaker than stated.** Blind reviewer A priced that deflator in explicitly and still preferred MECH for its discipline.

### 3.3 What this implies for the hybrid

1. **Transplant the discipline where the blind reviewers read it**, not only in §4.
   - In CMP's H, MECH's prediction list replaces PHEN's P4.3-P4.4 on pp. 5-6, which is after §3 has already presented the existence results.
   - Unless the guaranteed and BUILT-IN labels also appear at the first mention in §3, in the central claim and in the abstract, H reintroduces A's weakness for P1 (REVIEW_A.md:37).
2. **Supply the bridge between phenomenon and decision** at the junction of §5 and §6: MECH's N3 plus the calibration sentence (defence sentence 3). This addresses the "two papers" reason shared by A, B, ADV and CMP.
3. **Put the confound paragraph in §6's design part, before any registered fill** (MECH P5.3), and state the tier in the abstract ("(single runs)"; PHEN's S opening already does).
4. **Do not import the spine elements the blind reviewers did not reward**: the bound on p. 3, and the LightGBM API detail in the abstract.
5. **Cut the numbers in PHEN §5 into Table 1** (A's density point).
6. **Expected effect: this is an inference, not tested.**
   - Under the mixed outcome, H′ should approach MECH's 0 if the discipline transfers.
   - When the twin leads everywhere, H′ keeps PHEN's "phenomenon stands and the negative verdict is clean" (REVIEW_A.md:41), where MECH loses its point.
   - So H′'s expected margin over MECH is at most one point, and only under S-D-like outcomes. The rest of the case for H′ is ADV's removability argument, the policy, the IR relevance A finds weaker in MECH (REVIEW_A.md:85, :100), and MECH's exposure to a causal reading under S-A and S-C (COMPARISON.md:145).

---

## 4. Recommendation: H′

### 4.1 Exact composition

H′ is the comparator's H (COMPARISON.md:315-333). Rows marked **[amended]** or **[new]** are mine.

| Part | Source | Where in H′ |
|---|---|---|
| Section order and headings (1 Intro with Fig. 1; 2 Slippage and its measurement; 3 RQ1 existence; 4 RQ2 what bounds it; 5 RQ3 ranking consequences and the calibration check; 6 the registered audit; 7 Discussion with the Recipe; 8 Related Work; 9 Limitations; 10 Conclusion) | PHEN:32-44 | spine |
| P1.1-P1.6 with the worked label (the rarest Santander label: ln w_j = 15.9 nat against a reach of 2Tηc = 12 at c = 2) **[amended: also annotate one label inside the feasible region (ADV H-6); say "before any weighted training, from the label counts", not "before any data are seen" (REGRESSION.md:254)]** | PHEN:65-80 | §1 |
| Score-level Definition 1, the three named twins, the identities, the protocol and the data | common core (COMPARISON.md:181-182); PHEN §2 | §2 |
| Fig. 1 design C, adopted only if it wins the pre-specified blind paired test. Fallback: design D (FIGURES' recommended fallback) with its "ranking consequence" label. | PHEN:192; FIGURES via EVIDENCE_PACK.md:118 | top of p. 2 |
| Abstract: PHEN opening S (105 words) by default, M as the fallback, L dropped. **[amended: "started at the weighted prior they realized most of it" becomes "started at the weighted prior they began on it and stayed close" (ADV H-8; REVIEW_A.md:28)]** | PHEN:57-58 | abstract |
| **Theorem 1 keeps its name [amended]**, titled "step-budget feasibility bound", with part (a) labelled a lemma-level identity and part (c) a corollary; three-line proof sketch of (b) in the body. Keeping the name avoids a C59 naming map, since PREREG_v3's addendum names "Theorem 1(c)" wherever an Instacart number appears (REGRESSION.md:38, :351-355). It also avoids moving "Proposition 2" to a new referent. Author decision; rename only with a C59 map plus a reader-visible Supp. map. | PHEN:105, :306 | §4 |
| MECH's list of predictions and non-predictions (guaranteed / BUILT-IN / heuristic; not predicted: size inside the feasible region, the own-tuned twin, the calibrated verdict). **[amended: relabel them, e.g. B1-B5 and X1-X3, because "P1-P5" and "N1-N3" collide with PREREG_v1's P4, PREREG_v3's P1-P3 and the arm names N/N0 (REGRESSION.md:360-362); label the y ≤ 2x frontier markers BUILT-IN (ADV H-7, M-2)]** | MECH:76-82 | §4, replacing PHEN P4.3-P4.4 |
| **[new] The same guaranteed/BUILT-IN labels at the first mention in §3, in the central claim and in P1.2** | MECH convention (MECH:5) | §1, §3 |
| N3 ("in the population both arms calibrate to the same probability, so any keep verdict is empirical") | MECH:82, :104 | opening of §6 |
| **[new] The bridge sentence**: per-label calibration of both arms removes any part of slippage that keeps each label's row order, and what can still separate the arms is within-label order and ties | ADVERSARIAL.md:79 (H-5) | end of §5 |
| The confound paragraph, before any registered result; PHEN's P6.5 scope sentence becomes a back-reference | MECH:106 | §6 design |
| PREREG_v2: V2-02 and V2-03 restored verbatim in the body, V2-04 and V2-05 in the printed E27:229 form, V2-06 in the Conclusion; C59 as restoration plus a record of the earlier paraphrase. **[amended: a gloss beside the registered word "replication": "five 90% subsamples of one training set" (ADV G-9, M-7), plus MECH's S8 note]** | MECH:89, :113, :126, :140, :291, :306 | §3, §6, §7, §10 |
| The rare-label co-primary disclosure, also in V1-01's exception list | MECH:115, :136 | §6, §9 |
| The decision on the none-H form fix; the C55 structure clause; the optional-fill cut order | MECH:236, :290, :200 | pre-opening records |
| The Intro's out-of-scope sentence naming Table 1's repeat-purchase row, so the baseline appears on p. 2 | DIAG:57 | P1.6 |
| **[amended]** Recipe step (3) gains DIAG's "name the start; use a same-start twin where one exists", for S-E | DIAG P7.3(3) (REVIEW_A.md:63) | §7 |
| **[amended: DROP]** CMP's import "Each remediation candidate is audited as one more configuration" (DIAG:64). It is false: only the start, the budget and the milder weight are factorial configurations. It is replaced by "The start, the step budget and the milder weight are audited as configurations; the inverse and calibration were checked in single released runs." | REGRESSION.md:312-315; ADVERSARIAL.md:111 | §7 P7.2 |
| Page budgeting with the measured overhead of draft 13 (about 60-74 lines), not 38 | DIAG:156 | budget rule |
| Conclusion: CO-02 dropped under the C55 policy the author already decided. DIAG's option of keeping it is an author choice. | PHEN, MECH (EVIDENCE_PACK.md:24) | §10 |
| Title T2 unchanged; the cost is that the bidding title still names "Start Rule" | DIAG, MECH (COMPARISON.md:208) | title |
| Discussion variants V-A to V-E, fixed in a dated note before opening and selected by a written mapping applied by hand (no selector code). **[amended: repaired first, see section 5 items 2 and 7]** | PHEN:228-238 | §7 |
| **[amended]** Numbers in PHEN P5.4-P5.5 moved into Table 1 (A's density point) | REVIEW_A.md:26 | §5 |
| Calibration interaction printed as a direction only until the bound is reconciled | MECH:98 | §5, §6 |
| C55 (6), filed only if its code and synthetic tests exist before the first sealed file is opened | all three | pre-opening |

**Page estimate** (arithmetic, not a build):
- CMP normalizes PHEN to 457 content lines: about 33 free lines in the typical case and about 13 in the worst (COMPARISON.md:46).
- CMP's H adds about 8-11 lines, and my amendments add about 3 more. That leaves about 19-22 free lines typically and about 0-2 in the worst case.
- About 15 lines must be tagged cut-first, and the layout must be measured on the full-layout mocks (section 5, item 24).

### 4.2 (a) Defence against the strongest dissenting reviewer, as the paper would write it

**Who dissents.** Against H′ the dissent is the blind panel, which put MECH first and PHEN second (A) or third (B).
- B is the stronger of the two. It ranks PHEN third with claim–evidence 3, because it "leads with T3-tier evidence before any T1 evidence appears" (REVIEW_B.md:185) and repeats the outline's own worry that a skimming reviewer will see "two papers stapled together" (REVIEW_B.md:17).
- The strongest written attack on the spine itself is ADV's reject review of PHEN (ADVERSARIAL.md:69): "a known residual under a new name"; "the registered experiment never measures it"; "the sign does not track harm"; "calibration removes the per-label part"; "the worked example is the arithmetic case".

**The defence**, in five sentences the paper can contain. They cost about 3 net lines, because sentences (1), (2) and (4) replace sentences H′ already has in P1.3, P9.2 and §6.

1. *(Intro P1.3; answers relabeling, ADV H-3.)*
   > "Class-weight slippage is not a new effect but a measurement of an old one: it is what remains of the textbook prior correction when a weighted ranker is read against a matched twin of the same configuration rather than against the unknown population, so it needs no labels and can be read label by label in a merged top-K list; unlike the class-weighted network of Caplin et al., which passed their loss-calibration test, a booster started at the training prevalence can miss the promised shift in either direction."
2. *(Intro P1.2 or §4; answers T3-first, B, and built-in presented as findings, A and ADV H-7.)*
   > "Part of that miss is arithmetic rather than observation: from that start, a label whose promised shift ln w_j exceeds 2Tηc must fall short (Theorem 1(b)), and we mark every consequence of this kind as guaranteed; the size of slippage inside the feasible region, and the saturation without a cap, we measured in dated single full-data runs on two datasets with one weight[, and descriptively in every arm of the registered factorial (Supp. Table S-F)]."
3. *(End of §5; answers "sign does not track harm", ADV H-4, and decoupling, A, B, ADV H-5.)*
   > "A shortfall is not by itself a loss: under every cap on Santander LightGBM the weighted arm scored above its shifted twin on MAP@7 in each of the 25 draw-by-cap cells (on Instacart at c = 5 the draws and the full-data run disagree in sign), and calibrating both arms per label, as the keep decision requires, removes any part of slippage that keeps each label's row order, so whether a weighted configuration pays is an empirical question that the bound does not settle."
4. *(§6 design, before any registered fill; answers "the registered experiment answers another question", A and B.)*
   > "The registered audit answers that question and no other: it returns a keep-or-drop verdict per configuration and does not measure slippage."
5. *(§6 design, and in short form before every copy of the registered start sentence; answers U2.)*
   > "In it, start and weight move together on six of the seven settings, so a verdict there belongs to a configuration, a weight with its start; only on one Instacart cell, uncapped at 60 trees and registered after its full-data result was known, does a twin also start at the weighted prior, and on Instacart every model, weighted or not, trails a repeat-purchase baseline (Table 1)."

Fact checks on these sentences:
- The 25-of-25 cells are REG's re-read of the opened per-draw files (REGRESSION.md:232). In draft 13's metric sign, "negative" means the weighted arm's MAP@7 exceeds the shifted twin's.
- The Instacart c = 5 disagreement is STATS via EVIDENCE_PACK.md:90.
- "Registered after its full-data result was known" is from EVIDENCE_PACK.md:66.
- The Caplin description is from EVIDENCE_PACK.md:80.

**What the defence cannot answer**:
- Without C55 (6), "the registered experiment never tests your protagonist" stands; the paper can only admit it (sentences 2 and 4).
- Scale and the absence of a competing method stand (section 1).
- The defence moves the charge from "overclaim" to "honest but modest". That is what a Findings invitation rewards, and on its own it is not enough for full acceptance (section 7).

### 4.3 (b) What is lost

**From MECH:**
- the bound on p. 3, which weakens the mechanism reading for readers who stop early;
- MECH's page reserve: without its optional fills it has about 25 fewer content lines than H′;
- MECH's lower new-code load (H′ adds the variant note and the relabelled list, but drops the selector code);
- the blind panel's endorsement itself, because H′ was never reviewed blind.

**From DIAG:**
- the audit as protagonist, which is the best reading under S-A, S-C and S-E (ADVERSARIAL.md:257-259);
- the numbered five-step block practitioners could lift (the three-step Recipe carries the procedure instead);
- the normalization result in the body (it moves to the supplement).

**From D13:**
- the tested and praised decomposition figure, unless design C wins;
- the in-body ledger and per-draw forest, which A credits as low supplement dependence (REVIEW_A.md:128);
- continuity of the metric-level word "slippage" with the public preprint and the earlier registered texts (a C58 K25 terminology note is needed);
- one heading line (ten sections against nine).

**From the policy:**
- a single story. H′ openly states two questions (the slippage, and whether to keep) and bridges them, instead of pretending they are one.

### 4.4 (c) When the recommendation flips

1. **C55 (6) is not filed before opening. No flip, but H′ changes.**
   - The bracketed clauses drop.
   - The Fig. 1 and Table 1 captions carry the tier ("single full-data runs").
   - P9.2 states the gap.

   ADV's ranking then ties PHEN with DIAG, and both stay ahead of MECH (ADVERSARIAL.md:24). CMP's ranking is unchanged. The blind reviewers effectively scored this condition already, since they treated C55 (6) as optional and named it as the one change. The case for H′ over MECH then rests on outcome robustness, removability and the policy.
2. **C55 (6) is not filed AND Fig. 1 design C loses its pre-specified blind reader test. Flip to MECH-with-fixes**, meaning REG's MC list (REGRESSION.md:436-441) plus PHEN's S-D reading and the worked label as P1.2's example.
   - Why: the phenomenon spine would then have neither registered support at scale nor a validated page-2 display.
   - MECH's lead (proved bound plus guaranteed consequences) leans less on a T3 figure, and it is the blind panel's winner.
3. **Page: H′'s worst case, measured on w0_leads_full and incomplete_full, does not close after its cut-first lines. Flip to MECH without its optional fills.**
   - Over-length is a desk reject in both tracks (ECIR_CORPUS.md:11). No architecture preference is worth that risk.
4. **The author reverses the kickoff policy** (slippage as protagonist; Theorem 1 "not a headline theorem", EVIDENCE_PACK.md:13). **MECH-with-fixes then becomes the first choice** on the blind evidence.
5. **An optional independent blind check.** This applies only if Stage 2 writes H′ as an outline anyway, and it must not delay any pre-opening record.
   - Method: two new reviewers score H′ and the fixed MECH outline independently, not paired, on RUBRIC_OUTLINE.
   - Decision rule: if both put MECH above H′ for converging reasons *about the spine*, flip.
   - Paired comparisons are not used for this decision. The project's history shows they move clarity preferences without moving absolute scores.
6. **Outcomes S-A to S-E: no flip after opening.**
   - Choosing the architecture after seeing the results would be the outcome-dependent framing that the registrations exist to prevent.
   - H′ is chosen before opening to limit the worst case, and each outcome prints its pre-written reading:
     - **S-D** (ranked best by ADV, CMP and both blind conditionals): the clean negative, "even with the promise at the start, the weight did not lead its twin" (repaired wording, section 5 item 2).
     - **S-E**: V-E plus DIAG's Recipe step "name the start; use a same-start twin where one exists". Do not over-read it either: N0 starts ln w_j away from its own best constant (K7).
     - **S-A** (H′ ranks about third per ADV): the only protection is MECH's P5.3 confound paragraph before the fills and the accompaniment after the Conclusion copy, reworded as "the start is a boundary condition of the configuration, not a cause of the verdict" (REGRESSION.md:326).
     - **S-B and S-C**: PHEN's readings as repaired.
7. **Gate timing.** CMP's gate at the end of 09-28 rests on "results arriving 09-26 to 09-28" (`agents/w2_13_phenomenon/NOTES.md:50`). STATS.md:244 instead gives training cut-offs of 10-01 12:00 and 10-02 12:00 local time, with both machines busy until then. The pre-opening window ends when the author opens the first sealed file, not on either date. If it closes before C55 (6)'s code and synthetic tests exist, condition 1 applies.

### 4.5 (d) The kickoff hypothesis (Phenomenon-first): **modified**

- **Refuted in its pure form.** The only test that did not know the policy (A and B) ranked the Phenomenon outline second and third. Both scored it one point below Mechanism, for converging reasons:
  - T3-first ordering;
  - built-in results presented as findings;
  - "realized most of it";
  - no bridge to the decision.

  This is a falsification by the pre-agreed test, not noise, because the reasons converge.
- **Survives as a spine.**
  - Neither blind reviewer rewarded the alternative spine: A penalized MECH's bound-first lead, and B did not even read P3 as mechanism-first.
  - The blind conditional scores show the Phenomenon outline to be the one that does not lose under S-D.
  - ADV finds its fatal reason the only one removable before the deadline.
- **The comparator's support is partly circular.** It cites the policy. It cannot confirm the hypothesis on its own.
- **The hypothesis that survives is narrower:**
  > "A phenomenon spine that states its tier on first sight, labels its guaranteed consequences, bridges to the registered decision, and states the confound before any registered fill is at least as defensible as a mechanism spine and more robust to a twin-kept verdict."

  It stays untested until H′ is reviewed blind (section 4.4, item 5).

---

## 5. Must-fix list before Stage 2 writes a line

Column "When": **R** = a record that must be filed before the first sealed file is opened; **W** = wording in the outline and Stage 2 text; **E** = a read of an opened file, or an author approval; **P** = process.

### 5.1 The eleven items named in the task

| # | Item | Evidence | Affects | Fix | When |
|---|---|---|---|---|---|
| 1 | **Recipe verdict (V2-04 and V2-05) in a form that is not the printed one** | PHEN:137 paraphrases it, inserting "as the registered draws did" and turning ";" into ", while" (REGRESSION.md:160-163). DIAG:96 uses the CASE:55 table text "at both selected caps with a twin" (REGRESSION.md:179-182). The printed form is E27:229 / FCS:73: "In our replication the twin met that bar in every draw of every setting, so we would not keep the weight for this utility, for the weight as LightGBM applies it by default; started at its weighted prior the weight was not worse." MECH:126 has it verbatim. | PHEN, DIAG, H′ | Print the E27:229 sentence verbatim; put any scoping ("for MAP@7 at the validation-selected cap") in the free text around it. C59 must record that CASE:55 and FCS:73 disagree and which form is restored. Also make T-06's conditional explicit in Recipe (2) (REGRESSION.md:167). | R + W |
| 2 | **Banned outcome words and counterfactual start readings in the pre-written scenario readings** | PREREG_v4 section 6 bans "never", and "fails" without "from the default start", for any outcome (V4:96-97). Occurrences: PHEN:233 "never led", "harmless"; MECH:121 "never kept"; MECH:123 and :209 "fails to shift scores"; DIAG:187 "fails at scale, which confirms"; DIAG:94 "explains". Counterfactual readings: PHEN:233, :235, MECH:123, :209, "removing the start's part of slippage did not make the weight pay". MECH:142: "not a cause separated from the weight" (REGRESSION.md:35, :300-303, :325-326, :342, :358-359). | all; H′ variants V-A to V-E | Reword, e.g. "from the weighted prior, where slippage starts at zero, the weight still did not lead its twin"; "not a cause of the verdict". Run the banned-word gate over every variant before the dated note is filed. | R (variants note) + W |
| 3 | **C58 item K5 is false** | ANCHORS.md:316 (K5) says the MULAN XGBoost sqrt(r) cells started "at that weighted prior" under 3.2.0. THEORY F3 and FABLE_NOTES N-01: the 3.2.0 intercept equals the weighted prior only for w = n−/n+. So PREREG_v6:30-31 stays true (REGRESSION.md:36). MECH also mislabels the fix as "K11", which is a different item (REGRESSION.md:366). | all three | Drop K5; add PHEN's K26 (the exact weighted prior only for w = n−/n+ in version 3.2); fix MECH's label. | R |
| 4 | **"Two to five times narrower" is false** | PHEN:154 and PHEN:88. Measured ratios of draw spread to fixed-model error: 5.2 (Santander LightGBM), 2.0 (XGBoost), 1.2 (W0 control), 0.4 (Instacart), 0.7 (XGBoost test split), 1.1 (W0 test split) (REGRESSION.md:250; ADVERSARIAL.md:83). DIAG:107 and MECH:135 overgeneralize the same fact. | all three | "Up to about five times on Santander LightGBM (5.2×) and twice on XGBoost; on Instacart the fixed-model interval was wider than the spread across draws." | W |
| 5 | **"Later releases" of XGBoost is unverified** | PHEN:104, MECH:73. Merged to master on 2026-09-11; no release verified (THEORY.md:535; NOVELTY.md:138; ADV H-18, M-12). | PHEN, MECH, H′ | "A change merged in 2026 (XGBoost PR #12549) computes it exactly; all runs use the pinned 3.2.0". Scope every intercept sentence to w = n−/n+, including draft 13's main.tex:116 and :255 and supplement_extra.tex:216. | W |
| 6 | **Theorem-name map belongs in C59, and the slippage terminology map is missing** | DIAG and MECH rename Theorem 1 but file the map in C55, the factorial deviation. PREREG_v3's addendum (V3-02) names "Theorem 1(c)" wherever an Instacart number appears, so the vehicle is C59. MECH has no reader-visible map and no metric-to-score map for "slippage", whose sign flips (REGRESSION.md:38, :351-355, :363-364). | DIAG, MECH; H′ only if renamed | H′ keeps "Theorem 1", so no name map is needed. File C58 K25 (the metric-to-score terminology note) in any case. If the author renames, file the map in C59 and print a Supp. map. | R |
| 7 | **The "none H" budget sentence can print a false clause** | ANCHORS.md:254 (D9) and :456 (R22): the none-H form "so its cost at 60 trees depends on the budget" is false when W also leads at B60. PHEN:238's reading repeats the false inference. Only MECH lists the fix (MECH:236, :290, :305). | all; H′ | Decide and file the form fix before opening; rewrite PHEN:238. | R |
| 8 | **The calibration-interaction upper bound is unresolved** | +0.0339 (STATS.md:59; AN K22) against +0.0366 (CLAIMS.md:35, :520, :949). REG read +0.01451 as the lower bound and +0.02753 as the Santander maximum; both candidate upper bounds come from the Instacart draws (REGRESSION.md:215-219). PHEN:117 and DIAG:84 print the range next to a two-protocol "30 of 30". | PHEN, DIAG, H′ | Print the direction only (MECH:98) until the Instacart PREREG_v2 draw file is read. It appears to be an opened PREREG_v2 output (BOUNDARY.md:164); confirm its class there before opening it. Name the protocol with the range. | E + W |
| 9 | **Instacart per-label values are not stored** | Per-label Instacart slippage strips and the Instacart "readable labels" count need re-aggregation of stored predictions, which is a new unregistered analysis needing author approval (REGRESSION.md:379-381, :391; FIGURES via EVIDENCE_PACK.md:123). All three claim "strips for every released configuration". | all three; H′ | Scope the supplement strips to Santander (plus the XGBoost mirror). Take Table 1's Instacart cells only from the stored median and quartiles. Otherwise ask the author and label the result T3 or T4 with its date. | E + W |
| 10 | **Co-primary disclosure missing** | PHEN omits "the factorial made rare-tercile recall co-primary after the PREREG_v2 values were seen" (PREREG_v4 0 (ii); draft 13 main.tex:253). A grep of the PHEN outline finds no "co-primary" (COMPARISON.md:65, :219). | PHEN, H′ | Use MECH's words (MECH:115) in §6, and add the item to V1-01's exception list (MECH:136). | W |
| 11 | **Mirror anonymity leak** | The mirror allowlist ships prereg/ in full. It contains the forbidden package term at PREREG_v1.md:58 and :123, where the export fails closed (a blocker). It contains a time-zone abbreviation ten times in six prereg files with no gate pattern (a silent leak). make_factorial_display.py is not in the allowlist (EVIDENCE_PACK.md:86). ADV C-6: "FATAL if shipped". | all | Add the time-zone pattern to the export gate. The author decides how the registered files appear in the mirror (a redacted export whose original hash is listed in S-P, or exclusion with a note); never edit a committed registration. Add the display script to the allowlist. | P (before the mirror is built) |

### 5.2 Further items found by ADV and REG

| # | Item | Evidence | Fix | When |
|---|---|---|---|---|
| 12 | V1-01's exception list omits PREREG_v4 0(iv) | PHEN:155, MECH:136 (ADV H-10, M-8; CLAIMS.md:740) | List it | R + W |
| 13 | "Every fit to 600 trees"; XGBoost runs to 300 | PHEN:126 (REGRESSION.md:249) | Correct | W |
| 14 | "Realized most of it" from the weighted prior | PHEN:15, :56-57, :161 (ADV H-8; REVIEW_A.md:28) | "Began on it and stayed close" | W |
| 15 | Built-in consequences presented as checks | Frontier markers; no stored 1.0 at T = 60 under a cap; W0's near-realization (ADV H-7, M-2; THEORY.md:307-308) | Label BUILT-IN at first mention | W |
| 16 | Remediation audited "at scale"; "each closed part of the gap" | DIAG:9, :14, :54, :64, :187 (REGRESSION.md:312-316; ADV G-6, G-7); also CMP's H row (COMPARISON.md:330) | Drop or scope, as in section 4.1 | W |
| 17 | The scope clause mixes the factorial cell with the full-data c = 5 run | PHEN:162 (REGRESSION.md:305) | "in the full-data runs at c = 5" | W |
| 18 | Label collisions P1-P5 / N1-N3 | MECH:76-82 (REGRESSION.md:360-362) | Relabel | W |
| 19 | The registered word "replication" in the body without a gloss | MECH:113, :140; DIAG P7.3 (ADV G-9, M-7) | Gloss "five 90% subsamples of one training set", plus MECH's S8 note | W |
| 20 | The Figure 3 correction at SX:372 is not in C59; S8:372 mislabels PREREG_v2 secondaries as "not registered" | REGRESSION.md:405; EVIDENCE_PACK.md:53 | Add both to C59 and C58 | R |
| 21 | Guardian flags carried forward | C54 (3)'s timestamp falls after the benchmark opening (FABLE_NOTES N-04 N1). fx_queue_aw.sh:51-52 will print the XGBoost selected configurations (N2). | Correction item in C58; the author decides before the queue reaches that line | R + P |
| 22 | Code gap: the Instacart W merge | make_factorial_display.py:172-176 (EVIDENCE_PACK.md:60) | Merge step plus test | R (code) |
| 23 | "Any intervention that promises a known logit shift" | MECH:127 (REGRESSION.md:324) | Drop, or keep only with "untested" | W |
| 24 | H′'s page reserve has not been measured | Section 4.1 estimate: about 0-2 free lines in the worst case | Build on w0_leads_full and incomplete_full; tag about 15 cut-first lines. Flip condition 3 applies. | P |
| 25 | The gate date is not tied to the actual opening | Section 4.4, item 7 | Fix the gate against the author's planned opening | P |

Before C55, C58 and C59 are filed, REG's closing checks must run (REGRESSION.md:510-515):
- a mechanical diff of every "verbatim" sentence in H′ against E27, FCS, CASE and the registrations;
- the banned-word list over the variants;
- K5 dropped.

---

## 6. Fallback to the Findings track

- **How Findings works at ECIR.** It is by invitation from the full-paper pool: "Some high-quality submissions not accepted as main papers may be invited" (ECIR_CORPUS.md:51). The same paper is printed in the same volumes, 10-18 papers a year against 46-57 full papers (ECIR_CORPUS.md:96-98). Nothing about the architecture needs to change for a Findings outcome.
- **The architecture does not discriminate here.** Both blind reviewers would support Findings for PHEN, DIAG and MECH. The D13 outline's "no" and "n.a." are partly form-driven (section 2.4); all nine full-PDF reviews said yes.
- **What does discriminate is "high quality" read as soundness.** The things that can lose a Findings invitation:
  - a checkable registration error (items 1, 3, 6, 7, 12, 20);
  - a false number (items 4, 8, 13);
  - an anonymity leak (item 11) or over-length (item 24). Both are desk rejects and forfeit both tracks.
- **Does H′ maximize the Findings chance too? Yes, conditionally.**
  - Its outcome robustness helps: a clean negative under S-D, with the phenomenon still standing, has the shape of the evaluation and diagnostic papers that are over-represented in Findings (ECIR_CORPUS.md:21-23; a risk signal on small numbers, not a rate).
  - The claim discipline it imports from MECH is what reviewers read as soundness.
  - The exception is page safety. If H′ cannot be measured to close, MECH without fills is the safer hedge for both tracks (flip condition 3).
- **What would change if Findings were the explicit target.** Nothing structural. Keep the practitioner check visible (the metadata feasibility check and the three-step Recipe in the Contributions and the Conclusion). Teach the registration in one sentence. Prioritize section 5 over any optional display work.

---

## 7. Confidence statement

**What this meta-review can establish:**
- which reject reasons are shared by every architecture and survive every layout (U1 and U2: four of four reviewers, with the same evidence);
- which defects each outline carries (REG checked them against the filed print, the registrations and the opened files);
- which parts of the blind preference transplant (the reasons A and B give are bookkeeping, not spine);
- that D13's last place is robust while its absolute score is form-inflated.

**What it cannot establish:**
- **Whether H′ reads better than MECH as a paper.** H′ has not been reviewed blind, and its expected score is an inference from transplanted reasons.
- **Absolute acceptance.** The scores are outline scores on a different instrument from PDF reviews. They are not predictions of acceptance. The calibrated panel record says architecture and presentation changes have moved clarity only in paired comparisons, while independent overall scores stayed at -1 (EVIDENCE_PACK.md:65). U1 and U2 are the likely ceiling whatever the architecture.
- **How reviewers of the real paper will react to outcomes.** The blind reviewers scored the mixed outcome plus one-line conditionals; S-A to S-E are hypothetical.
- **Whether Fig. 1 design C works, whether H′ fits the page, and whether C55 (6) lands before the opening.** Each of these is a flip condition, not a finding.
- **Independence.**
  - A and B are two LLM reviewers of LLM-written outlines, so n = 2 and they may be correlated.
  - The unblinded reviewers knew the policy.
  - Every reviewer read the outlines' own self-critiques.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/EVIDENCE_PACK.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/FABLE_NOTES.md; RUBRIC_OUTLINE.md
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/w3_blind/KEY_PRIVATE.txt (mapping only)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_16A_reviewer/REVIEW_A.md, review_A.json (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_16B_reviewer/REVIEW_B.md, review_B.json (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_17_comparator/COMPARISON.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_18_adversarial/ADVERSARIAL.md (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_19_regression/REGRESSION.md, regression.json (full)
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/P_draft13.md (full); packs/w3_blind/P1-P4.md (line, word and byte counts; diff of P4 against P_draft13.md, header line only)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_15_mechanism/P.md lines 1-30, 44-92; grep hits at :115, :136, :298
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_13_phenomenon/P.md lines 1-30, 50-80; grep hits at :154, :242, :246, :298, :303
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_14_diagnostic/P.md lines 1-27, 180-200; grep hits at :88, :260
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_13_phenomenon/NOTES.md lines 45-55
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_04_prereg/ANCHORS.md lines 250-258, 310-320, 452-460
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w0_02_boundary/BOUNDARY.md lines 1-40 (instruction block and rulings); grep hits at :51, :100, :164
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ECIR_CORPUS.md (grep for Findings)
- C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_08_experiment_stats/STATS.md (grep hits at :244, :256, :262)
- C:/dev/capsel_run_2026-09-24/panel_2026-09-25/rubric.md (full)
- C:/dev/oss-d13/publications/ecir/main.tex (grep for the isotonic comparison; lines 114, 188, 195, 197)
- C:/dev/oss-d13/publications/shared/figures/numbers.tex (grep for the calibration macros: lines 35, 915, 2481)

## Sources NOT read
- The three candidates' NOTES.md in full, and the rest of their P.md files: NOT ACCESSED beyond the lines listed. The comparator, adversarial and regression reports cover them line by line, and I checked their key citations at the lines above.
- THEORY.md, CLAIMS.md, NOVELTY.md, FIGURES.md, AUDIT.md, REPRO.md, ASSETS.md: NOT ACCESSED directly. I used them only as quoted by EVIDENCE_PACK, ADV and REG.
- prereg/ files, deviations.md, CASE/FCS/E27: NOT ACCESSED. Registered wording comes from REG's word-for-word checks.
- The Instacart PREREG_v2 draw file (for item 8): NOT ACCESSED. It is not needed for a meta-review, and its class should be confirmed in BOUNDARY.md first.
- The panel folder X/Y reviews, mocks, PDFs and briefing units: NOT ACCESSED.

## Forbidden areas
- None of these was opened, listed, grepped, previewed or hashed: `fx_results/`, `fx_logs/` (any file), `fx_display_real_partial/`, the Drive `eb_results/factorial/` tree, any `msc-thesis/experiments/*factorial*` folder, any queue file, workstation A.
- No sealed PREREG_v4-v6 output was used. The only factorial facts used are registered designs and statements quoted by other reports from draft 13's text.
- Near-misses (metadata only): one `ls` of `fable_stage1/agents/` and `packs/` showed folder names, including `codex_ping`, which I did not open. `numbers.tex` was grepped for three named calibration macros from the PREREG_v2-era released pairs; it is CONTENT_ALLOWED draft-13 material and holds no factorial result.
- No incident file was needed.

## Confidence
Medium. The shared fatal reasons, the merged scores and the must-fix items rest on quoted, line-cited reports that I checked. The choice between H′ and MECH-with-fixes is a close judgement from plan-level outlines, two blind reviewers and an untested hybrid.

## Biggest concern
The redesign is being chosen by the dimension reviewers can see in an outline (claim discipline, ordering), while U1 and U2 are content limits that nine full-PDF reviews have already priced at -1. The one lever that changes content before the deadline is C55 (6). It competes for the same pre-opening days as C55, C58 (without K5), C59, the none-H form fix, the repaired variants note, the six to eight code items and the Fig. 1 reader test. The window closes when the author opens the first sealed file, and the gate dates in the reports disagree (09-28 against the 10-01 and 10-02 cut-offs). If Stage 2 spends that window polishing the hybrid's prose and C55 (6) misses the opening, H′ leads with a T3 protagonist, and the result is the "honest but modest" paper that has so far earned a Findings invitation, not acceptance. My recommendation is therefore conditional in practice. Fix the gate against the real opening date. Commit or drop C55 (6) by then. Measure H′'s page fit early. If either the Fig. 1 test or the page fit fails without C55 (6), take MECH-with-fixes rather than defending a spine the evidence cannot yet carry.

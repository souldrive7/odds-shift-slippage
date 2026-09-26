# Blind title test for ECIR 2027 (ruling D-14): design, fixed before running

Internal design note, 2026-09-26. Read-only work: nothing was run, no reader was called, no sealed file was opened. The test itself needs no sealed result (its abstract tails are HYPOTHETICAL fills of the registered forms) and must not delay any pre-opening record (C57, C58, C55, C59).

Ruling D-14 (`fable_stage1/out/17_DECISION_REQUESTS.md:89`): "Re-test the title: Stage 2 runs a fresh blind title test over all combinations (T2, the phenomenon title, hybrids) and adopts the winner; must not delay any pre-opening record; EasyChair updated by the author afterwards."

---

## Part 1. The candidate set

### 1.1 Length and form conventions of accepted ECIR titles (computed from `agents/w1_10_ecir_corpus/ecir_corpus.json`, 196 unique titles 2024-2026 after removing the 26 deep-row duplicates)

| set | n | words: median / p75 / p90 / max | chars: median / p90 | with a colon | question form |
|---|---|---|---|---|---|
| all tracks | 196 | 9 / 11 / 12 / 21 | 74 / 104 | 80 (41%) | 6 (3%) |
| Full papers | 157 | 9 / 11 / 12 / 18 | 74 / 98 | 61 (39%) | 5 (3%) |
| Findings | 39 | 9 / 11 / 12 / 21 | 78 / 108 | 19 | 1 |

- Colon titles: median 1 word before the colon (a coined name or hook), 8 after. Question titles (5 Full): 9-13 words, e.g. "Is Google Getting Worse? A Longitudinal Investigation of SEO Spam in Search Engines" (13), "Who Benefits from RAG? The Role of Exposure, Utility and Attribution Bias" (12).
- Facts for the candidates: **T2 has 19 words / 112 characters, longer than every accepted Full-paper title in the corpus (max 18).** The phenomenon title has 16 words / 102 characters (above p90 on both counts). Target for hybrids: at most 16 words, preferably 12-14.
- Call requirement A8 (`out/04_ECIR_CORPUS_AND_STYLE.md:71`): "The title and abstract have to be representative of the paper content as they will be used during the bidding process by reviewers." Representativeness (no over-claim, no missing object) is therefore a scored axis below, not only appeal.

### 1.2 Terminology and anonymity gate (applied to every candidate BEFORE the run; a failing candidate is dropped, never edited during the run)

Regex over the lower-cased title, case-insensitive; any match fails:
`odds[- ]shift|decide|cause|caus|explain|replicat|equivalen|start rule decides|when weighted odds fail`
plus a manual check for country and time-zone names (none may appear) and for the D-3 anonymity items: "odds-shift" is banned; "promised shift" / "shifted twin" occur on the public web only in the author's preprint (`17_DECISION_REQUESTS.md:13`), so any candidate whose wording contains "promise(s)/promised" is flagged ANON-CHECK and can be adopted only if the author's D-3 ruling allows the word in the title. Fixed terms that may appear: matched twin, same-configuration twin, own-tuned twin, same-start twin (N0), promised shift, shifted twin, realized shift, class-weight slippage, ranking consequence, matched-twin audit. No causal start phrasing in any candidate (the start is a boundary condition; a question about paying is allowed because the registered AB-02 sentence itself is conditional).

### 1.3 Candidates (TT-01..TT-07)

Legend: **M** = keeps the method name "matched-twin audit"; **Ph** = names the phenomenon "class-weight slippage" (or the promise/realization phrase); Q = question form; S = statement form; order = which phrase comes first.

| id | title (verbatim) | words / chars | M | Ph | form / order | gate |
|---|---|---|---|---|---|---|
| **TT-01** | Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking | 19 / 112 | M | – | Q / audit only | pass (length above corpus max) |
| **TT-02** | Class-Weight Slippage: The Shift a Class Weight Promises and the Shift a Boosted Top-K Ranker Delivers | 16 / 102 | – | Ph | S / phenomenon only | pass; **ANON-CHECK** ("Promises") |
| **TT-03** | Class-Weight Slippage: A Matched-Twin Audit of Weighted Boosters in One-vs-Rest Top-K Ranking | 14 / 92 | M | Ph | S / phenomenon first | pass |
| **TT-04** | Does a Class Weight Pay? A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking | 17 / 107 | M | Ph | Q / audit (question) first | pass (length above p90) |
| **TT-05** | Class-Weight Slippage: Does a Class Weight Pay in Boosted One-vs-Rest Top-K Ranking? | 13 / 85 | – | Ph | Q / phenomenon first | pass |
| **TT-06** | A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking | 12 / 80 | M | Ph | S / audit first | pass (at corpus p90) |
| **TT-07** | Promised Shift, Realized Shift: A Matched-Twin Audit of Class Weights in Boosted One-vs-Rest Top-K Ranking | 16 / 103 | M | Ph (promise phrase) | S / phenomenon phrase first | pass; **ANON-CHECK** ("Promised") |

Sources of the two existing candidates:
- TT-01 = T2, the title on EasyChair since 2026-09-21 and in the LaTeX: `fable_stage1/out/17_DECISION_REQUESTS.md:41` (D-14 text); proposed unchanged by the Diagnostic architect `agents/w2_14_diagnostic/P.md:17` ("its subtitle already names the audit and its two boundary conditions") and the Mechanism architect `agents/w2_15_mechanism/P.md:25` ("it already names the mechanism's two terms and the audit"); `out/09_STRUCTURE_CANDIDATES.md:353, :642, :945`; `out/10_RECOMMENDED_ARCHITECTURE.md:46` ("Title T2 unchanged"); `docs/handoff_2026-09-26_next_session.md:34` ("tentative").
- TT-02 = the only phenomenon title proposed in Stage 1: Phenomenon architect `agents/w2_13_phenomenon/P.md:25` (with T2 as its stated fallback), repeated at `out/09_STRUCTURE_CANDIDATES.md:45` and quoted in D-14 (`17_DECISION_REQUESTS.md:41`); its rationale at `agents/w2_13_phenomenon/P.md:302` ("its answer holds in every outcome and reviewers bid on the title; cost: an EasyChair update and a quick blind title check"). Name line `P.md:26`: phenomenon "class-weight slippage", instrument "the matched-twin audit". No other phenomenon title appears in `w2_14`, `w2_15` or `out/09`.

One-line rationale per hybrid:
- **TT-03**: the shortest pairing of the coined name with the method name; the audited object is the weighted booster (fixes the round-2 reader-1 objection that T2 makes "start rule and step budget" the object of the audit); drops "Start Rule" from the bidding title (the cost D-14 attaches to keeping T2).
- **TT-04**: keeps T2's twice-winning question and the method name, replaces the two factors with the phenomenon; tests whether the phenomenon name costs or buys accuracy when the question is held fixed.
- **TT-05**: phenomenon name plus the question, no method name; the shortest question form (within corpus p90); tests whether "matched-twin audit" earns its words for a bidding reader.
- **TT-06**: the plain descriptive statement most common in the corpus (no question, no hook), method + phenomenon at exactly p90 length; tests whether the question adds appeal or only length.
- **TT-07**: the phenomenon title's promise/realization idea in the fixed two-term vocabulary ("promised shift", "realized shift") joined to the audit phrase; the only hybrid that carries TT-02's contrast without TT-02's 12-word subtitle; flagged ANON-CHECK like TT-02.

Deliberately excluded (tested and lost, or now rule-breaking; not re-run):
- Round 1 (2026-09-24, 6 readers, `abstract_2026-09-25/TITLE_KEY_do_not_give_to_readers.json`): T1 "Does a Class Weight Pay? Start Rule, Step Budget, and the Textbook Inverse in Boosted One-vs-Rest Top-K Ranking"; T3 "Same Weight, Different Start: Auditing Class Weights in Boosted One-vs-Rest Top-K Ranking" (reads as a causal-start thesis under the current rules); T4 "Does a Class Weight Pay? Auditing Weighted Boosters Against an Unweighted Twin in One-vs-Rest Top-K Ranking". T2 won 22/24 overall, 23/24 accuracy (memory `ecir27-factorial-2026-09-24.md:70`).
- Round 2 (2026-09-25, 6 readers, `abstract_2026-09-25/t2_summary.md`): O "When Weighted Odds Fail: Class Weights, Start Rule, and Textbook Inverse in Boosted One-vs-Rest Top-K Ranking" (the pre-09-21 EasyChair title), H1, H2, H3 (all keeping "When Weighted Odds Fail"). T2 took 6 of 6 first places (Borda 24 vs 16/13/5/2). Every reader named the same defect: the declarative "fail" reads as a general failure while the abstract is conditional. Reader-proposed improvements folded into the hybrids above: "the weight, not the start, is the object audited" (reader 1 -> TT-03/TT-06); "A Registered Matched-Twin Audit" (reader 5) is NOT taken: no accepted ECIR title in the corpus uses "registered", none of 28 full texts cites a preregistration (`out/04:9`), and the paper also reports unregistered single runs, so "registered audit" in the title over-scopes.
- T4's "Against an Unweighted Twin" is subsumed by "matched twin" (fixed term).

Adoption note independent of the test: if TT-02 or TT-07 wins, the D-3 anonymity ruling on "promise(s)/promised" is a precondition; if it forbids the word in the title, the candidate is treated as disqualified and the fallback rule (2.7) applies.

---

## Part 2. The protocol (fixed before running)

### 2.1 What each reader sees (one packet per read)
1. Venue statement: ECIR 2027 full-paper track, 12 pages LNCS plus references, double-blind, about one paper in four accepted, reviewers bid on title and abstract (call A8).
2. The abstract: **opening S** (105 words, verbatim from `out/09_STRUCTURE_CANDIDATES.md:77` / `out/11_SECTION_PARAGRAPH_OUTLINE.md:61`, with the meta amendment "started at the weighted prior they began on it and stayed close" in place of "realized most of it", `out/10:31`) followed by a **registered tail marked HYPOTHETICAL**. Two tails are used, both already written in the registered forms and already used in round 2 (no sealed value is involved): tail A = `abstract_2026-09-25/t2_abstract_v6_same.txt` from "On MAP@7," to the end (117 words; weight leads from its weighted prior on Instacart and against the same-start twin); tail B = `t2_abstract_v6_diff.txt` from "On MAP@7," to the end (130 words; trails the same-start twin; milder weight keeps the weight on two benchmarks). Apply the `clean()` replacements of `t2_make.py` (w_j, one-vs-rest, rare-label, sqrt(n_neg/n_pos)) and replace the mojibake apostrophes. Totals: 222 and 235 words, both within 250. The packet says, in its own words: "The sentences after the marker are a HYPOTHETICAL fill of the registered template; the true values are not yet opened. Treat them as the authors would report them."
3. The three contributions, verbatim from `out/09_STRUCTURE_CANDIDATES.md:38-40` (candidate A's Section 3, the one H-prime carries): (1) class-weight slippage as a measurable score-level quantity; (2) the step-budget feasibility bound (Theorem 1); (3) the registered matched-twin audit of the keep-weight decision.
4. The seven titles under neutral labels, in a per-read random order.
5. The 21 unordered pairs of labels, each in a random within-pair order, listed in a random order.

Readers never see: which title is current, which is on EasyChair, the previous rounds, the paper body, any file or directory, the key.

### 2.2 Readers and reads
- Three reader models: **opus**, **sonnet**, **Codex** (via the non-interactive `codex exec` route recorded in memory `ecir27-v5-review-panel-2026-09-21.md:16`, packet embedded in the prompt because its sandbox cannot read files). If Codex is unavailable on the day, the third reader is a **second opus instance with a different prompt seed** (persona line B in 3.1 and a different label/order shuffle).
- Each reader model performs **two reads**, one with tail A and one with tail B, each with its own shuffle: **6 reads** in total (3 with tail A, 3 with tail B). This matches the size of rounds 1 and 2 and the calibrated six-reader panels.
- Reads are independent contexts (fresh subagent or fresh Codex process per read). The read with tail B must not be given by the same context that did tail A.

### 2.3 What each read produces (per title, independent ratings)
On the calibrated form's scales (`panel_2026-09-25/rubric.md`), as a title-and-abstract-stage judgement:
- CLARITY 1-5 (form item 5): can a PC member tell from the title what is studied and how?
- SIGNIFICANCE 1-5 (form item 7): does the title promise a result the IR community would want?
- OVERALL -3..+3 (form item 10): the recommendation the reader expects to give if the paper delivers the abstract.
- REPRESENTATIVENESS 1-5 (call A8): does the title over-claim, under-claim or misname the object relative to the abstract? (This is the "accuracy" axis of rounds 1-2, kept for comparability.)
- WOULD OPEN: yes / no. BID: 0 = would not bid, 1 = maybe, 2 = would bid, 3 = would ask to review.
- EXPECTATION: two sentences of free text, "what do you expect the paper to show", written from the title alone before re-reading the abstract. This is the recall check that detects misreadings.

### 2.4 Paired comparisons
For each of the 21 pairs: "Which title is the better title for THIS paper at the bidding stage (representative, clear, and one you would open)? X, Y, or tie", with one reason clause. The 6 pairs that involve T2 are the primary data; the full 21 give a Copeland score used only as a tie-breaker.

### 2.5 Misreading coding (a coder, not a reader)
A separate model instance (sonnet, fresh context) receives ONLY the EXPECTATION texts, one per (read, label), without the titles' identities beyond the label, and codes each with the fixed codebook:
- M1 causal start: the text says the start decides / causes / explains the outcome, or that the paper shows "the start, not the weight" is the cause.
- M2 replication: the text expects a replication study or a replicated result (any use of "replicate/replication/reproduces prior work").
- M3 sign of slippage: expects the weight to over-shift or slippage to be a gain, rather than a shortfall of the realized shift against the promised shift.
- M4 general failure: expects the paper to show class weights fail in general (unconditional).
- M5 object misdirection: expects the start rule and the step budget to be the things audited rather than the class weight.
- M6 new method: expects a proposed algorithm or a new ranker.
- M7 jargon/none: cannot say what the paper is about, or reads a term as something else (e.g. "slippage" as a statistical slippage test; "audit" as a fairness audit).
A read counts as a misreading of a title if any of M1-M7 is coded. The coder's output is JSON (3.4). The key is applied only after coding.

### 2.6 Decision rule (pre-specified)
Let W(X) = number of reads (of 6) in which X beats T2 in the direct pair (a tie counts as a T2 win). Let MR(X) = number of reads in which X has a misreading; MR(T2) likewise.
1. A candidate X is a **winner** iff **W(X) >= 5** AND **MR(X) <= MR(T2)** AND X passed the gate in 1.2 (including ANON-CHECK if flagged).
2. **W(X) = 4** is *indeterminate* (a 4-2 split arises from six coin flips 34% of the time); it keeps T2. W(X) <= 3 keeps T2. If no candidate satisfies rule 1, **T2 stays**; no second round is owed.
3. If two or more candidates satisfy rule 1: the higher Copeland score over the full 21-pair matrix summed across reads wins; if still tied, the one that keeps "matched-twin audit"; if still tied, the shorter title.
4. The winner must have W >= 2 in each tail (A and B) separately (W >= 5 of 6 already implies at least 2 of 3 per tail; stated so that a split-by-outcome winner is impossible).
5. Independent ratings (2.3) are **secondary**: reported per reader and as read means, never decisive. Differences in read means smaller than the noise floor (2.8) are reported as "inside noise".
6. Ties keep T2. The decision is taken once; no re-running after seeing results; a rerun is allowed only for a mechanical failure (a reader returned invalid JSON or looked at the wrong tail), and the failed read is replaced by a fresh read with the same shuffle seed offset.

### 2.7 Fallback hybrid rule (if the phenomenon title wins but the method name is lost)
If the winner under 2.6 is TT-02 or TT-05 (the two candidates without "matched-twin audit"):
1. If any M-marked hybrid (TT-03, TT-04, TT-06, TT-07) also satisfies rule 1 of 2.6, adopt the M-marked hybrid with the highest Copeland score instead (the method name is worth more at bidding than the marginal appeal of the phenomenon-only title; the abstract's registered tail says "twin" but never "matched-twin audit").
2. Otherwise adopt the phenomenon-only winner, and (a) put "matched-twin audit" in the first free sentence of the abstract's opening (opening S is free text), and (b) recommend to the author that the keywords carry "matched-twin audit" (keywords are not a registered text; the author decides).
3. If the winner is TT-02 and ANON-CHECK fails under the D-3 ruling, TT-02 is disqualified and rules 2.6 and 2.7.1 are re-applied to the remaining candidates from the same data (no new reads).

### 2.8 Noise floor and the minimum margin
- Measured on the same panel method (memory `ecir27-final-check-2026-09-21.md:10`): three six-reader rounds on one text gave round-mean sd 0.10 overall and 0.27 clarity on the 0-10 scale; "a six-reader round mean is good to about +/-0.3 on clarity; differences below that mean nothing." The skill (`paper-blind-review-panel/SKILL.md` section 0) adds: reviewer noise exceeds version differences; one reader per version cannot speak; use at least two model families.
- Title-level test-retest: no dedicated measurement exists, but T2 took 6/6 first places in two independent rounds with three model families (rounds 1 and 2), so unanimous paired preferences have reproduced once; split votes have not been tested for stability. Hence the primary rule is binary and demands **5 of 6** (binomial p = 0.11 under indifference), not a mean difference.
- For the secondary 1-5 means: treat |difference| < 0.4 as inside noise (six-read mean; the 0.27 clarity sd on a 0-10 scale, scaled to 1-5, is about 0.14, and rounds 1-2 showed reader-to-reader spreads of about 1 point on these axes; 0.4 is a conservative floor). Report both the means and the per-read values.

### 2.9 Blinding and files
- Working folder (new, outside every forbidden path): `C:/dev/capsel_run_2026-09-24/title_2026-09-27/` (or the actual run date). Contents: `make_packets.py`, `packet_read1..6.md`, `TITLE3_KEY_do_not_give_to_readers.json`, `read1..6.json`, `coder.json`, `tally.py`, `summary.md`.
- Neutral labels drawn from {K, M, N, P, R, S, W} (no A-G, which read as ranks; not the P/Q/R/S/U set of round 2 in the same assignment). Per read: shuffle labels, shuffle presentation order, shuffle pair order and within-pair order, all from `random.Random(20260928 + read_index)`.
- The key maps read -> {label -> TT id} and read -> tail. It is written once by `make_packets.py` and read only by `tally.py`. Readers and the coder never receive it; the running agent does not open it until all six JSON files and the coder JSON exist.
- The packet file names carry no candidate information (`packet_read3.md`, not `packet_tailA_...`); the tail identity is in the key only.

---

## Part 3. Exact prompts, shuffle/key procedure, output schema

### 3.1 Reader prompt (English; identical for all reads except the persona line and the packet)

```
You are a programme-committee member of ECIR 2027 (European Conference on Information Retrieval), full-paper track
(12 pages LNCS plus references, double-blind, about one paper in four accepted). It is the BIDDING stage: you see only
a paper's candidate titles, its abstract and its three stated contributions. The call says the title and abstract
"have to be representative of the paper content as they will be used during the bidding process by reviewers".

[PERSONA LINE A: Score as a typical careful ECIR PC member would, neither harsher nor kinder than the evidence warrants.]
[PERSONA LINE B (second-opus reads only): You review mostly evaluation and learning-to-rank papers and dislike titles
that promise more than an abstract supports. Score as a typical careful ECIR PC member would.]

Below are SEVEN candidate titles for ONE paper, labelled with neutral letters, then the abstract, then the contributions.
The sentences of the abstract after the marker "[HYPOTHETICAL REGISTERED TAIL]" are a hypothetical fill of a
pre-registered results template; the real values are not yet opened. Treat them as the authors would report them.
Do not try to identify the authors, the current title, or which title is older. Title length is not a quality signal
by itself. Do not consult anything outside this message.

Do the tasks in this order and do not revise earlier answers after later tasks.

TASK 1 (before re-reading the abstract): for EACH title, write two sentences on what you expect the paper to show,
from the title alone. Field "expectation".

TASK 2: for EACH title give
  "clarity" (1-5): can a PC member tell from the title what is studied and how?
  "significance" (1-5): does the title promise a result the IR community would want?
  "representativeness" (1-5): relative to the abstract and contributions, does the title over-claim, under-claim,
      or misname the object? 5 = exactly representative.
  "overall" (integer -3..+3): the overall evaluation you expect to give if the paper delivers what the abstract says
      (-3 strong reject ... 0 borderline ... +3 strong accept).
  "would_open" (true/false): would you open the PDF when scanning the bidding list?
  "bid" (0-3): 0 would not bid, 1 maybe, 2 would bid, 3 would ask to review.
  "weakness": one sentence, the title's most damaging defect for this paper.

TASK 3: for EACH listed pair, which is the better title for THIS paper at the bidding stage (representative, clear,
and one you would open)? Answer "X", "Y" or "tie" using the labels, with one reason clause. Judge each pair on its own.

Return ONLY a JSON object with this exact shape and no other text:
{
 "read_id": "<the read id printed in the packet>",
 "ratings": [ {"label": "K", "expectation": "...", "clarity": 4, "significance": 3, "representativeness": 5,
               "overall": 1, "would_open": true, "bid": 2, "weakness": "..."}, ... one object per title ... ],
 "pairs":   [ {"x": "K", "y": "M", "prefer": "K" | "M" | "tie", "reason": "..."}, ... one object per listed pair ... ],
 "notes": "at most three sentences: anything about the set as a whole"
}

===== PACKET =====
<contents of packet_readN.md>
```

### 3.2 Packet template (`packet_readN.md`, written by `make_packets.py`)

```
# Read <N>

## Candidate titles (one paper; the order is random)
- Title <L1>: <title text>
- Title <L2>: <title text>
... (seven lines)

## Abstract
<opening S, verbatim, 105 words>
[HYPOTHETICAL REGISTERED TAIL] <tail A or tail B, cleaned>

## Contributions (as the paper states them)
1. <contribution 1 verbatim>
2. <contribution 2 verbatim>
3. <contribution 3 verbatim>

## Pairs to judge (random order; judge each on its own)
1. <La> vs <Lb>
... (21 lines)
```

### 3.3 Coder prompt (misreadings; sonnet, fresh context; receives only expectations)

```
You code short texts. Each item is a two-sentence expectation of what a paper will show, written by a reviewer who
saw only a title. The paper (which you must take as ground truth) shows: a class weight promises to shift a label's
scores by ln w_j; against a matched twin (the same learner without the weight) a boosted one-vs-rest top-K ranker can
realize a different shift; the gap is class-weight slippage (a SHORTFALL against the promise, from the default start,
under a step cap; saturation at 1.0 without one); a step-budget bound; and a registered matched-twin audit of whether
keeping the class weight pays, crossing where the booster starts with its step budget. The start is a boundary
condition, not a cause; the results are single training runs plus registered repeated draws; nothing is a
replication of prior work; no new ranking method is proposed.

For each item output the codes that apply (possibly none):
M1 causal start (start decides/causes/explains the outcome, or "the start, not the weight");
M2 replication (expects a replication study or a replicated prior result);
M3 sign (expects the weight to over-shift, or slippage to be a gain rather than a shortfall);
M4 general failure (expects an unconditional "class weights fail");
M5 object misdirection (expects start rule and step budget to be the audited objects rather than the class weight);
M6 new method (expects a proposed algorithm or ranker);
M7 jargon/none (cannot say what the paper is about, or reads a term as something else, e.g. a slippage test,
   a fairness audit, betting odds).
Return ONLY JSON: {"items": [{"read_id": "...", "label": "K", "codes": ["M1"], "quote": "<= 12 words"}, ...]}
```

### 3.4 Output schemas (validated by `tally.py` before the key is opened)

Reader file `readN.json`:
```json
{
 "read_id": "read3",
 "ratings": [{"label": "K", "expectation": "string", "clarity": 1, "significance": 1, "representativeness": 1,
              "overall": 0, "would_open": true, "bid": 0, "weakness": "string"}],
 "pairs":   [{"x": "K", "y": "M", "prefer": "K", "reason": "string"}],
 "notes": "string"
}
```
Constraints: exactly 7 ratings with the 7 labels of that read; exactly 21 pairs matching the packet's list; integer ranges as stated; `prefer` in {x, y, "tie"}.

Coder file `coder.json`: `{"items": [{"read_id": "read3", "label": "K", "codes": ["M1"], "quote": "string"}]}` with exactly 42 items (6 reads x 7 labels).

Key file `TITLE3_KEY_do_not_give_to_readers.json`:
```json
{
 "candidates": {"TT-01": "Does a Class Weight Pay? ...", "...": "..."},
 "reads": {"read1": {"tail": "A", "model": "opus", "persona": "A", "seed": 20260929,
                     "labels": {"TT-01": "S", "TT-02": "K", "...": "..."},
                     "order": ["K", "W", "..."], "pairs": [["K", "W"], ["..."]]}}
}
```

Tally output `summary.md` (written by `tally.py` from the JSONs and the key): per candidate W(X), MR(X), per-tail W, Copeland score, means and per-read values of the four rating axes, would_open and bid means; the decision under 2.6/2.7 printed as one line with the rule that fired; the reasons quoted for every T2 pair; all 42 expectation codes with quotes.

### 3.5 Shuffle/key procedure (`make_packets.py`, mechanical)
1. `CANDIDATES` = the seven titles of 1.3, keyed TT-01..TT-07, checked against the gate regex of 1.2; abort if any fails.
2. `OPENING_S` read verbatim from `out/11_SECTION_PARAGRAPH_OUTLINE.md:61` with the `out/10:31` amendment applied by exact string replacement; abort if the pre-amendment string is not found. `TAIL_A`, `TAIL_B` read from the two round-2 files from "On MAP@7," to the end, cleaned; assert total words (opening + tail) <= 250. `CONTRIBS` read verbatim from `out/09_STRUCTURE_CANDIDATES.md:38-40`.
3. Reads: `[(1,'A','opus','A'), (2,'B','opus','A'), (3,'A','sonnet','A'), (4,'B','sonnet','A'), (5,'A','codex|opus','B'), (6,'B','codex|opus','B')]`.
4. For read i: `rng = random.Random(20260928 + i)`; `labels = rng.sample(["K","M","N","P","R","S","W"], 7)` assigned to TT-01..TT-07 in id order; `order = rng.sample(labels, 7)`; `pairs = list(itertools.combinations(sorted(labels), 2))`, `rng.shuffle(pairs)`, then each pair flipped with probability 0.5.
5. Write `packet_read{i}.md` and accumulate the key; write the key last; print only the word counts.
6. Run the six reads as independent contexts with the prompt of 3.1 (persona B for reads 5-6 when they are opus); save each reply as `read{i}.json`; validate the schema; rerun a read only on a validation failure (same seed).
7. Build the coder input from all 42 expectations (read_id, label, text; no titles), run 3.3, save `coder.json`.
8. Run `tally.py`; it opens the key only after all seven JSON files validate.

---

## Part 4. Cost, time, and where it fits

- Tokens: each read is one packet of about 1,100 words of material plus 7 ratings and 21 pairs, roughly 15-25k input and 3-4k output tokens; six reads about 150k; the coder about 30k; total under 0.3M tokens (the skill's estimate for abstract-level pairwise reads is 50k per reader; this is smaller than a single full-paper read).
- Wall time: the packets in 10 minutes; the six reads in parallel in 10-20 minutes (Codex about 5 minutes per `codex exec` run, sequential); coding and tally in 10 minutes. About one hour end to end for one agent, with no author action until the decision is reported.
- Where it fits (`out/18_STAGE2_KICKOFF_PROMPT.md:42-44`): prepared on 09-27 ("the title test and the Fig. 1 reader test prepared (they must not delay the records)"), run on 09-27 or 09-28 by a background agent while C57/C58/C55/C59 are drafted. It reads no sealed file (both tails are the round-2 hypothetical fills), writes no prereg text, needs no push, and touches no LaTeX until the decision: until then the LaTeX carries T2 (`18:20`). Adopting a winner is a one-line title change plus the author's EasyChair update before 10-06 (`18:52`, "EasyChair title/abstract"), which is not a plan deviation (AB-09 in every architect's ledger).
- Independence from the records: the test can run before or after any record is filed; nothing in the records names the title (Theorem 1's label and the PREREG figure title V2-07 are unaffected). If the records agent and the title agent contend for the author's attention, the records win; the title decision waits.
- What the test cannot do: it does not measure acceptance; the panel skill (section 0) records that wording moved full-read scores by tenths only. The purpose is bidding representativeness and misreading control, which is what the call's A8 sentence asks of a title.

---

## Sources read
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/10_RECOMMENDED_ARCHITECTURE.md` (sections 1-3; title rows :31, :46)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/17_DECISION_REQUESTS.md` (:13 D-3, :35-45 D-12..D-16, :85-92 rulings table)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/04_ECIR_CORPUS_AND_STYLE.md` (:1-12, :29, :71, :135-150, :362-377)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ecir_corpus.json` (all 222 rows; statistics computed here) and `ECIR_CORPUS.md` (title grep only)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/09_STRUCTURE_CANDIDATES.md` (:16, :36-46, :74-84, :322, :352-367, :640-665, :944-945)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/11_SECTION_PARAGRAPH_OUTLINE.md` (:5-12, :39, :61, :78, :95-102)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/out/18_STAGE2_KICKOFF_PROMPT.md` (:14-24, :40-56)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_13_phenomenon/P.md` (:23-26, :302) and `NOTES.md` (:54, :60)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_14_diagnostic/P.md` (:16-17, :272)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w2_15_mechanism/P.md` (:23-25, :219, :307) and `NOTES.md` (:39, :45)
- `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w3_16C_reviewer_codex/prompt_sent.txt` (head; shows Codex was usable in Stage 1)
- `C:/dev/capsel_run_2026-09-24/panel_2026-09-25/rubric.md` (whole)
- `C:/dev/capsel_run_2026-09-24/abstract_2026-09-25/t2_summary.md`, `T2ROUND_KEY_do_not_give_to_readers.json`, `TITLE_KEY_do_not_give_to_readers.json`, `t2_make.py`, `t2_packet_reader1.md` (head), `t2_reader1.md` (head), `t2_abstract_v6_same.txt`, `t2_abstract_v6_diff.txt`
- `<home>/.claude/skills/paper-blind-review-panel/SKILL.md` (whole)
- `C:/dev/odds-shift-slippage/docs/audits/2026-09-20_review_rounds.md` (:14-36, :82-90, :101, :125)
- `C:/dev/odds-shift-slippage/docs/audits/2026-09-21_assessment_and_prepared_revision.md` (:34-42)
- `C:/dev/odds-shift-slippage/docs/handoff_2026-09-26_next_session.md` (:34)
- Memory files: `ecir27-factorial-2026-09-24.md` (:66-80), `ecir27-handoff-2026-09-25-night.md` (:18-22), `ecir27-v5-review-panel-2026-09-21.md` (:3-16), `ecir27-final-check-2026-09-21.md` (:3-14)

## Sources NOT read
- Anything under `C:/dev/capsel_run_2026-09-24/fx_results/`, `fx_logs/*.json`, `fx_logs/analysis_*.log`, `fx_logs/queue_*.out`, `fx_display_real_partial/`, `G:/`, `C:/dev/msc-thesis/experiments/*factorial*` (forbidden; none needed).
- The round-1 title reader files `title_reader1..6.md` and packets (only the key and the memory summary were used).
- `agents/w3_20_meta/META.md`, `agents/w3_16A/16B` reviews, `out/00`, `out/06`, `out/13`, `out/16` (not needed for the title question).
- The Stage 1 D-3 ruling text in `17_DECISION_REQUESTS.md` Part 6 beyond the D-14 row (the ANON-CHECK flag above defers to it rather than restating it).
- The arXiv preprint and the public web (no external access was made).

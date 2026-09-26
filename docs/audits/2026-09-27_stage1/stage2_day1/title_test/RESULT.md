# Blind title test (ruling D-14), run 2026-09-26 18:03-18:15 JST: RESULT

Design: `../title_test_design.md` (fixed before running) + `DESIGN_AMENDMENTS.md` (the two author-ruled changes and the
consequential rule adjustments, also fixed before any reader was called). Files: `make_packets.py`, `packet_read1..8.md`,
`prompt_read1..8.txt`, `read1..8.json`, `coder_input.json`, `coder_prompt.txt`, `coder.json`, `tally.py`, `tally_out.md`,
`TITLE3_KEY_do_not_give_to_readers.json` (written 18:03 by the script; opened by `tally.py` at 18:15, after all nine JSON files
validated). Nothing in the repository was edited; no forbidden path was opened; no sealed value was involved (both abstract tails
are the round-2 HYPOTHETICAL fills of the registered forms, marked as such in every packet).

## 1. Decision (pre-specified rule 2.6 with amendment A4, applied mechanically by tally.py)

**Winner: TT-04 = "Does a Class Weight Pay? A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking"** (16 words / 107 characters).

- W(TT-04) = **8 of 8** reads prefer it to T2 in the direct pair (tail A 4/4, tail B 4/4; threshold n-1 = 7). Under the original
  six-Claude-read rule: **6 of 6** (threshold 5). Both decisions agree.
- MR(TT-04) = **0** misreadings in 8 reads; MR(T2) = **4** (M1 causal start in reads 2, 3, 6, 8; M5 object misdirection in reads 3 and 8).
- Copeland over the 45-pair matrix summed over 8 reads: TT-04 **+70** (first place in every read: +9 in reads 1-7, the maximum, +7 in read 8);
  next TT-07 +44, TT-05 +16, TT-03 +7, TT-06 +4, T2 -12, TT-02 -14, TT-08 -30, TT-10 -33, TT-09 -52.
- Rule 1 is satisfied by TT-04 alone, so rule 3's tie-break is not needed. TT-04 carries "Matched-Twin Audit", so the 2.7 fallback does not
  fire. TT-04 contains no "promise(d)", so no ANON-CHECK; it passes the terminology gate (no odds-shift, no causal start, no replication,
  no equivalence, no country or time-zone name). Rule 4 (W >= 2 per tail) holds with 4/4 and 4/4.
- Runner-up TT-07 ("Promised Shift, Realized Shift: ...") reached W = 6 of 8 (indeterminate zone; one T2 preference in read 1, one tie in
  read 4), MR = 0, Copeland +44. No other candidate reached the threshold: TT-03 5, TT-05 5, TT-08 5, TT-06 4, TT-02 3, TT-10 3, TT-09 2.
- The reasons given on the eight T2-vs-TT-04 pairs all name the same defect of T2: "start rule and step budget" read as the audited
  object or as unexplained jargon, while TT-04 "names the right object" (full quotes in the tally below).

Consequence under D-14 ("adopts the winner"): the paper's title becomes TT-04; the LaTeX change is one line and the author updates the
EasyChair title before the deadline (neither done here; this run edits nothing). Abstract, keywords and the registered texts are untouched.
The three added candidates (TT-08..TT-10) all lost to T2 or stayed below threshold; none of them enters the paper.

## 2. Candidate set (10; TT-08..TT-10 added under ruling (a), rationale in DESIGN_AMENDMENTS.md A1)

| id | title | words | M | Ph | W vs T2 (of 8) | MR | Copeland |
|---|---|---|---|---|---|---|---|
| TT-01 (T2, current) | Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking | 19 | M | - | - | 4 | -12 |
| TT-02 | Class-Weight Slippage: The Shift a Class Weight Promises and the Shift a Boosted Top-K Ranker Delivers | 16 | - | Ph | 3 | 0 | -14 |
| TT-03 | Class-Weight Slippage: A Matched-Twin Audit of Weighted Boosters in One-vs-Rest Top-K Ranking | 12 | M | Ph | 5 | 0 | +7 |
| **TT-04** | **Does a Class Weight Pay? A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking** | 16 | M | Ph | **8** | **0** | **+70** |
| TT-05 | Class-Weight Slippage: Does a Class Weight Pay in Boosted One-vs-Rest Top-K Ranking? | 12 | - | Ph | 5 | 1 | +16 |
| TT-06 | A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking | 11 | M | Ph | 4 | 0 | +4 |
| TT-07 | Promised Shift, Realized Shift: A Matched-Twin Audit of Class Weights in Boosted One-vs-Rest Top-K Ranking | 15 | M | Ph | 6 | 0 | +44 |
| TT-08 (new) | Keep the Class Weight or Its Matched Twin? Class-Weight Slippage in Boosted Top-K Ranking | 14 | twin, no audit | Ph | 5 | 1 | -30 |
| TT-09 (new) | The Realized Shift of a Class Weight: A Matched-Twin Audit of Boosted Top-K Rankers | 14 | M | phrase | 2 | 0 | -52 |
| TT-10 (new) | Class-Weight Slippage and Its Ranking Consequence: A Matched-Twin Audit in Boosted Top-K Ranking | 13 | M | Ph | 3 | 0 | -33 |

(Word counts here count hyphenated compounds as one word; the design's table counted them differently, which changes nothing.)

Why the additions lost (from the weakness sentences and pair reasons): TT-08's "matched twin" is opaque before the abstract and its
either/or question reads as promising a single verdict (one M4 code); TT-09's "realized shift" has no reference point in the title and
drops the coined term; TT-10's "ranking consequence" is judged vague; all three lose points for dropping "one-vs-rest" (several readers:
LTR bidders would expect list-wise rankers). Hypothesis A1 (the coined name costs clarity) is refuted: the titles naming
"class-weight slippage" scored higher on clarity than TT-09.

## 3. Readers, Codex status, blinding

- Reads 1-2 opus persona A (tails A, B), reads 3-4 sonnet persona A (A, B), reads 5-6 opus persona B (A, B), reads 7-8 Codex persona A (A, B).
- **Codex ran** (reviewer C): ping at 18:01 returned "PONG" (exit 0); reads 7 and 8 via `codex exec` (model gpt-5.6-sol, reasoning effort
  high, sandbox read-only, prompt on stdin, output via -o), exit 0 both, 20,273 and 20,643 tokens, valid JSON at the first attempt
  (`codex_read7_out.md`, `codex_read8_out.md`, copied unchanged to `read7.json`, `read8.json`). Codex received only the reader prompt
  with its packet: the ten titles under neutral letters, abstract opening S + the HYPOTHETICAL tail, the three contributions and the
  pair list. No path, author name, history or sealed content was sent. `~/.codex/` was not touched.
- Each Claude read was a fresh subagent instructed to read exactly its own `prompt_readN.txt` and answer with the JSON only; every one
  used exactly two tool calls (one Read, one hand-back). Readers never saw the key, each other, the previous rounds or the paper.
- The coder (sonnet, fresh context) received `coder_prompt.txt`: 80 expectation texts keyed by (read_id, label) only, no titles.
- The running agent (Fable) built the key by script and did not open it until `tally.py` had validated all eight reader files and
  `coder.json`; it did see the reader JSONs (labels only) while saving them, which the design allows.
- Secondary ratings (means over 8 reads; noise floor 0.4): TT-04 clarity 4.50 / significance 4.00 / representativeness 4.75 / bid 2.38
  versus T2 3.50 / 3.62 / 3.25 / 1.75. All four gaps exceed the floor, in the same direction as the primary result; the "overall"
  axis barely moves with any title (0.12-0.88), as every reader noted (the abstract, not the title, sets it).

## 4. Deviations from title_test_design.md, each with its reason

1. Candidate set 7 -> 10 (TT-08..TT-10): the author's ruling (a) of 2026-09-26 evening; recorded before running (A1).
2. Reads 6 -> 8 (Codex reviewer C added, two reads): the author's ruling (b); winner threshold generalised to W >= n-1 (7 of 8), the
   indeterminate zone to n-2; the six-Claude-read decision under the original rule is also printed and agrees (A3, A4).
3. Pairs per read 21 -> 45 and labels {K,M,N,P,R,S,W} -> {J,K,L,M,N,P,R,S,V,W}: consequence of 1; shuffle procedure and seeds unchanged (A2).
4. Reader prompt says "TEN candidate titles" instead of "SEVEN"; otherwise verbatim from design 3.1.
5. Working folder is this scratchpad folder, not `C:/dev/capsel_run_2026-09-24/title_2026-09-27/`: the caller's write boundary.
6. Opening S is 107 words (design: 105) because the out/10:31 amendment adds two words; totals 224 / 237 words, within 250.
   The contributions keep their markdown bold markers from out/09 (verbatim copy).
7. The ping to Codex used reasoning effort "low" (a one-word reply); the two reads used "high" as recorded in memory.
8. Reads 5 and 6 were launched about three minutes after reads 1-4 (a concurrent-subagent limit rejected the first launch); reads are
   independent contexts, so this changes nothing.
9. `read5.json` carries one extra empty key ("model_note": "") on one rating, returned by the reader; the schema fields are all valid,
   the validator ignores extra keys, and the file was saved as returned.
10. The design listed candidates' word counts with a different counting convention; the gate (<= 14 words for TT-08..TT-10) was
    applied with hyphenated compounds counted as one word, the convention used for the corpus statistics.

## 5. What the author must do (no edit was made here)

- Confirm the adoption of TT-04 (D-14 says the winner is adopted) and update the EasyChair title before the 10-06 deadline; the LaTeX
  `\title{}` line follows in the Stage 2 draft. Abstract, keywords and every registered text stay as frozen.

---

# Appendix: tally_out.md (verbatim, written by tally.py)

# Tally (written by tally.py)

Valid reads: [1, 2, 3, 4, 5, 6, 7, 8] (n = 8). Tails: read1=A/opus/persona A, read2=B/opus/persona A, read3=A/sonnet/persona A, read4=B/sonnet/persona A, read5=A/opus/persona B, read6=B/opus/persona B, read7=A/codex/persona A, read8=B/codex/persona A

## Candidates

- TT-01: Does a Class Weight Pay? A Matched-Twin Audit of Start Rule and Step Budget in Boosted One-vs-Rest Top-K Ranking
- TT-02: Class-Weight Slippage: The Shift a Class Weight Promises and the Shift a Boosted Top-K Ranker Delivers
- TT-03: Class-Weight Slippage: A Matched-Twin Audit of Weighted Boosters in One-vs-Rest Top-K Ranking
- TT-04: Does a Class Weight Pay? A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking
- TT-05: Class-Weight Slippage: Does a Class Weight Pay in Boosted One-vs-Rest Top-K Ranking?
- TT-06: A Matched-Twin Audit of Class-Weight Slippage in Boosted One-vs-Rest Top-K Ranking
- TT-07: Promised Shift, Realized Shift: A Matched-Twin Audit of Class Weights in Boosted One-vs-Rest Top-K Ranking
- TT-08: Keep the Class Weight or Its Matched Twin? Class-Weight Slippage in Boosted Top-K Ranking
- TT-09: The Realized Shift of a Class Weight: A Matched-Twin Audit of Boosted Top-K Rankers
- TT-10: Class-Weight Slippage and Its Ranking Consequence: A Matched-Twin Audit in Boosted Top-K Ranking

### Decision over all valid reads (n = 8, winner threshold W >= 7, indeterminate W = 6)

| cand | W vs T2 | W tail A | W tail B | MR | MR(T2) | Copeland | rule-1? |
|---|---|---|---|---|---|---|---|
| TT-01 (T2) | - | - | - | 4 | - | -12 | - |
| TT-02 | 3 | 1 | 2 | 0 | 4 | -14 | no |
| TT-03 | 5 | 2 | 3 | 0 | 4 | 7 | no |
| TT-04 | 8 | 4 | 4 | 0 | 4 | 70 | yes |
| TT-05 | 5 | 1 | 4 | 1 | 4 | 16 | no |
| TT-06 | 4 | 2 | 2 | 0 | 4 | 4 | no |
| TT-07 | 6 | 3 | 3 | 0 | 4 | 44 | indeterminate (W = n-2) |
| TT-08 | 5 | 1 | 4 | 1 | 4 | -30 | no |
| TT-09 | 2 | 1 | 1 | 0 | 4 | -52 | no |
| TT-10 | 3 | 1 | 2 | 0 | 4 | -33 | no |

**Result: winner TT-04.** 2.6 rule 1 satisfied by ['TT-04']; rule 3 tie-break by Copeland/method-name/length picks TT-04.

### Decision over the six Claude reads only (original design 2.6) (n = 6, winner threshold W >= 5, indeterminate W = 4)

| cand | W vs T2 | W tail A | W tail B | MR | MR(T2) | Copeland | rule-1? |
|---|---|---|---|---|---|---|---|
| TT-01 (T2) | - | - | - | 3 | - | -4 | - |
| TT-02 | 2 | 1 | 1 | 0 | 3 | -12 | no |
| TT-03 | 3 | 1 | 2 | 0 | 3 | 1 | no |
| TT-04 | 6 | 3 | 3 | 0 | 3 | 54 | yes |
| TT-05 | 4 | 1 | 3 | 1 | 3 | 20 | indeterminate (W = n-2) |
| TT-06 | 2 | 1 | 1 | 0 | 3 | -4 | no |
| TT-07 | 4 | 2 | 2 | 0 | 3 | 28 | indeterminate (W = n-2) |
| TT-08 | 4 | 1 | 3 | 1 | 3 | -14 | indeterminate (W = n-2) |
| TT-09 | 1 | 1 | 0 | 0 | 3 | -42 | no |
| TT-10 | 2 | 1 | 1 | 0 | 3 | -27 | no |

**Result: winner TT-04.** 2.6 rule 1 satisfied by ['TT-04']; rule 3 tie-break by Copeland/method-name/length picks TT-04.

Agreement of the two decisions: yes

## Pairwise win matrix per read (row beats column: W / L / T; '.' = self)

### read1 (tail A, opus, persona A); Copeland per candidate: TT-01=+7, TT-02=-7, TT-03=-1, TT-04=+9, TT-05=+3, TT-06=-5, TT-07=+5, TT-08=-9, TT-09=+1, TT-10=-3

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | W | W | L | W | W | W | W | W | W |
| TT-02 | L | . | L | L | L | L | L | W | L | L |
| TT-03 | L | W | . | L | L | W | L | W | L | W |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | L | W | W | L | . | W | L | W | W | W |
| TT-06 | L | W | L | L | L | . | L | W | L | L |
| TT-07 | L | W | W | L | W | W | . | W | W | W |
| TT-08 | L | L | L | L | L | L | L | . | L | L |
| TT-09 | L | W | W | L | L | W | L | W | . | W |
| TT-10 | L | W | L | L | L | W | L | W | L | . |

### read2 (tail B, opus, persona A); Copeland per candidate: TT-01=-7, TT-02=+3, TT-03=-1, TT-04=+9, TT-05=+5, TT-06=-3, TT-07=+7, TT-08=+1, TT-09=-9, TT-10=-5

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | L | L | L | L | L | L | L | W | L |
| TT-02 | W | . | W | L | L | W | L | W | W | W |
| TT-03 | W | L | . | L | L | W | L | L | W | W |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | W | W | W | L | . | W | L | W | W | W |
| TT-06 | W | L | L | L | L | . | L | L | W | W |
| TT-07 | W | W | W | L | W | W | . | W | W | W |
| TT-08 | W | L | W | L | L | W | L | . | W | W |
| TT-09 | L | L | L | L | L | L | L | L | . | L |
| TT-10 | W | L | L | L | L | L | L | L | W | . |

### read3 (tail A, sonnet, persona A); Copeland per candidate: TT-01=-9, TT-02=+3, TT-03=-2, TT-04=+9, TT-05=+7, TT-06=+5, TT-07=+1, TT-08=-5, TT-09=-7, TT-10=-2

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | L | L | L | L | L | L | L | L | L |
| TT-02 | W | . | W | L | L | L | W | W | W | W |
| TT-03 | W | L | . | L | L | L | L | W | W | T |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | W | W | W | L | . | W | W | W | W | W |
| TT-06 | W | W | W | L | L | . | W | W | W | W |
| TT-07 | W | L | W | L | L | L | . | W | W | W |
| TT-08 | W | L | L | L | L | L | L | . | W | L |
| TT-09 | W | L | L | L | L | L | L | L | . | L |
| TT-10 | W | L | T | L | L | L | L | W | W | . |

### read4 (tail B, sonnet, persona A); Copeland per candidate: TT-01=+1, TT-02=-5, TT-03=-3, TT-04=+9, TT-05=+7, TT-06=+1, TT-07=+1, TT-08=+5, TT-09=-9, TT-10=-7

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | W | W | L | L | T | T | L | W | W |
| TT-02 | L | . | L | L | L | L | L | L | W | W |
| TT-03 | L | W | . | L | L | L | L | L | W | W |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | W | W | W | L | . | W | W | W | W | W |
| TT-06 | T | W | W | L | L | . | T | L | W | W |
| TT-07 | T | W | W | L | L | T | . | L | W | W |
| TT-08 | W | W | W | L | L | W | W | . | W | W |
| TT-09 | L | L | L | L | L | L | L | L | . | L |
| TT-10 | L | L | L | L | L | L | L | L | W | . |

### read5 (tail A, opus, persona B); Copeland per candidate: TT-01=+5, TT-02=-1, TT-03=+3, TT-04=+9, TT-05=-5, TT-06=+1, TT-07=+7, TT-08=-7, TT-09=-9, TT-10=-3

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | W | W | L | W | W | L | W | W | W |
| TT-02 | L | . | L | L | W | L | L | W | W | W |
| TT-03 | L | W | . | L | W | W | L | W | W | W |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | L | L | L | L | . | L | L | W | W | L |
| TT-06 | L | W | L | L | W | . | L | W | W | W |
| TT-07 | W | W | W | L | W | W | . | W | W | W |
| TT-08 | L | L | L | L | L | L | L | . | W | L |
| TT-09 | L | L | L | L | L | L | L | L | . | L |
| TT-10 | L | L | L | L | W | L | L | W | W | . |

### read6 (tail B, opus, persona B); Copeland per candidate: TT-01=-1, TT-02=-5, TT-03=+5, TT-04=+9, TT-05=+3, TT-06=-3, TT-07=+7, TT-08=+1, TT-09=-9, TT-10=-7

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | W | L | L | L | W | L | L | W | W |
| TT-02 | L | . | L | L | L | L | L | L | W | W |
| TT-03 | W | W | . | L | W | W | L | W | W | W |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | W | W | L | L | . | W | L | W | W | W |
| TT-06 | L | W | L | L | L | . | L | L | W | W |
| TT-07 | W | W | W | L | W | W | . | W | W | W |
| TT-08 | W | W | L | L | L | W | L | . | W | W |
| TT-09 | L | L | L | L | L | L | L | L | . | L |
| TT-10 | L | L | L | L | L | L | L | L | W | . |

### read7 (tail A, codex, persona A); Copeland per candidate: TT-01=+1, TT-02=-3, TT-03=+1, TT-04=+9, TT-05=+1, TT-06=+5, TT-07=+7, TT-08=-9, TT-09=-7, TT-10=-5

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | W | L | L | W | L | L | W | W | W |
| TT-02 | L | . | L | L | L | L | L | W | W | W |
| TT-03 | W | W | . | L | L | L | L | W | W | W |
| TT-04 | W | W | W | . | W | W | W | W | W | W |
| TT-05 | L | W | W | L | . | L | L | W | W | W |
| TT-06 | W | W | W | L | W | . | L | W | W | W |
| TT-07 | W | W | W | L | W | W | . | W | W | W |
| TT-08 | L | L | L | L | L | L | L | . | L | L |
| TT-09 | L | L | L | L | L | L | L | W | . | L |
| TT-10 | L | L | L | L | L | L | L | W | W | . |

### read8 (tail B, codex, persona A); Copeland per candidate: TT-01=-9, TT-02=+1, TT-03=+5, TT-04=+7, TT-05=-5, TT-06=+3, TT-07=+9, TT-08=-7, TT-09=-3, TT-10=-1

| | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| TT-01 | . | L | L | L | L | L | L | L | L | L |
| TT-02 | W | . | L | L | W | L | L | W | W | W |
| TT-03 | W | W | . | L | W | W | L | W | W | W |
| TT-04 | W | W | W | . | W | W | L | W | W | W |
| TT-05 | W | L | L | L | . | L | L | W | L | L |
| TT-06 | W | W | L | L | W | . | L | W | W | W |
| TT-07 | W | W | W | W | W | W | . | W | W | W |
| TT-08 | W | L | L | L | L | L | L | . | L | L |
| TT-09 | W | L | L | L | W | L | L | W | . | L |
| TT-10 | W | L | L | L | W | L | L | W | W | . |

## Copeland totals (sum over reads)

| cand | r1 | r2 | r3 | r4 | r5 | r6 | r7 | r8 | total |
|---|---|---|---|---|---|---|---|---|---|
| TT-04 | +9 | +9 | +9 | +9 | +9 | +9 | +9 | +7 | +70 |
| TT-07 | +5 | +7 | +1 | +1 | +7 | +7 | +7 | +9 | +44 |
| TT-05 | +3 | +5 | +7 | +7 | -5 | +3 | +1 | -5 | +16 |
| TT-03 | -1 | -1 | -2 | -3 | +3 | +5 | +1 | +5 | +7 |
| TT-06 | -5 | -3 | +5 | +1 | +1 | -3 | +5 | +3 | +4 |
| TT-01 | +7 | -7 | -9 | +1 | +5 | -1 | +1 | -9 | -12 |
| TT-02 | -7 | +3 | +3 | -5 | -1 | -5 | -3 | +1 | -14 |
| TT-08 | -9 | +1 | -5 | +5 | -7 | +1 | -9 | -7 | -30 |
| TT-10 | -3 | -5 | -2 | -7 | -3 | -7 | -5 | -1 | -33 |
| TT-09 | +1 | -9 | -7 | -9 | -9 | -9 | -7 | -3 | -52 |

## Misreadings per candidate (coder codes; a read counts once)

- TT-01: MR = 4; read2 ['M1'] 'attributing the outcome to how boosting is initialized'; read3 ['M1', 'M5'] 'start rule and step budget to be the central variables'; read6 ['M1'] 'initialization rule and number of boosting steps determine the answer'; read8 ['M1', 'M5'] 'isolate these two training choices'
- TT-02: MR = 0
- TT-03: MR = 0
- TT-04: MR = 0
- TT-05: MR = 1; read2 ['M4'] 'likely concludes that the weight often does not pay'
- TT-06: MR = 0
- TT-07: MR = 0
- TT-08: MR = 1; read2 ['M4'] 'shows that it often makes the twin the better choice'
- TT-09: MR = 0
- TT-10: MR = 0

## Secondary: rating means (per read values in brackets; differences < 0.4 on the 1-5 axes are inside noise)

| cand | clarity | significance | representativeness | overall | would_open | bid |
|---|---|---|---|---|---|---|
| TT-01 | 3.50 [3 2 3 4 3 3 5 5] | 3.62 [4 3 3 4 3 4 5 3] | 3.25 [4 3 2 4 4 3 4 2] | 0.50 [0 0 0 1 0 1 2 0] | 1.00 [1 1 1 1 1 1 1 1] | 1.75 [2 1 1 2 2 2 3 1] |
| TT-02 | 4.25 [4 5 4 4 4 4 5 4] | 3.38 [3 3 4 3 3 3 4 4] | 3.62 [3 3 4 4 3 4 4 4] | 0.38 [0 0 1 0 0 0 1 1] | 1.00 [1 1 1 1 1 1 1 1] | 1.50 [1 2 2 1 1 1 2 2] |
| TT-03 | 4.00 [3 4 4 4 4 4 4 5] | 2.88 [2 3 3 3 2 3 4 3] | 4.25 [4 4 4 4 4 5 4 5] | 0.62 [0 0 1 1 0 1 1 1] | 0.88 [0 1 1 1 1 1 1 1] | 1.50 [1 1 2 1 1 2 2 2] |
| TT-04 | 4.50 [4 4 5 5 4 4 5 5] | 4.00 [3 4 4 5 3 4 5 4] | 4.75 [5 5 5 5 4 4 5 5] | 0.88 [0 0 1 2 0 1 2 1] | 1.00 [1 1 1 1 1 1 1 1] | 2.38 [2 2 3 3 2 2 3 2] |
| TT-05 | 3.75 [3 3 5 4 3 4 4 4] | 3.88 [3 4 4 4 3 4 5 4] | 4.12 [4 4 5 5 3 4 4 4] | 0.88 [0 0 1 2 0 1 2 1] | 1.00 [1 1 1 1 1 1 1 1] | 2.12 [2 2 3 2 1 2 3 2] |
| TT-06 | 4.12 [3 4 5 4 4 4 4 5] | 2.75 [2 2 3 3 2 3 4 3] | 4.50 [4 4 5 5 4 4 5 5] | 0.62 [0 0 1 1 0 0 2 1] | 0.88 [0 1 1 1 1 1 1 1] | 1.50 [1 1 2 1 1 1 3 2] |
| TT-07 | 4.25 [4 4 4 4 4 4 5 5] | 3.50 [3 3 4 3 3 4 4 4] | 4.38 [4 4 4 5 4 4 5 5] | 0.75 [0 0 1 1 0 1 2 1] | 1.00 [1 1 1 1 1 1 1 1] | 2.12 [2 2 2 1 2 2 3 3] |
| TT-08 | 3.25 [2 3 4 4 3 4 3 3] | 3.75 [3 3 4 5 3 4 4 4] | 3.75 [4 4 4 4 3 4 3 4] | 0.38 [-1 0 0 1 0 1 1 1] | 0.88 [0 1 1 1 1 1 1 1] | 1.75 [1 2 2 2 1 2 2 2] |
| TT-09 | 3.50 [4 3 4 3 3 3 4 4] | 2.62 [3 2 3 2 2 3 3 3] | 3.25 [4 3 3 3 3 3 3 4] | 0.12 [0 0 0 0 -1 0 1 1] | 0.50 [1 0 1 0 0 0 1 1] | 1.00 [1 1 1 1 0 1 1 2] |
| TT-10 | 3.38 [3 3 4 3 3 3 4 4] | 3.25 [3 3 3 3 3 3 4 4] | 4.00 [4 4 4 4 4 4 4 4] | 0.38 [0 0 1 0 0 0 1 1] | 1.00 [1 1 1 1 1 1 1 1] | 1.38 [1 1 2 1 1 1 2 2] |

## Reasons given on every pair involving T2

- read1 (tail A) T2 vs TT-08: T2 -- R states the question clearly and points to the conditions that decide it.
- read1 (tail A) T2 vs TT-04: TT-04 -- P is clearer without the start-rule jargon, though R hints at the key condition.
- read1 (tail A) T2 vs TT-06: T2 -- R gives a stake and the conditions that matter, while K only describes.
- read1 (tail A) T2 vs TT-09: T2 -- R signals both the decision and the conditions under which it flips.
- read1 (tail A) T2 vs TT-05: T2 -- R adds the method and the conditions behind the answer.
- read1 (tail A) T2 vs TT-02: T2 -- R covers the decision and its conditions, while V covers only the definition.
- read1 (tail A) T2 vs TT-10: T2 -- R poses the question and hints at the start dependence.
- read1 (tail A) T2 vs TT-07: T2 -- R signals the keep-weight question and what decides it.
- read1 (tail A) T2 vs TT-03: T2 -- R gives a question and conditions instead of a bare coined term.
- read2 (tail B) T2 vs TT-09: T2 -- S at least states the practical stake and the one-vs-rest scope, which V leaves out.
- read2 (tail B) T2 vs TT-02: TT-02 -- R defines its concept in plain words, while S relies on internal terms a bidder cannot parse.
- read2 (tail B) T2 vs TT-05: TT-05 -- L asks the same question but names the right object (slippage) instead of optimizer settings.
- read2 (tail B) T2 vs TT-10: TT-10 -- K names the central quantity, while S makes the start rule and step budget look like the object of the audit.
- read2 (tail B) T2 vs TT-03: TT-03 -- M names the right object, while S foregrounds internal optimizer terms.
- read2 (tail B) T2 vs TT-08: TT-08 -- J names slippage and the decision, while S names optimizer internals.
- read2 (tail B) T2 vs TT-04: TT-04 -- P keeps S's hook but names the right object.
- read2 (tail B) T2 vs TT-06: TT-06 -- N names the correct object, while S misdirects toward optimizer settings.
- read2 (tail B) T2 vs TT-07: TT-07 -- W is clear and names the right object, while S uses internal terms.
- read3 (tail A) T2 vs TT-08: TT-08 -- V accurately signals a keep/drop decision, whereas L misnames the audited object as start rule/step budget.
- read3 (tail A) T2 vs TT-03: TT-03 -- N accurately signals the audited phenomenon (slippage), while L misdirects to start rule/step budget.
- read3 (tail A) T2 vs TT-10: TT-10 -- P stays on the actual audited phenomenon; L points to the wrong object.
- read3 (tail A) T2 vs TT-02: TT-02 -- W stays on the actual mechanism; L misdirects to start rule/step budget.
- read3 (tail A) T2 vs TT-07: TT-07 -- M stays on the real mechanism (promised vs. realized shift); L misdirects to start rule/step budget.
- read3 (tail A) T2 vs TT-05: TT-05 -- R asks the pay-question about the right object (slippage); L asks it about the wrong object (start rule/step budget).
- read3 (tail A) T2 vs TT-06: TT-06 -- K accurately names what is audited; L misdirects toward start rule/step budget.
- read3 (tail A) T2 vs TT-09: TT-09 -- S is vague but does not actively misdirect toward the wrong audited object the way L does.
- read3 (tail A) T2 vs TT-04: TT-04 -- J is precise and complete; L misdirects to start rule/step budget instead of the keep-weight decision actually audited.
- read4 (tail B) T2 vs TT-06: tie -- N trades the defined term 'slippage' for the start-rule/step-budget mechanism, while W keeps the term but drops the mechanism; net informativeness is comparable.
- read4 (tail B) T2 vs TT-08: TT-08 -- P's decision framing ('keep or twin') is more immediately actionable for bidding than N's mechanism-first framing, though N is slightly more nuanced.
- read4 (tail B) T2 vs TT-02: T2 -- N names the precise setting and the mechanism (start/budget) driving the result, which R leaves unspecified.
- read4 (tail B) T2 vs TT-07: tie -- V's promise/reality framing and N's start-rule/step-budget framing are complementary but roughly equally informative substitutes for the missing term 'slippage'.
- read4 (tail B) T2 vs TT-05: TT-05 -- M's term-plus-question combination is at least as informative as N's mechanism framing, and keeps the paper's own vocabulary.
- read4 (tail B) T2 vs TT-04: TT-04 -- L covers the term, method, and setting that N replaces with mechanism detail, while keeping the same decision question.
- read4 (tail B) T2 vs TT-09: T2 -- N names the precise setting and mechanism; K's 'shift' and 'boosted top-K rankers' are comparatively generic.
- read4 (tail B) T2 vs TT-10: T2 -- N's pay question and precise setting outweigh S's vaguer 'ranking consequence' phrasing.
- read4 (tail B) T2 vs TT-03: T2 -- N's pay question and start/budget mechanism are more informative for bidding than J's purely descriptive setup.
- read5 (tail A) T2 vs TT-04: TT-04 -- N keeps the central slippage quantity, while K is longer and leans on unexplained start-rule jargon.
- read5 (tail A) T2 vs TT-07: TT-07 -- M is shorter and its promised/realized contrast explains itself, while K is overloaded.
- read5 (tail A) T2 vs TT-03: T2 -- K signals the start and step budget that decide the verdict.
- read5 (tail A) T2 vs TT-08: T2 -- K names the mechanism and the method, while S's question is opaque.
- read5 (tail A) T2 vs TT-02: T2 -- K conveys the decision and its mechanism, while P is only a definition.
- read5 (tail A) T2 vs TT-10: T2 -- K points to the start dependence that is the headline, while W's consequence is vague.
- read5 (tail A) T2 vs TT-09: T2 -- K conveys the decision and mechanism, while R under-claims.
- read5 (tail A) T2 vs TT-05: T2 -- K adds the method and the mechanism that decides the answer.
- read5 (tail A) T2 vs TT-06: T2 -- K carries the payoff question and the start dependence that J lacks.
- read6 (tail B) T2 vs TT-10: T2 -- K signals the conditions that drive the results, whereas R's 'ranking consequence' is vague.
- read6 (tail B) T2 vs TT-04: TT-04 -- P audits the right object, the class weight's slippage, while K misnames it with jargon.
- read6 (tail B) T2 vs TT-03: TT-03 -- W names the right audited object without undefined jargon.
- read6 (tail B) T2 vs TT-06: T2 -- K signals the question and the conditions that determine the answer.
- read6 (tail B) T2 vs TT-09: T2 -- K keeps the one-vs-rest setting and poses the question that the audit answers.
- read6 (tail B) T2 vs TT-08: TT-08 -- M's decision question is clearer and names slippage instead of the jargon 'start rule'.
- read6 (tail B) T2 vs TT-02: T2 -- K is closer to the abstract's findings and the decision, despite its jargon.
- read6 (tail B) T2 vs TT-05: TT-05 -- V keeps the slippage concept and avoids misnaming the audited object.
- read6 (tail B) T2 vs TT-07: TT-07 -- N states the core gap clearly without undefined jargon.
- read7 (tail A) T2 vs TT-09: T2 -- S exposes the practically important start-and-budget dependence that M hides.
- read7 (tail A) T2 vs TT-10: T2 -- S states the actionable question and the two mechanisms that determine its answer.
- read7 (tail A) T2 vs TT-02: T2 -- S better represents the start-and-step-budget explanation and the keep-weight decision.
- read7 (tail A) T2 vs TT-08: T2 -- S states a coherent intervention question and identifies the moderators examined.
- read7 (tail A) T2 vs TT-03: TT-03 -- L foregrounds the paper's central coined quantity while still stating the matched audit and ranking setting.
- read7 (tail A) T2 vs TT-07: TT-07 -- K better unifies the novel phenomenon, matched-twin method, and complete ranking setting.
- read7 (tail A) T2 vs TT-04: TT-04 -- P covers the practical question, novel quantity, matched comparison, and full task setting together.
- read7 (tail A) T2 vs TT-06: TT-06 -- N better represents the paper's central construct and matched-twin methodology.
- read7 (tail A) T2 vs TT-05: T2 -- S identifies the matched-twin design and the start-and-budget factors behind the verdict.
- read8 (tail B) T2 vs TT-04: TT-04 -- K names the central slippage audit, whereas L incorrectly foregrounds two explanatory training factors.
- read8 (tail B) T2 vs TT-09: TT-09 -- W centers the realized class-weight effect rather than miscasting start rule and budget as the paper's main objects.
- read8 (tail B) T2 vs TT-07: TT-07 -- J captures the paper's primary promised-versus-realized comparison instead of secondary causal factors.
- read8 (tail B) T2 vs TT-10: TT-10 -- V centers class-weight slippage and its ranking relevance, while L over-centers explanatory design variables.
- read8 (tail B) T2 vs TT-03: TT-03 -- P accurately centers the defined phenomenon and audit rather than two subordinate mechanisms.
- read8 (tail B) T2 vs TT-06: TT-06 -- S represents the paper's main object and experimental design much more faithfully.
- read8 (tail B) T2 vs TT-05: TT-05 -- N at least centers class-weight slippage and the keep-weight question, whereas L misstates the emphasis.
- read8 (tail B) T2 vs TT-08: TT-08 -- R at least centers the actual keep-weight decision and class-weight slippage.
- read8 (tail B) T2 vs TT-02: TT-02 -- M accurately foregrounds the paper's defining promised-versus-delivered shift.

## Weakness sentences per candidate

### TT-01
- read1: 'Start rule' and 'step budget' are unexplained jargon at bidding, and 'audit of start rule' misnames the object, which is the class weight.
- read2: 'Start Rule' and 'Step Budget' are internal terms nobody outside the paper knows, and they make the optimizer settings look like the thing being audited when the audit is of the class weight; the defined slippage quantity is also left out.
- read3: Names 'Start Rule and Step Budget' as the audited object, but the registered audit (Contribution 3) is of the keep-weight decision, not of the start rule or step budget themselves — this misdirects bidders.
- read4: Omits the paper's central defined term 'class-weight slippage,' so it may not visually connect to the paper's own vocabulary when scanning.
- read5: It is very long, 'start rule' and 'step budget' are unexplained jargon, and it leaves out slippage, the paper's central defined quantity.
- read6: It names the start rule and step budget as the audited objects instead of the class weight, uses undefined jargon ('start rule'), and loses the slippage concept.
- read7: It omits class-weight slippage and can make the work look like a conventional initialization-and-budget ablation.
- read8: It mis-centers start rule and step budget as the audited objects while omitting the paper's defining object, class-weight slippage.

### TT-02
- read1: It is long and says nothing about the audit or the keep-weight verdict, so it reads as a definitional measurement note.
- read2: It defines the concept well but leaves out the audit, the keep-weight decision and the one-vs-rest scope, so it reads as a purely diagnostic paper.
- read3: Vivid promise/deliver framing omits 'one-vs-rest' and the practical pay-question, and runs a bit long.
- read4: Explains the concept well but omits the matched-twin method, the one-vs-rest setting, and any hint of the keep-weight finding.
- read5: It reads as a pure definition or diagnostic and leaves out the matched-twin audit and the keep-weight decision that the abstract builds toward.
- read6: Long and purely descriptive, it under-claims the registered keep-weight audit and the step-budget bound and omits the one-vs-rest setting.
- read7: It omits the matched-twin registered audit and underrepresents the paper's practical keep-weight evaluation.
- read8: The title explains the phenomenon but omits the matched-twin design and the one-vs-rest scope needed to judge how it is measured.

### TT-03
- read1: The coined term 'slippage' is undefined at bidding and the title gives no hint of a finding or a stake.
- read2: It starts with an undefined coined term and gives no sign of the result or the practical stake (whether to keep the weight).
- read3: 'Weighted Boosters' largely restates 'Class-Weight' without adding information, and still hides the start-dependence of the result.
- read4: 'Weighted Boosters' partly restates 'Class Weight' already named, and the title gives no hint of the paper's actual verdict.
- read5: It does not mention the keep-weight decision or any finding, so the payoff for IR readers stays hidden.
- read6: Accurate but flat: it signals no finding, question or reason the IR community should care.
- read7: The phrase "weighted boosters" makes the object sound broader than the specific class-weight intervention being audited.
- read8: The title accurately names the audit but does not advertise the consequential keep-weight decision or the theoretical bound.

### TT-04
- read1: It is long and redundant ('class weight' appears twice), and it hides the main finding that the answer depends on where the booster starts.
- read2: It is long and uses two jargon terms, and 'pay' does not say on which metric, while the step-budget bound goes unmentioned.
- read3: Slightly long for combining a question and a full method/task description, though nothing in it is inaccurate.
- read4: Slightly long, and does not flag that the start point (default vs. weighted-prior) is itself a major driver of the answer.
- read5: It is long and jargon-stacked, and it does not signal that the answer depends on where the booster starts.
- read6: The yes/no question suggests a single verdict while the abstract's answer depends on the start and the setting, and the title is long.
- read7: It does not expose the step-budget bound or initialization dependence that supplies much of the paper's explanatory value.
- read8: The informal phrase "Does a Class Weight Pay?" initially suggests only a performance comparison, although the subtitle largely resolves that ambiguity.

### TT-05
- read1: It pairs a coined term with a question but gives no sign of the matched-twin method or the start dependence behind the answer.
- read2: It does not say how the question is answered (no matched-twin or registered audit), so the colon followed by a question can read like a position paper.
- read3: Stacking a colon phrase and a question makes it slightly long, though the content is accurate.
- read4: Strong and concise, but omits explicit mention of the matched-twin methodology that gives the audit its rigor.
- read5: It names no method, and the bare question suggests one general answer when the abstract's answer depends on the start and the setting.
- read6: It hides the matched-twin comparison and gives no hint that the answer hinges on the start of boosting.
- read7: It does not advertise the matched-twin design or the formal start-and-step-budget explanation.
- read8: Without mentioning the matched twin, the title makes "slippage" and the basis for measuring it less concrete.

### TT-06
- read1: It is purely descriptive: it audits an undefined coined quantity and states no stake for IR.
- read2: It is purely descriptive, built around an undefined coined term, and promises no finding or decision, so it undersells the keep-weight result and the bound.
- read3: Accurate but generic phrasing gives no hint that the headline finding is contingent on where training starts.
- read4: Purely descriptive: accurate and precise, but gives no hint of the actionable keep-weight finding, so it may not stand out on a long list.
- read5: It states no finding or decision, so it reads as a narrow methods check with undefined jargon ('matched-twin', 'slippage').
- read6: It signals neither a question nor a result, so it reads as a narrow diagnostic with no stake.
- read7: The coined term "slippage" is not self-explanatory to a bidder who has not yet read the abstract.
- read8: It states the topic and method precisely but gives little indication of the decision-relevant result that would make the audit important.

### TT-07
- read1: It does not say what shifts (the scores) or hint at the keep-weight verdict, and 'promised' may read as rhetoric.
- read2: It hides both the keep-weight decision and the paper's own term for the gap, so the practical result and the named quantity cannot be seen at bidding.
- read3: Catchy promised/realized parallel omits the paper's own coined term 'slippage' and the decision question that motivates it.
- read4: Evocative but avoids the paper's own term 'slippage,' so a reader who knows the abstract's vocabulary may not immediately match it to this paper.
- read5: The 'promised shift' metaphor needs the abstract to decode, and neither the slippage term nor the keep-weight decision appears.
- read6: 'Promised shift' is not self-explanatory without ln w_j, and the keep-weight decision is not named.
- read7: It does not signal that the paper ultimately makes a start-dependent keep-weight decision.
- read8: The title communicates the phenomenon well but does not name the paper's coined term, class-weight slippage.

### TT-08
- read1: 'Matched twin' is opaque before the abstract has been read, so the question is hard to parse at bidding.
- read2: The opening question depends on 'matched twin', which the title never explains, so a bidder cannot tell that the twin is the same learner without the weight, and the one-vs-rest scope is missing.
- read3: The binary 'keep-this-or-that' framing implies a single winner, when the abstract's actual answer is 'it depends on the start'.
- read4: Frames the decision as a clean either/or, which risks overclaiming a stark verdict when the registered result is actually start-dependent and mixed.
- read5: The question depends on the undefined term 'matched twin', and the decision framing may promise more practical guidance than the single-run evidence supports.
- read6: It drops the one-vs-rest setting, so learning-to-rank reviewers may expect LambdaMART-style list rankers, and 'matched twin' is undefined at bidding.
- read7: The wording treats a matched twin as an alternative to a class weight, conflating a model comparison with a parameter choice.
- read8: Calling an unweighted learner the class weight's "matched twin" is conceptually awkward and makes the comparison harder to parse.

### TT-09
- read1: It leaves implicit what shifts (the scores) and gives no hint of the decision outcome or of the dependence on the start.
- read2: 'Realized shift' has nothing to be compared against in the title, so neither the gap being measured nor the keep-weight decision it informs is visible, and the one-vs-rest scope is dropped.
- read3: Omits the paper's own defined term 'slippage' and drops 'one-vs-rest', making the work harder to place and recognize.
- read4: Drops the paper's own defined term 'class-weight slippage' and the one-vs-rest setting, reading as a generic shift-measurement study with no signal of the keep-weight verdict.
- read5: It under-claims by leaving out the promised-versus-realized gap, the bound and the keep-weight audit, so the paper looks purely descriptive.
- read6: 'Boosted Top-K Rankers' without one-vs-rest misnames the object for an LTR audience, and it drops both the slippage term and the keep-weight decision.
- read7: It underplays the named slippage phenomenon, the start-and-budget mechanism, and the practical keep-weight decision.
- read8: By emphasizing only the realized shift, it underplays the slippage gap, ranking consequences, and keep-weight decision.

### TT-10
- read1: It drops one-vs-rest, 'ranking consequence' is vague, and the coined term stays undefined.
- read2: It starts with an undefined coined term followed by a vague 'ranking consequence', so a bidder has to open the abstract to find out what slips.
- read3: Drops 'one-vs-rest' and gives no signal that the real finding is start-dependent, not a fixed 'consequence'.
- read4: 'Ranking consequence' is vague about what the consequence actually is, and the title omits the one-vs-rest setting and the pay/keep verdict.
- read5: 'Ranking consequence' is vague, and dropping one-vs-rest hides the specific setting.
- read6: 'Ranking consequence' is vague, the one-vs-rest setting is missing, and the keep-weight decision is not signalled.
- read7: The vague singular phrase "ranking consequence" omits the more distinctive start, step-budget, and keep-weight findings.
- read8: The singular "ranking consequence" is vague and the title omits the one-vs-rest setting that makes the claimed shift operationally meaningful.

## Reader notes

- read1: All ten titles describe the same niche study and differ mainly in whether they pose the keep-weight question and whether they explain the coined term 'slippage'. Only R hints at the abstract's central conclusion (that the answer depends on the start), and it pays for that with jargon. The overall evaluation comes from the abstract, so the titles barely move 'overall'.
- read2: The titles that combine the practical question ('does a class weight pay') with the named quantity and the one-vs-rest scope represent the abstract best; titles that stay descriptive or lean on undefined internal terms (start rule, step budget, matched twin, ranking consequence) lose bidders. No title mentions that the answer depends on how boosting is started, which is the abstract's main finding. The overall score reflects the paper, not the title, so it is borderline for every title.
- read3: All ten titles describe the same matched-twin audit of class-weight slippage in boosted one-vs-rest top-K ranking; they mainly differ in whether they name the paper's own term 'slippage', retain 'one-vs-rest', and pose the practical 'does it pay' question that the abstract's contingent finding actually turns on. Title L is the clear outlier, pointing to start rule and step budget as the audited object when the registered factorial (Contribution 3) actually audits the keep-weight decision, which risks misleading bidders. J and R best combine precision (slippage, one-vs-rest) with the paper's real hook (the pay-question and its dependence on the start point).
- read4: Titles split into a decision-question family (L, M, N, P) that best signals the paper's practical significance, and a purely descriptive family (W, J, V, S, R, K) that is safe but less compelling on a bidding list. The paper's own defined term 'class-weight slippage' is a useful anchor, and titles omitting it (K, N, V) risk reading as a looser or different paper relative to the abstract. Only P risks mild overclaiming, implying a clean binary verdict where the registered result is actually start-dependent and mixed.
- read5: All ten titles describe the same narrow, jargon-heavy study, so bidding appeal differs less than clarity does. The strongest titles pair an understandable hook (the payoff question or promised/realized contrast) with the matched-twin method, and none signals the start dependence except K. My overall scores barely move with the title because the abstract, not the title, drives them.
- read6: The set varies mainly on three things: whether the one-vs-rest setting is named (without it, LTR bidders will expect list-wise rankers), whether the keep-weight decision is signalled, and whether a question hook is used. No title prepares the bidder for the abstract's central boundary condition, the start of boosting, except K, which misnames the audited object. Differences in expected overall scores are small; the title mainly affects who bids, not the verdict.
- read7: The strongest titles combine the new score-level construct with the matched-twin design and the practical keep-weight question. Titles centered only on realized shift understate the theorem and registered decision, while titles centered only on whether weighting pays conceal the paper's main explanatory contribution. The evidence described supports a positive but not unreserved evaluation because the weighted-prior comparison is especially narrow outside the singled-out Instacart cell.
- read8: The strongest titles combine the matched-twin design with either the coined slippage term or a plain-language promised-versus-realized contrast. The paper appears novel and carefully designed but specialized, so the abstract supports a weak-accept expectation rather than a stronger score.

## All expectation codes (coder.json, with the key applied)

- read1 J = TT-08: none ''
- read1 K = TT-06: none ''
- read1 L = TT-10: none ''
- read1 M = TT-05: none ''
- read1 N = TT-03: none ''
- read1 P = TT-04: none ''
- read1 R = TT-01: none ''
- read1 S = TT-09: none ''
- read1 V = TT-02: none ''
- read1 W = TT-07: none ''
- read2 J = TT-08: ['M4'] 'shows that it often makes the twin the better choice'
- read2 K = TT-10: none ''
- read2 L = TT-05: ['M4'] 'likely concludes that the weight often does not pay'
- read2 M = TT-03: none ''
- read2 N = TT-06: none ''
- read2 P = TT-04: none ''
- read2 R = TT-02: none ''
- read2 S = TT-01: ['M1'] 'attributing the outcome to how boosting is initialized'
- read2 V = TT-09: none ''
- read2 W = TT-07: none ''
- read3 J = TT-04: none ''
- read3 K = TT-06: none ''
- read3 L = TT-01: ['M1', 'M5'] 'start rule and step budget to be the central variables'
- read3 M = TT-07: none ''
- read3 N = TT-03: none ''
- read3 P = TT-10: none ''
- read3 R = TT-05: none ''
- read3 S = TT-09: none ''
- read3 V = TT-08: none ''
- read3 W = TT-02: none ''
- read4 J = TT-03: none ''
- read4 K = TT-09: none ''
- read4 L = TT-04: none ''
- read4 M = TT-05: none ''
- read4 N = TT-01: none ''
- read4 P = TT-08: none ''
- read4 R = TT-02: none ''
- read4 S = TT-10: none ''
- read4 V = TT-07: none ''
- read4 W = TT-06: none ''
- read5 J = TT-06: none ''
- read5 K = TT-01: none ''
- read5 L = TT-05: none ''
- read5 M = TT-07: none ''
- read5 N = TT-04: none ''
- read5 P = TT-02: none ''
- read5 R = TT-09: none ''
- read5 S = TT-08: none ''
- read5 V = TT-03: none ''
- read5 W = TT-10: none ''
- read6 J = TT-06: none ''
- read6 K = TT-01: ['M1'] 'initialization rule and number of boosting steps determine the answer'
- read6 L = TT-02: none ''
- read6 M = TT-08: none ''
- read6 N = TT-07: none ''
- read6 P = TT-04: none ''
- read6 R = TT-10: none ''
- read6 S = TT-09: none ''
- read6 V = TT-05: none ''
- read6 W = TT-03: none ''
- read7 J = TT-02: none ''
- read7 K = TT-07: none ''
- read7 L = TT-03: none ''
- read7 M = TT-09: none ''
- read7 N = TT-06: none ''
- read7 P = TT-04: none ''
- read7 R = TT-08: none ''
- read7 S = TT-01: none ''
- read7 V = TT-10: none ''
- read7 W = TT-05: none ''
- read8 J = TT-07: none ''
- read8 K = TT-04: none ''
- read8 L = TT-01: ['M1', 'M5'] 'isolate these two training choices'
- read8 M = TT-02: none ''
- read8 N = TT-05: none ''
- read8 P = TT-03: none ''
- read8 R = TT-08: none ''
- read8 S = TT-06: none ''
- read8 V = TT-10: none ''
- read8 W = TT-09: none ''
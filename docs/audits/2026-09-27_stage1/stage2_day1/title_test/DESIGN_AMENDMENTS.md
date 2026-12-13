# Amendments to title_test_design.md, fixed BEFORE any reader was called (2026-09-26 evening)

Authority: the author's rulings of 2026-09-26 evening (`docs/handoff_2026-09-26_stage2.md:32`): (a) the candidate set may go beyond
the combinations; (b) readers = opus x2 (prompt A), sonnet x2 (prompt A), opus x2 (prompt B), plus Codex as reviewer C.

## A1. Three added candidates (ruling (a)); each <= 14 words, gate regex of design 1.2 passed, no country/time-zone name

| id | title | words / chars | M | Ph | form | rationale (why it might beat every listed candidate) |
|---|---|---|---|---|---|---|
| TT-08 | Keep the Class Weight or Its Matched Twin? Class-Weight Slippage in Boosted Top-K Ranking | 14 / 89 | twin named, no "audit" | Ph | Q / decision first | The registered verdict is literally "keep the weight" or "keep the twin"; the question is the one a practitioner bids on, it makes the class weight (not the start rule) the object, it names the twin, and it is the shortest question form that carries both the decision and the phenomenon. No ANON-CHECK word. |
| TT-09 | The Realized Shift of a Class Weight: A Matched-Twin Audit of Boosted Top-K Rankers | 14 / 83 | M | realized-shift phrase, no coined name | S / phenomenon phrase first | Tests whether the coined name "slippage" costs clarity (M7 risk: statistical slippage tests) against the plain fixed term "realized shift"; keeps the method name; no "promise", so no ANON-CHECK; object = the class weight. |
| TT-10 | Class-Weight Slippage and Its Ranking Consequence: A Matched-Twin Audit in Boosted Top-K Ranking | 13 / 96 | M | Ph + "ranking consequence" | S / phenomenon first | The only candidate naming RQ3's fixed term "ranking consequence" (the paper's IR-facing payoff: MAP@7 and rare-label recall); phenomenon + consequence + method in 13 words; tests whether the consequence term buys significance for an IR audience. |

Gate: none matches `odds[- ]shift|decide|cause|caus|explain|replicat|equivalen|start rule decides|when weighted odds fail`; none contains
"promise"; no causal start phrasing; none says "replication" or "equivalence". "Boosted Top-K Ranking" without "One-vs-Rest" is a
deliberate shortening in TT-08..TT-10 (the abstract's first sentence supplies one-vs-rest); representativeness scoring may penalise it.

D-3 status of the ANON-CHECK flag (TT-02, TT-07): the author's D-3 ruling (17_DECISION_REQUESTS.md Part 6) keeps "promised shift"
as a fixed term of the paper with the fingerprint risk recorded (R-09). It does not speak to the title specifically. Rule fixed now:
TT-02/TT-07 are NOT disqualified by the gate; if either wins, the report flags that the author must confirm the word in the title
(a title is more visible than a body term) before the EasyChair update.

## A2. Pairwise design for the enlarged set

- 10 candidates, 45 unordered pairs per read (design: 7 / 21). Pairs involving T2 (TT-01): 9 per read (primary data).
- Neutral labels: 10 letters {J, K, L, M, N, P, R, S, V, W} (design's 7-letter set {K, M, N, P, R, S, W} extended by J, L, V;
  no A-G, no X/Y (used as placeholders in the prompt), no Q/U of round 2). The shuffle procedure of design 3.5 step 4 is
  unchanged (`random.Random(20260928 + i)`; labels sampled and assigned to TT ids in id order; order sampled; pairs shuffled,
  each flipped with p = 0.5).
- The reader prompt says "TEN candidate titles" instead of "SEVEN"; every other sentence is the design's 3.1 text.
- Cost per read: 10 expectations + 10 ratings + 45 pairs (about 6-8k output tokens); acceptable.

## A3. Reads (ruling (b))

| read | tail | model | persona | seed |
|---|---|---|---|---|
| 1 | A | opus | A | 20260929 |
| 2 | B | opus | A | 20260930 |
| 3 | A | sonnet | A | 20260931 |
| 4 | B | sonnet | A | 20260932 |
| 5 | A | opus | B | 20260933 |
| 6 | B | opus | B | 20260934 |
| 7 | A | Codex (reviewer C) | A | 20260935 |
| 8 | B | Codex (reviewer C) | A | 20260936 |

Codex ping (one-line prompt, 45-s timeout) answered PONG at 2026-09-26 (exit 0, model gpt-5.6-sol, 19,426 tokens), so reads 7-8 run.
Codex receives exactly the reader prompt of design 3.1 with its packet (titles, abstract opening S + HYPOTHETICAL tail, the
three contributions, the pair list): no paths, no author name, no history, no sealed content. If a Codex read fails
(non-zero exit, 401, invalid JSON after one retry with the same seed), it is dropped and recorded; the Claude-only six reads decide.

## A4. Decision rule with n valid reads (fixed now; design 2.6 was written for n = 6)

Let n = number of valid reads (8 if both Codex reads validate, 6 if neither, 7 if one). Rule 1 of design 2.6 becomes
**W(X) >= n - 1** (5 of 6, 6 of 7, 7 of 8: at most one read against, the same "one dissent" standard as the design;
binomial p under indifference 0.11 / 0.06 / 0.035). **W(X) = n - 2 is indeterminate** and keeps T2. Rule 4 (W >= 2 in each
tail) is unchanged. Rules 2, 3, 5, 6 and the fallback 2.7 are unchanged. For transparency the six-Claude-read decision under
the original rule is also printed; if the two disagree, the n-read decision governs (the author added Codex as a reader).
MR(X) <= MR(T2) is computed over the same n reads.

## A5. Files (design 2.9, folder changed by the caller's boundary)

Everything lives in this folder (`scratchpad/title_test/`): `make_packets.py`, `packet_read1..8.md`, `prompt_read1..8.txt`,
`TITLE3_KEY_do_not_give_to_readers.json`, `read1..8.json`, `coder_input.json`, `coder.json`, `tally.py`, `RESULT.md`.
The running agent (Fable) wrote the key by script and does not open it until all reader JSONs and coder.json validate.

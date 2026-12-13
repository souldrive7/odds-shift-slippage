import io, os
os.chdir(r"C:/dev/capsel_run_2026-09-24/fable_stage1")
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8').write(s)

add10 = """## 8. Independent reviewer C (Codex, GPT, high reasoning effort) — completed 2026-09-26 13:08
Blind review of the same four neutralized outlines with the same form (only the rubric and the outlines were sent; `agents/w3_16C_reviewer_codex/`). Result under the mixed outcome: P2 Diagnostic **0** > P1 Phenomenon **-1** > P3 Mechanism **-1** > P4 draft 13 **-2**. Ranking reasons: Diagnostic "most clearly aligns the registered factorial with the claimed practical output while keeping the score-level definition"; Phenomenon "the strongest phenomenon-led narrative, but it foregrounds the quantity with the weakest evidence tier and delays the registered result"; Mechanism "exceptionally careful about guaranteed vs observed, but gives too much prominence to an elementary mechanism"; draft 13 "conflates score-level slippage with metric-level consequences and overstates what the mostly non-same-start factorial can identify". Strongest shared reject reason: identical to U1 + U2 ("the central explanatory claim is not evaluated by the primary registered experiment ... the factorial measures keep/drop outcomes and confounds start with weight outside one Instacart cell").

Reading with the two Claude reviewers: three blind reviewers, three different first places (Mechanism, Mechanism, Diagnostic); rank sums Mechanism 5, Diagnostic 6, Phenomenon 7 (within noise); draft 13 unanimously last at -2; the shared reject reason is the same in all three. This supports the meta-review's finding that the spine matters less than the claim discipline and the bridge to the registered decision, and it does not change the recommendation. What H-prime should take from reviewer C: make the alignment between the registered factorial and the practical output explicit early (the N3 sentence, the bridge sentence and the confound paragraph already do this; add one sentence in the Introduction's P1.5 that names the practical output of the audit before the registered sentences). Reviewer C's "one change" for P4 is the score-level redefinition, which H-prime adopts.
"""
s = rd('out/10_RECOMMENDED_ARCHITECTURE.md')
i = s.index('## 8. Independent reviewer C (Codex)')
wr('out/10_RECOMMENDED_ARCHITECTURE.md', s[:i] + add10)

s = rd('out/00_EXECUTIVE_SUMMARY.md')
s = s.replace("the regression guard passes all three new candidates with fixes; the comparator's hybrid H is the base.",
 "the regression guard passes all three new candidates with fixes; the comparator's hybrid H is the base. A third blind reviewer (Codex, GPT) completed at 13:08: Diagnostic 0 > Phenomenon -1 > Mechanism -1 > draft 13 -2, with the same shared reject reason; three blind first places split across the three new spines (rank sums within noise), draft 13 unanimously last, so the spine matters less than the claim discipline and the bridge to the registered decision (10 section 8).")
s = s.replace("D-5 reviewers (Claude pair; Codex NOT ACCESSED, usage limit)", "D-5 reviewers (Claude pair plus Codex as reviewer C, completed 13:08)")
s = s.replace("| independent reviewers' biggest reject reasons and the meta-review integrated | PASS (n = 2 blind Claude reviewers; Codex NOT ACCESSED) | 10, META |",
 "| independent reviewers' biggest reject reasons and the meta-review integrated | PASS (n = 3 blind reviewers: opus, sonnet, Codex; the meta-review was written before Codex's result and is reconciled in 10 section 8) | 10, META |")
s = s.replace("Known limits: n = 2 blind reviewers, LLM-written outlines, one day; H-prime itself has not been reviewed blind.",
 "Known limits: n = 3 blind reviewers (two Claude, one GPT) of LLM-written outlines, one day; H-prime itself has not been reviewed blind.")
wr('out/00_EXECUTIVE_SUMMARY.md', s)

s = rd('out/17_DECISION_REQUESTS.md')
s = s.replace("Recommendation: accept Claude opus + sonnet as the independent reviewer pair (already used in Wave 3); add Codex as Reviewer C on the blind outlines if the retry succeeds, else record NOT ACCESSED.",
 "Outcome: Claude opus + sonnet served as the independent pair in Wave 3, and Codex completed as Reviewer C at 13:08 (agents/w3_16C_reviewer_codex). Recommendation: keep this three-model panel for the Stage 2 blind review of the built PDF.")
s = s.replace("Reason: the blind reviewers (opus, sonnet) put Mechanism first by one point for reasons that transplant (bookkeeping, not the mechanism lead),",
 "Reason: the three blind reviewers split their first places (opus and sonnet: Mechanism; Codex: Diagnostic; rank sums 5 / 6 / 7, within noise) for reasons that transplant (bookkeeping and the bridge to the registered decision, not the lead itself),")
wr('out/17_DECISION_REQUESTS.md', s)

s = rd('out/16_RISK_REGISTER.md')
s = s.replace("| R-38 | Codex reviewer unavailable on 2026-09-26 (usage limit at 11:00, 11:48, 13:02) | integrator | m | recorded NOT ACCESSED unless the last attempt succeeds; Claude opus + sonnet served as the independent pair | I | open |",
 "| R-38 | Codex reviewer: usage limit at 11:00, 11:48, 13:02; the final attempt at 13:05 completed (Diagnostic 0 > Phenomenon -1 > Mechanism -1 > draft 13 -2; same shared reject reason) | integrator | closed | reconciled in 10 section 8; three-model panel available for Stage 2 | — | closed |")
wr('out/16_RISK_REGISTER.md', s)
print("patched")

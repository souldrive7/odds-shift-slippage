import io, os, re
os.chdir(r"C:/dev/capsel_run_2026-09-24/fable_stage1")
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8').write(s)

rulings = """
## Part 6. Author rulings (Grill, 2026-09-26 13:20-13:40)
| ID | ruling | note |
|---|---|---|
| D-1 | The C55 policy satisfies "nothing hidden" | body keeps what a reviewer needs and what is registered body-only; enumerations to S8 |
| D-2 | Reopen Fig. 1; decide by the pre-specified blind paired reader test | fallback design D if C loses |
| D-3 | Rename Proposition 1 ("Population shift, after Elkan"); keep the fixed terms; mirror gets a redacted copy | fingerprint risk recorded (R-09) |
| D-4 | Do not score the Santander uncapped N0 | stays DO NOT SCORE |
| D-5 | Three-model reviewer panel (opus, sonnet, Codex) | Codex completed as reviewer C |
| D-6 | The XGBoost selection line in queue_aw.out is METADATA; record the time it is seen | the operational session may see it |
| D-7 | Score-level Definition 1; draft 13's metric-level quantity becomes the ranking consequence; adopt the theory audit's limited claim | C58 K25 terminology note |
| D-8 | Filing order C57 -> C58 -> C55 (+6) -> C59 -> code -> S-P rows -> SHA256SUMS alone | every prereg write confirmed first |
| D-9 | RESTORE in the body: PREREG_v2 section 12 sentences, the Recipe verdict in the 09-24 printed form, the T4 clause; V2-06 in the Conclusion; C59 records the paraphrase and the two-record disagreement | no new print-location deviation needed |
| D-10/D-20 | Register C55 (6) (descriptive score-level diagnostic of the factorial arms, supplement only); gate = the author's opening time, not a calendar date | if missed: bracketed clauses drop, captions carry the tier |
| D-11 | Accompany, never move, the registered start sentence | scope sentence before each copy; boundary-condition sentence after the Conclusion copy; the last sentence is a practice sentence |
| D-12 | Register the margin-sensitivity supplement table with C55 | half and double margins; rare-positive counts; draw spread |
| D-13 | **H-prime** | flip conditions as in 10 section 6; no flip after opening |
| D-14 | **Re-test the title**: Stage 2 runs a fresh blind title test over all combinations (T2, the phenomenon title, hybrids) and adopts the winner | must not delay any pre-opening record; EasyChair updated by the author afterwards |
| D-15/D-22 | Keep the label "Theorem 1"; call it the step-budget feasibility bound; (a) lemma-level, (c) corollary | no C59 name map |
| D-16 | Numeric category table (V1 + adversarial fixes; monochrome marks) | C55 (1) worded for it |
| D-17 | Instacart repeat-purchase baseline as a reference row in the diagnostic table + one Limitations clause; the Section 5 sentence cut | option A |
| D-18 | Four floats; ledger to Supp. Table S-P; per-draw forest to the supplement with the rare-label draws | R5 signs carried by the table marks |
| D-19 | Related Work 0.55-0.75 page with the ten missing citations and the citation fixes | |
| D-21 | (covered by D-9) | |
| D-23 | (covered by D-2) | |
| D-24 | Run the optional independent blind check of H-prime vs Mechanism-with-fixes, only where it delays no pre-opening record; flip only on converging spine reasons from both reviewers | |
| D-25 | Mirror ships a redacted copy of the registered files (forbidden term and time-zone tokens replaced), original hashes and the redaction recorded in Supp. Table S-P and C58; add the time-zone pattern to the safety gate; add make_factorial_display.py to the allowlist | committed registrations never edited |
"""
s = rd('out/17_DECISION_REQUESTS.md')
s = s.replace("Wave 3 integrated (2026-09-26 13:00). Internal.", "Wave 3 integrated (2026-09-26 13:00); AUTHOR RULINGS appended in Part 6 (Grill 13:20-13:40). Internal.")
wr('out/17_DECISION_REQUESTS.md', s + rulings)

# 18: replace GRILL slots with rulings
t = rd('out/18_STAGE2_KICKOFF_PROMPT.md')
rep = {
 "# 18 Stage 2 kickoff prompt — DRAFT (to be fixed after the Grill; do not run)": "# 18 Stage 2 kickoff prompt — FIXED after the Grill (2026-09-26 13:40); to be run only when the author starts Stage 2",
 "Written by Fable 5.1 on 2026-09-26 from the Stage 1 findings. This is a draft: every item marked [GRILL] is settled in the Grill and rewritten here before Stage 2 starts. Nothing in Stage 1 was derived from a sealed result. Replies to the author are in Japanese; repository files stay in English.":
 "Written by Fable 5.1 on 2026-09-26 from the Stage 1 findings and the author's Grill rulings (17_DECISION_REQUESTS Part 6). Nothing in Stage 1 was derived from a sealed result. Replies to the author are in Japanese; repository files stay in English.",
 "Stage 2 works on a new branch from ecir27 [GRILL: name], pushed only": "Stage 2 works on a new branch from ecir27 (proposed name: `stage2`; the author may rename), pushed only",
 "the XGBoost selection line in queue_aw.out is [GRILL D-6] metadata / forbidden)": "the XGBoost selection line in queue_aw.out is METADATA by the author's ruling D-6; record the time it is seen)",
 "Title: [GRILL D-14: T2 kept / phenomenon title].": "Title: decided by a fresh blind title test in Stage 2 over all combinations (T2, the phenomenon title, hybrids; ruling D-14); until then the LaTeX carries T2; the test must not delay any pre-opening record; the author updates EasyChair after the winner is chosen.",
 "[GRILL: the mirror redaction form for PREREG_v1's two lines and the time-zone tokens.]": "Mirror: a redacted copy of the registered files (forbidden term and time-zone tokens replaced), the redaction and the original hashes recorded here and in Supp. Table S-P (ruling D-25).",
 "3. **C55** worded for the numeric category table (clauses (1a)-(1g), (2)-(5), (7) the Recipe's move and the section map, (8) structure clause, the timing clause) [GRILL D-16]; **C55 (6)** the registered descriptive slippage diagnostic of the factorial arms, only if its code and synthetic tests exist at this step [GRILL D-20]; the \"none H\" budget-sentence form fix.":
 "3. **C55** worded for the numeric category table (clauses (1a)-(1g), (2)-(5), (7) the Recipe's move and the section map, (8) structure clause, the timing clause; ruling D-16); **C55 (6)** the registered descriptive slippage diagnostic of the factorial arms (ruling D-20: go; gate = the author's opening time; if its code and synthetic tests are not ready at the opening, the bracketed clauses drop and the captions carry the tier); the margin-sensitivity supplement table (ruling D-12); the \"none H\" budget-sentence form fix.",
 "7. **Opening**, in the order the author fixes [GRILL], each file recorded with its time;": "7. **Opening**, in the order the author fixes at the time (proposed: Santander LightGBM v4, Santander XGBoost v4, bookmarks v5, Instacart v4/v5/v6, Santander v6, benchmarks v6 (a)), each file recorded with its time;",
 "| 09-27 | Grill; 18 fixed; C57, C58 drafted | rulings on 17 |": "| 09-27 | C57, C58 drafted; the title test and the Fig. 1 reader test prepared (they must not delay the records) | prereg writes |",
}
for a, b in rep.items():
    assert a in t, a[:70]
    t = t.replace(a, b)
assert "[GRILL" not in t, re.findall(r"\[GRILL[^\]]*\]", t)
# add a rulings pointer block after section 0 heading
t = t.replace("## 0. Rules that do not change", "## 0. Rules that do not change\n- The author's Grill rulings D-1..D-25 (17_DECISION_REQUESTS Part 6) are binding for Stage 2; the optional independent blind check of H-prime vs Mechanism-with-fixes (D-24) runs only where it delays no pre-opening record.", 1)
wr('out/18_STAGE2_KICKOFF_PROMPT.md', t)

# 00: note the Grill
s = rd('out/00_EXECUTIVE_SUMMARY.md')
s = s.replace("## 8. Where the Stage 2 prompt is\n`out/18_STAGE2_KICKOFF_PROMPT.md` — a DRAFT with [GRILL] slots; it is fixed after the Grill and not run before.",
 "## 8. Where the Stage 2 prompt is\n`out/18_STAGE2_KICKOFF_PROMPT.md` — FIXED after the Grill (2026-09-26 13:40; author rulings in 17 Part 6). Not run until the author starts Stage 2. Rulings that changed the draft: the title is re-tested blind over all combinations in Stage 2 (D-14); C55 (6) and the margin-sensitivity table are registered with C55 (D-20, D-12); the opened PREREG_v2 sentences are restored in the body (D-9); the mirror ships redacted registered files with original hashes in S-P (D-25).")
wr('out/00_EXECUTIVE_SUMMARY.md', s)
print("applied")

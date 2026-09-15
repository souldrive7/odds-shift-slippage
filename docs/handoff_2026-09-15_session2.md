# Handoff 2026-09-15 (session 2): arXiv metadata done, double-anonymity sweep done, review round 13 assessed (no edits)

Read this first, then `docs/handoff_2026-09-15_close.md` §3-§5 (commands, dates, lessons) and the two reports in
`docs/audits/round13/`. The author paused all decisions at the end of this session; nothing of round 13 is applied.

## 1. State at close (verified 2026-09-15)

| item | state |
|---|---|
| public `main` (worktree `C:\dev\oss-main`) | d179237, CI green. 9334bba manifest refresh (CI had been red since fe70752); 3a8fe93 arXiv 2609.13810 in CITATION.cff, README (abs + PDF links, BibTeX), RELEASE_CHECKLIST, .zenodo.json; d179237 `publications/ecir/` removed and venue wording neutralised (also in the two dated 2026-09-12 records). Restore the conference sources on main only after the 12-07 notification |
| arXiv | 2609.13810 v1 (2026-09-12 08:45:57 UTC, cs.IR + cs.LG) on the abs page and the export API. doi.org/10.48550/arXiv.2609.13810 returned 404 (DataCite) three times on 09-15; README deliberately does not hyperlink the DOI - add the link once it resolves |
| Zenodo | the author removed "ECIR" from the descriptions of 22719149 and 22721960 (API-verified; text now "(arXiv, and archived long versions)", stray comma, cosmetic) |
| `ecir27` on `dev` | bdc84c7 (plus this handoff), CI green. 2ea9c35 anonymity scan matches `2609\.13810|10\.48550/arxiv`, make_ecir.sh adds `2609\.13810`; 65f3436 submission copies rebuilt, page text identical (full 549772cd…, supplement 062ac753…); 4cbf8ea mirror export rewrites gate_check.py's CP932 comment and dates the anonymous commit in UTC |
| anonymous mirror | oddslip-anon-src e4bbcd1 LIVE after the author's Force update (manifest line of code/gate_check.py 1c7b1557; main.pdf 549772cd; supplement 062ac753). Expiry 2027-06-30, "Remove when expired". The anonymization pins a commit: refresh with dashboard "..." -> "Force update" |
| background jobs | none |

## 2. Three different PDFs carry the date 2026-09-14 - do not upload the wrong one

| file | sha256 | build |
|---|---|---|
| `Downloads/ecir27_full_2026-09-14*.pdf`, `ecir27_supplement_2026-09-14*.pdf` | 57d58d90… / 72992f77… | round 8 copy-edit (d52fb34, 09-14 16:30) - stale |
| EasyChair Submission 75 PDF (`ECIR27_paper_75.pdf`, bytes rewritten by EasyChair) | ae85d2cb… | round 11 (fa3e901); still has the wrong "(Section 6)" proof pointer |
| mirror main.pdf / supplement.pdf, `publications/ecir/submission/*_2026-09-15.pdf` | 549772cd… / 062ac753… | current (round-12 text) |

At 10-03 upload only the then-current `publications/ecir/submission/` copy and compare page text (lesson: EasyChair
rewrites bytes). The mirror README says "The submitted PDFs are publications/ecir/main.pdf", which is only true after
that upload.

## 3. Review round 13 (assessment only; reports in docs/audits/round13/)

Two workflows of independent reviewer lenses (R1 experiments, R2 IR/recsys, R3 theory, claim-evidence matrix, AC
defensibility, and for the second run package consistency), one adversarial verifier per lens, one AC synthesis.
Verifiers were lenient (46/50 and 52/58 survived): recompute before applying anything.

- `r13a_ac_report_build_2026-09-15.md`: the 09-15 build. Verdict weak-reject-leaning borderline (lens mean 2.2).
- `r13b_ac_report_easychair_package.md`: what reviewers get today (EasyChair round-11 PDF + mirror supplement/README +
  EasyChair abstract field). Verdict weak-reject-leaning borderline (mean 2.33); worse than the 09-15 build.

Checked by hand in this session (numbers.json / tables / PDF text): Instacart 32% depends on the tie order (column
0.001, unweighted order 0.071 = 54% returned, oracle 0.299; the tie rule is not stated in the body); twin-referenced
inversion shares at c=5 are 84% (Santander) and -18% (Instacart) against 98% with LGBM-0 as reference (Tables
S17/S18/S27); Instacart c=5 has no binding cap and no saturation yet median ln w - b = 3.8; the margin control is 0.785
(stored probability) vs 0.802 (margin) vs 0.819 (unweighted, same calibrator) on a retrained pair; Table 1 MLP w=r
0.549 above its "ceiling" 0.548 against "The oracle ceiling bounds per-label isotonic maps"; max stored margin
467,561,212.6 nat; "0.780" appears only in the abstract of the 09-15 build; "Two mechanisms we can bound feed it"
(09-15) / "Two regimes produce it" (round 11); abstract.txt still says "realizes a log-odds shift of at most Tηc"
(Prop. 2 bounds b_j by Tηc and F^w-F^0 by 2Tηc); Remark 2 "every one-vs-rest calibrator returns a constant or raises"
vs Table S7 (MAPIE identity); supplement S5 says the main text quotes a synthetic study that the main text never
mentions. NOT verified: the direct shift estimate 0.77 on the same 5 Santander labels (needs arrays); the agent's
"12.98 nat" Lemma 1 bound (own estimate: a 20-sample leaf reaches the float32 threshold only for ln w >= ~14.4, while
most saturated labels have ln w 5.7-12, so the direction of the finding holds).

## 4. Open decisions (the author's; nothing started)

1. Round 13 P0-a (wording only): Prop. 2 wording in abstract and C2, b_j renamed "prevalence-matching offset", Fig. 2B
   reference model stated, a third source (finite-round under-realization) beside the cap and saturation, "ceiling"
   renamed, Lemma 1 no longer cited as the cause. **Deadline pressure: anything touching the abstract must be decided
   before the one EasyChair abstract replacement by 09-21.**
2. P0-b (derived macros, no training; before the 09-26 freeze): twin-referenced shares, direct shift estimate.
3. P1+: Instacart tie dependence and MLP shares in the abstract, K3-K9 package fixes, CTR/logQ/IPS related work
   (needs offsets on page 12), the rest of r13b §P1-P3.
4. Public repo: README DOI link once doi.org resolves; the Zenodo stray comma (optional).

Hard dates unchanged: 09-18 IBIS form, 09-21 abstract, 09-26 freeze, 10-02 final build + mirror Force update, 10-03
EasyChair PDF, 10-05 deadline, 12-07 notification.

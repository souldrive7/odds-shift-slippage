# 04 ECIR corpus and style

Stage 1 deliverable (Fable 5.1, integrator), 2026-09-26. Internal, not for sharing: contains local paths. Nothing in this file was derived from a sealed result.

**Source:** W1-10 ECIR Corpus Analyst (`agents/w1_10_ecir_corpus/ECIR_CORPUS.md`, `ecir_corpus.json`: 194 broad rows 2024-2026, 28 deep rows), plus the earlier 19-paper display survey (`capsel_run_2026-09-24/displays_2026-09-25/ecir_display_survey.md`, cited not redone).

**Integrator digest**
- Official requirements re-checked 2026-09-26 (URLs and dates in the report): 12 pages + references; appendices count and precede the references; over-length desk-rejected; single-file submission (EasyChair field not re-checked, rests on 09-21 screenshots); double-blind; reviewers bid on title and abstract; authorship frozen after submission; no rebuttal; Findings by invitation; nothing about supplements; the call names no review criteria (the newest public form is ECIR 2020). LNCS author instructions (2026-08-28): Alt Text for figures at camera-ready; no colour in text, tables or equations.
- Corpus: no accepted 2024-2026 paper studies class-weighted training; none of 28 full texts cites a preregistration; one has a standalone limitations section; 16 use labelled RQs (answer in the heading/caption is the strongest pattern); both recent Best Papers show a mechanism or worked example as Fig. 1 on page 2 or 4; median page split intro 1.6 / related 1.3 / method 2.5 / setup+results 5.8 / conclusion 0.7. Evaluation/diagnostic papers are over-represented in Findings.
- Draft 13 vs corpus: related work 0.28 pages (below every surveyed paper); no page-2 mechanism figure; the registration table has no counterpart.
- Assessment axes fixed (Originality; Research quality; Contribution/significance; Relevance to IR; Clarity/organization; Reproducibility; Claim-evidence consistency) mapped to call sentences, the ECIR 2020 form and rubric.md. The -3..+3 overall scale is an assumption.
- Top structural devices to adopt: answer-bearing RQ headings; page-2 mechanism example; contributions separated from findings; 12 ranked in the report with source papers.

---

## Full report (verbatim, w1_10_ecir_corpus/ECIR_CORPUS.md)

# ECIR corpus analysis for the ECIR 2027 redesign (Stage 1, agent W1-10)

Date of work: 2026-09-26. Every URL below was accessed on 2026-09-26 unless stated otherwise.
Incidents: none. No sealed material was opened (see "Forbidden areas").
Companion data: `C:/dev/capsel_run_2026-09-24/fable_stage1/agents/w1_10_ecir_corpus/ecir_corpus.json` (222 rows: 28 `row_type="deep"` rows and 194 `row_type="broad"` rows).

## Summary (what matters for the redesign)

1. **The official requirements have not changed since 2026-09-21.** The limit is still 12 pages plus unlimited references, and appendices still count. The call still mentions no supplementary material and no rebuttal, and Findings is still by invitation only. Some details were not in the 09-21 record:
   - Appendices must be placed before the references.
   - A paper over the page limit is desk-rejected.
   - Reviewers bid on the title and abstract, which "have to be representative of the paper content".
   - The authorship cannot change after submission.
   - Springer's LNCS *Instructions for Authors* is now a new version (PDF created 2026-08-28). It adds a mandatory Alt Text step for figures (WCAG / EU Accessibility Act) and says "We do not support color in text, tables, or in equations".
2. **The ECIR 2027 full-paper call names no review criteria.** The internal rubric's four "official viewpoints" are paraphrases of three sentences in the call. The newest public ECIR review form is the ECIR 2020 form (Clarity, Interest to audience, Significance, Strengths, Weaknesses, Overall, Confidence, Best-paper nomination). The rubric maps onto it correctly (section D).
3. **Broad survey.** 194 main-track papers were collected from the Springer tables of contents, complete for 2024–2026: 155 Full and 39 Findings. The hand tags give:
   - 31 evaluation-methodology papers, 39 recommender papers and 38 diagnostic or negative-result papers.
   - Only 10 top-K-ranking, 5 calibration or normalization, 3 imbalance or weighting and 4 theory-plus-experiment papers.
   - Only **one** paper sits at the intersection of evaluation methodology, recommender systems and top-K ranking: Wegmeth et al. 2024, *Revealing the Hidden Impact of Top-N Metrics*. It is the closest accepted neighbour to our paper.
   - No accepted paper in 2024–2026 studies class weighting in the sense we use. The nearest is the ECIR 2026 Best Paper, which re-weights the loss by position with IPS.
4. **Evaluation and diagnostic papers are over-represented in Findings.**
   - 2026: 5 of 10 Findings papers are evaluation-methodology papers, against 6 of 46 Full papers.
   - 2025: 4 of 11 Findings papers are evaluation methodology, against 12 of 52 Full; 6 of 11 are diagnostic, against 9 of 52 Full.
   - The counts are small and the tags come from one annotator.
5. **Deep survey: 28 full texts** (26 from 2024–2026 and 2 older structural models, all open access). What they share:
   - **None cites a preregistration (0/28).** Our registered-experiment framing has no template in this venue.
   - Only 1 of 28 has a standalone limitations section: Sun et al. 2025, "Further Discussion and Limitations", 0.8 pages. 5 of 28 mention limitations at all.
   - 16 of 28 use labelled research questions (RQs). Best practice is to put the answer in the heading or caption: Dietz et al. 2026 writes "RQ1: … (Yes)".
   - Fig. 1 shows a mechanism or worked example in 6 of 28. That group includes both Best Papers in the set (2025 and 2026); 4 of the 6 place it on page 2 (D05, D18, D23, D28).
   - Median page allocation: introduction 1.6, related work 1.3, method/framework 2.5, setup plus results 5.8, conclusion 0.7 pages.
6. **Draft 13 compared with the corpus.**
   - Related work is 0.28 pages, below every deep-set paper that has a related-work section (minimum 0.40, median 1.30).
   - It has a standalone Limitations section of 0.77 pages, which is atypical but has a precedent (D14).
   - It has no page-2 mechanism figure: Fig. 1 is a results figure on page 5.
   - It carries a registration table (Table 2), which no deep-set paper has.
   - Its three contributions with section pointers and its claim-sentence section headings match accepted practice.

---

## A. Official requirements (re-confirmed 2026-09-26)

### A.1 ECIR 2027 call for full papers
Source: https://www.ecir2027.co.uk/call-for-full-papers, fetched as raw HTML and converted to text. The quotes are verbatim.

| # | Fact | Verbatim text |
|---|---|---|
| A1 | Page limit | "Full papers are up to 12 pages in length plus unlimited additional pages for references." |
| A2 | Appendices | "Appendices count toward the page limit" … [placed] "before the references for paper submission." |
| A3 | Enforcement | "Papers over the page limit will be desk rejected." |
| A4 | Review process | "Full papers will be refereed through double-blind peer review, with an initial first-stage review followed by a second stage of discussion led by a meta-reviewer." (No rebuttal phase is mentioned.) |
| A5 | Findings | "Some high-quality submissions not accepted as main papers may be invited to be published as findings papers." |
| A6 | Template | "Authors should consult Springer's authors' guidelines and use their proceedings templates, either for LaTeX or for Word" |
| A7 | Deadlines | Abstract "by September 21, 2026, 11:59pm (AOE)"; "The paper submission deadline is on October 5, 2026, 11:59pm (AOE)."; notification "7 December 2026". |
| A8 | Bidding | "The title and abstract have to be representative of the paper content as they will be used during the bidding process by reviewers." |
| A9 | Authorship freeze | "Once the paper has been submitted, changes relating to its authorship cannot be made." |
| A10 | Preprints | "Submission is permitted for papers that have previously been made available as a technical report (e.g., in institutional archives or preprint archives like arXiv). Please do not cite your technical report and make effort to avoid any issues that may harm the double-blindness of your submission." (This is weaker than the ECIR 2025 full call and the 2027 reproducibility and IR4Good calls, which add "please do not publish your paper at arXiv and submit it to ECIR at the same time, some days before, or during the reviewing period".) |
| A11 | Dual submission | "should be substantially different from papers that have been previously published, or accepted for publication, or that are under review at other venues." |
| A12 | Single file / supplement | Nothing in the call mentions supplementary material, code links or an anonymous repository. |
| A13 | AI tools | "AI-assisted tools may be used solely for language editing and improving the clarity of your own review text. They should not be used to evaluate submissions … submissions and review materials are confidential and should not be uploaded to external AI services." This addresses reviewers. |
| A14 | Presentation | "Accepted papers will have to be presented at the conference by one of the authors in person". |
| A15 | Venue and dates | "21-25 March 2027 at Southampton Football Club, Southampton, England, UK". Main conference 22–24 March 2027 (https://www.ecir2027.co.uk/calls-home). |
| A16 | Topics (verbatim headings) | The call lists ten topic families. The ones relevant to us:<br>• "Recommender systems, including recommendation algorithms …"<br>• "Machine Learning and Large Language Models for information retrieval and recommendation"<br>• "Evaluation research, including new metrics, benchmarks and novel methods for the measurement and evaluation of retrieval and/or recommendation systems, users, and/or applications"<br>• "Search and ranking, including … theoretical aspects of Information Retrieval" |
| A17 | Review criteria in the call | **None stated explicitly.** Nearest sentences:<br>• "ECIR 2027 invites the submission of high-quality and original papers in the broad field of Information Retrieval"<br>• "state-of-the-art research in Information Retrieval, which makes, or has the potential to make, a significant contribution to the field." |
| A18 | Ethics | ACM authorship, ethics, conflict-of-interest, plagiarism/misrepresentation/falsification and harassment policies, plus Springer's AI policy. |
| A19 | Camera-ready date | Not on the full-paper page. The IR4Good page gives 10 January 2027 for its own track. |

The ECIR 2026 full-paper call (https://ecir2026.eu/calls/call-for-full-papers; the TLS certificate is issued to dryfta.com) has the same page-limit, appendix, review-process and Findings sentences. The 2027 rules are therefore a carry-over.

### A.2 Other ECIR 2027 calls (context)
- **Reproducibility** (https://www.ecir2027.co.uk/call-for-reproducibility-papers):
  - Abstract 12 Oct, paper 19 Oct, 12 pages plus references.
  - Criteria: Reliability, Impact, Novelty and Availability.
  - "Submissions from the same authors – i.e., repeatability … – will not be accepted."
  - Artifacts go "to an anonymous repository that is linked to in the submission … or (ii) to Easychair as part of the submission".
  - Its desk-rejection list includes "Lack of topical fit for ECIR" and "Submissions that are not submitted anonymously".
- **Resource** (https://www.ecir2027.co.uk/call-for-resource-papers): paper due 2 Nov, single-blind. Criteria: Novelty, Availability, Reliability and Utility, Impact.
- **IR for Good** (https://www.ecir2027.co.uk/call-for-ir-for-good-papers): 6–12 pages, paper due 5 Oct. It requires a theory-of-change section.
- **Short** (https://www.ecir2027.co.uk/call-for-short-papers): 6 pages. Abstract due 5 Oct, paper due 12 Oct. "double-anonymous … must be fully anonymised".

### A.3 Springer LNCS (https://www.springer.com/gp/computer-science/lncs/conference-proceedings-guidelines)
The page links a LaTeX2e Proceedings Template (ZIP), a Word template, and an Overleaf template. It also links *Instructions for Authors (PDF)*: https://cms-resources.apps.public.k8s.springernature.io/springer-cms/rest/v1/content/27852130/data/Instructions%20for%20Authors%20PDF. The PDF metadata gives a creation date of 2026-08-28. Verbatim rules from that PDF:
- "Table captions should always be positioned above the tables." Figure captions "should always be positioned under the figures".
- "Only the first two levels of section headings should be numbered". The third level is a "Run-in Heading in Bold".
- "We do not support color in text, tables, or in equations." "Colored pictures are welcome in the electronic version free of charge." "In the printed volumes, illustrations are generally black and white (halftones)."
- "The lettering in figures should not use font sizes smaller than 6 pt (~ 2 mm character height)." "Vector graphics (rather than rasterized images) should be used for diagrams and schemas whenever possible."
- "If a paper includes an Appendix, it should be placed in front of the references."
- "no footnotes may be included in the abstract".
- **New:** "Alternative Text (Alt Text) In accordance with the EU Accessibility Act … proceedings contributions will henceforth need to be accessible … (WCAG)". Authors either write Alt Text when the PC chairs ask, or check the typesetter's Alt Text at the proof stage.
- Springer offers "electronic supplementary material" in the digital library. That applies after acceptance and is not a review channel.

**Anonymisation is not covered by Springer.** It is governed only by ECIR's "double-blind" wording (A4, A10) and by the short and reproducibility calls.

### A.4 Proceedings volumes (https://link.springer.com/conference/ecir, plus each book page)
| Year | Volumes (LNCS) | Parts | Papers on Springer | Full / Findings (Springer "About this book") |
|---|---|---|---|---|
| 2024 Glasgow | 14608–14613 | 6 | 210 | 57 full, 18 findings; 578 submissions (all tracks). 23% full acceptance (preface). |
| 2025 Lucca | 15572–15576 | 5 | 207 | 52 full, 11 findings; 530 submissions (all tracks). 23% full acceptance (preface). |
| 2026 Delft | 16483 (I), 16484 (II), 16485 (III), 16486 (IV) | 4 | 209 | 46 full, 10 findings; 530 submissions (all tracks). The preface gives no rate. |

- The ISBNs of the Part I volumes are 978-3-031-56027-9 (2024), 978-3-031-88708-6 (2025) and 978-3-032-21289-4 (2026). All parts are listed in `ecir_corpus.json`.
- The 2024 blurb lists "14608, 14609, 14609, 14610, …", a Springer typo. The book pages confirm 14608–14613.

### A.5 Changes against the project's 2026-09-21 record
| Item in the 09-21 record | 09-26 status |
|---|---|
| 12 pages + references, appendices count | **Unchanged.** New detail: appendices go before the references, and over-length papers are desk-rejected. |
| Single Paper field, no supplement field | **Could not be re-confirmed** (the EasyChair form needs a login; NOT ACCESSED). The public call still says nothing about supplements. |
| No rebuttal | **Unchanged**: no rebuttal wording; the review is a first stage followed by a meta-reviewer-led discussion. |
| Findings by invitation | **Unchanged** ("may be invited"). |
| Four "officially stated viewpoints" (memory `ecir27-official-review-criteria`) | **Not found as a list** on the public 2027 or 2026 call. They are paraphrases of the call sentences in A17. If the author has a non-public source (for example PC instructions), it was not visible to me. |
| — | **New since 09-21 (not in the record):**<br>• the bidding sentence (A8)<br>• the authorship freeze (A9)<br>• the weaker preprint wording in the 2027 full call (A10)<br>• the LNCS Alt Text requirement and the "no color in tables" rule (A.3)<br>• conference dates (A15) |

---

## B. Broad survey (metadata, ECIR 2024–2026 main track)

### B.1 Method and coverage
- **Source.** The tables of contents of all 15 Springer volumes, scraped from the public book pages. Title, authors, page span and DOI came from the TOC; the abstract and full author list came from each public chapter page (194 of 194 fetched).
- **Full vs Findings split.** The official accepted-paper pages were used:
  - https://www.ecir2024.org/accepted-papers/ (a type column)
  - https://ecir2025.eu/accepted-papers/ (a Findings tab)
  - https://ecir2026.eu/programme/accepted-papers (a Findings panel)

  Springer prints Findings papers inside the "Full Papers" parts without a label.
- **One title mismatch.** The ECIR 2026 Findings paper listed as "Stop Contrasting, Start Distilling" is printed as "Contrastive Learning Falls Short: …" (10.1007/978-3-032-21300-6_7); it was matched by hand.
- **Coverage.** Complete for Full and Findings in all three years: 57+18, 52+11 and 46+10, which equals Springer's counts. The 2026 volumes are online.
- **NOT ACCESSED:**
  - dblp. https://dblp.org/db/conf/ecir/ and its API returned an "Anubis" anti-bot challenge; I did not try to bypass it.
  - Short, reproducibility, IR4Good and other tracks (out of scope).
- **Paper length** (page span in the proceedings, including references): median 16 pages in every year (range 14–20). Median author count: 4 in every year (range 1–10).

### B.2 Tags
- **Hand tags.** One annotator (this agent) assigned them from the title plus the public abstract. They are multi-label, and "other" means none of the seven. Definitions:
  - E: evaluation methodology (metrics, test collections, judgments, significance testing, simulation for evaluation, performance prediction).
  - R: recommender systems.
  - K: top-K ranking, where the object of study is ranked lists, positions or exposure.
  - C: calibration or normalization, of scores or confidence.
  - I: class imbalance or weighting, including popularity or long-tail imbalance (weak).
  - D: diagnostic or negative result, where the main contribution is an analysis of an existing phenomenon.
  - T: theory plus experiment, where a derivation or bound is checked empirically.
- **Keyword tags.** An automatic keyword tagger was also run; its tags are stored as `tags_auto_keyword` for audit. It is noisy: "prove" matched "improve".

| Year | Track | N | E | R | K | C | I | D | T | other |
|---|---|---|---|---|---|---|---|---|---|---|
| 2024 | Full | 57 | 3 | 13 | 4 | 1 | 0 | 8 | 2 | 35 |
| 2024 | Findings | 18 | 1 | 4 | 0 | 1 | 0 | 2 | 0 | 11 |
| 2025 | Full | 52 | 12 | 13 | 0 | 0 | 2 | 9 | 1 | 22 |
| 2025 | Findings | 11 | 4 | 2 | 3 | 1 | 0 | 6 | 0 | 3 |
| 2026 | Full | 46 | 6 | 5 | 3 | 2 | 1 | 10 | 1 | 25 |
| 2026 | Findings | 10 | 5 | 2 | 0 | 0 | 0 | 3 | 0 | 4 |
| **All** | | **194** | **31** | **39** | **10** | **5** | **3** | **38** | **4** | **100** |

**Near neighbours**, with DOIs:
- **E ∩ R ∩ K:** 10.1007/978-3-031-56027-9_9, Wegmeth, Vente, Purucker 2024, *Revealing the Hidden Impact of Top-N Metrics on Optimization in Recommender Systems*. This is the single closest accepted paper, and it was a Full paper.
- **E ∩ R, other papers:** *Evaluating Sequential Recommendations in the Wild* (Findings 2025, …88711-6_5) and *Measuring Individual User Fairness …* (Findings 2026, …21300-6_1).
- **K:**
  - *Ranking Heterogeneous SERPs … iPRP* (2024, …56060-6_7)
  - *Query Exposure Prediction* (2024, …56060-6_10)
  - *Robustness of Sequential RS* (2024, …56060-6_14)
  - *Lost but Not Only in the Middle* (F2025)
  - *Evaluating Auto-complete Ranking* (F2025)
  - *Semantically Proportioned nDCG* (F2025)
  - *LLM-Based Listwise Reranking Under Positional Bias* (2026 Best Paper, …21289-4_9)
  - *Sample-Free … Plackett-Luce Propensities* (2026, …21289-4_11)
  - *Who Benefits from RAG?* (2026, …21289-4_19)
- **C** (the senses differ):
  - MOReGIn (2024): recommendation calibration
  - LLM screening (F2024): calibrated thresholds
  - music-emotion uncertainty (F2025)
  - positional IPS calibration (2026 Best Paper)
  - verbalized-confidence LLMs (2026)

  None normalizes scores across labels for top-K.
- **I** (all weak):
  - cultural-diversity long-tail recommendation (2025)
  - mainstream-driven recommendation for children (2025)
  - positional re-weighting (2026 Best Paper)

  None uses class-weighted training.
- **T:**
  - *Learning Action Embeddings for OPE* (2024)
  - *iPRP heterogeneous SERPs* (2024)
  - *Corpus Subsampling* (2025, with a "theoretical validation" subsection)
  - *Sample-Free PL propensities* (2026)

**Reading.** Evaluation methodology and diagnostic papers are a normal part of ECIR's main track, not a niche:
- 59 of 194 papers are E or D, including the 2026 Best Paper, which is diagnostic plus method.
- Theory-plus-experiment and calibration or imbalance papers are rare, so the originality space is open.
- The claim that these papers land in Findings more often rests on small numbers (see Summary 4). Treat it as a risk signal, not a rate.

---

## C. Deep survey (28 full texts)

### C.1 Selection, sources, method
- **Selection.** The nearest accepted ECIR full or Findings papers in evaluation methodology, recommender systems, top-K ranking or exposure, calibration, diagnostic or negative results, and theory tied to experiment. Awards were preferred.
- **Older models.** Two ECIR full papers from before 2024 were added as structural models (D28 2023, D29 2022). Both were checked on Springer as "Full Papers".
- **Sources.** Only open-access versions: arXiv, author sites (webis.de, aau.at) and the Radboud repository. No paywalled text was used.
- **Page positions.** Section positions were extracted with PyMuPDF (bold heading blocks and their y-positions) and are in the OA version's page units, ±0.2 page. Captions, research questions, contribution statements, limitation, significance and supplement mentions were checked by reading the relevant passages.
- **Not in the deep set:**
  - *Measuring Actual Privacy of Obfuscated Queries* (2025): the author PDF host refused the connection.
  - *Reducing Human Effort … Stratified Sampling* (2026), *When Reducing Representations Improves Performance* (2026) and *Semantically Proportioned nDCG* (F2025): no open-access version found.
  - *Impact of Mainstream-Driven Algorithms …* (2025): the only arXiv version is a later RecSys 2025 paper, so it was excluded.
  - *Do Lessons from Metric Learning …* (2022): excluded because it is a reproducibility-track paper.

### C.2 Aggregate findings (n = 28; D29 is excluded from page allocation because its arXiv version is not in LNCS layout)

**Page allocation.** Median pages with min–max; n is the number of papers that have that section type.

| Section | n | median | range |
|---|---|---|---|
| Introduction | 27 | 1.56 | 0.52–2.62 |
| Related work / background (when separate) | 25 | 1.30 | 0.40–3.17 |
| Method / framework / definitions | 22 | 2.55 | 1.09–4.06 |
| Setup (when separate) | 17 | 2.25 | 0.57–3.76 |
| Results (when separate) | 20 | 4.00 | 2.31–6.61 |
| Setup + results combined | 27 | 5.77 | 4.27–9.48 |
| Conclusion | 24 | 0.74 | 0.29–1.75 |
| Separate Discussion | 4 | — | 1.1–2.1 |
| Limitations section | 1 | 0.83 | — |

**Structure devices.** Counts are out of 28.

| Feature | Count | Papers |
|---|---|---|
| Labelled RQs | 16 | Where the RQs are stated:<br>• introduction: D01, D02, D05, D15, D20, D21, D25<br>• setup/evaluation section: D03, D18, D23, D24, D26, D27<br>• results only: D07, D11, D19<br>D14 has no labels but uses question-headed result subsections. |
| Answer written into the heading or caption | 3 | D21 ("(Yes)", "RQ1: Yes, …"), D24 ("we answer RQ1 affirmatively"), D25 ("Answering the Research Questions") |
| Enumerated contributions | 7 | Bullets: D11 (3), D13 (2 plus 2 separate findings bullets), D23 (3), D27 (3).<br>Ordinal prose: D02, D08, D20.<br>The other 21 use plain prose. |
| Contribution explicitly labelled a negative result | 1 | D27 |
| Out-of-scope statement | 2 | D07 ("the attack itself does not constitute the main contribution"), D23 ("development of novel QPP models … is left for future work") |
| Separate Discussion section | 4 | D01, D05, D12, D14 |
| "Results and Discussion/Analysis" combined | 4 | D19, D21, D23, D27 |
| Results followed directly by Conclusion | 20 | — |
| Standalone limitations section | 1 | D14 |
| Limitations paragraph | 1 | D12 |
| One-sentence limitation or "threat to validity" | 3 | D13, D17, D21 |
| Formal significance tests | 15 | D01, D02, D03, D05, D09, D10, D13, D14, D17, D18, D19, D23, D25, D28, D29 |
| Intervals, SE or SD only (no test) | 4 | D04 (SE, 50 runs), D08 (bootstrap 95% CI), D15, D22 |
| Neither tests nor intervals | 9 | D06, D07, D11, D12, D20, D21, D24, D26, D27 |
| Preregistration cited | 0 | — |
| Online appendix or anonymous repository used for results | 3 | D11 (anonymous repository, 2 of 3 datasets), D21 (online appendix on GitHub), D22 (online appendix) |
| In-body appendix before the references | 1 | D20 |

**What Fig. 1 shows:**
- Results plot: 12 papers.
- Mechanism or worked example: 6 papers — D03 on p5, D05 on p2, D18 (Best Paper 2025) on p2, D19 (Best Paper 2026, a DAG) on p4, D23 on p2 and D28 on p2.
- Pipeline or schematic: 5 papers (D04, D10, D13, D21, D25).
- The paper's own artifact: 1 paper (D20, a taxonomy).
- Prompts: 2 papers.
- Application screen: 1 paper.
- No figures: 1 paper (D17).
- D10's page-2 teaser is Table 1 (its Fig. 1, on p6, is a pipeline schematic). D29's teaser is a page-1 table.
- Fig. 1 falls on pages 1–3 in 5 of 28 papers: D05, D13, D18, D23, D28.

**Floats per paper.** The median is 6 (range 3–9 in LNCS layout; D29, in ACM layout, has 11). This matches the display survey's median of 6.

### C.3 Deep-survey table
All DOIs are Springer 10.1007/… Page numbers ("p") are those of the OA version.

| ID | Reference (year, track, award) | Figs/Tabs | Fig. 1 | RQs / contributions | Limits / significance / supplement | Structural device (see JSON `why`) |
|---|---|---|---|---|---|---|
| D01 | Wegmeth, Vente, Purucker, *Revealing the Hidden Impact of Top-N Metrics on Optimization in Recommender Systems* (2024 Full), 978-3-031-56027-9_9, arXiv 2401.08444 | 4/2 | p8, result vs red zero line | 2 RQs in intro; one contribution sentence | none / tests in text / GitHub | Existence-style RQ answered by counting settings against a reference line |
| D02 | Betello, Siciliano, Mishra, Silvestri, *Investigating the Robustness of Sequential Recommender Systems Against Training Data Perturbations* (2024 Full), 978-3-031-56060-6_14, arXiv 2307.13165 | 3/3 | p11, result | 3 RQs in intro; "two-fold" | none / seed table + † / code | Noise floor (seed variation) before effects |
| D03 | Jaenich, McDonald, Ounis, *Query Exposure Prediction for Groups of Documents in Rankings* (2024 Full), 978-3-031-56060-6_10, arXiv 2401.13434 | 3/3 | p5, mechanism | 2 RQs in setup; prose | none / t-test + Bonferroni / — | Concept section quantifying the mechanism before the method |
| D04 | Cief, Golebiowski, Schmidt, Abedjan, Bekasov, *Learning Action Embeddings for Off-Policy Evaluation* (2024 Full), 978-3-031-56027-9_7, arXiv 2305.03954 | 4/1 | p6, schematic | hypothesis; prose | none / ±SE over 50 runs / code | Short theory link plus a synthetic check inside the method section |
| D05 | Pathak, Azzopardi, Halvey, *Ranking Heterogeneous Search Result Pages Using the Interactive Probability Ranking Principle* (2024 Full), 978-3-031-56060-6_7, arXiv 2401.08267 | 5/2 (Figs. 2–5 are small card examples) | p2, worked example | 2 RQs in intro | none / tests + SD / code | Page-2 worked example |
| D06 | Arabzadeh, Bigdeli, Clarke, *Adapting Standard Retrieval Benchmarks to Evaluate Generated Answers* (2024 Findings), 978-3-031-56060-6_26, arXiv 2401.04842 | 5/3 | p5, prompts | none | none / none / code | Results as validation steps (weak fit) |
| D07 | Boratto, Fabbri, Fenu, Marras, Medda, *Robustness in Fairness Against Edge-Level Perturbations in GNN-Based Recommendation* (2024 Findings), 978-3-031-56063-7_3, arXiv 2401.13823 | 3/1 | p9, result | RQ1–3 as result headings; says what is NOT the contribution | none / none / code | Scope sentence |
| D08 | Bevendorff, Wiegmann, Potthast, Stein, *Is Google Getting Worse? …* (2024 Full), 978-3-031-56063-7_4, webis PDF | 3/1 | p7, result with 95% CIs | 2 ordinal contributions with section pointers | caption caveat / bootstrap CI / data | Contributions carry a section pointer and the finding |
| D09 | Otero, Parapar, Barreiro, *Towards Reliable Testing for Multiple Information Retrieval System Comparisons* (2025 Full), 978-3-031-88711-6_27, arXiv 2501.03930 | 3/0 | p9, result vs α line | none; recommendation in intro | none / tests are the subject / code | Recommendation up front; nominal line |
| D10 | Fröbe, Parry, Scells, Wang, Zhuang, Zuccon, Potthast, Hagen, *Corpus Subsampling …* (2025 Full), 978-3-031-88708-6_29, webis PDF | 2/6 | T1 p2 recommendations | none | 1 mention / SD + Bonferroni / GitHub | Answer-first table; theoretical-then-empirical validation |
| D11 | Liu, Li, Aliannejadi, de Rijke, *Repeat-Bias-Aware Optimization of Beyond-Accuracy Metrics for Next Basket Recommendation* (2025 Full), 978-3-031-88708-6_14, arXiv 2501.06362 | 2/3 | p10, result | 3 contribution bullets | none / no named test / **anonymous repository for 2 of 3 datasets** | Precedent for an anonymous repository; uses Instacart |
| D12 | Klimashevskaia, Alvsvåg, Trattner, Starke, Tessem, Jannach, *Evaluating Sequential Recommendations in the Wild …* (2025 Findings), 978-3-031-88711-6_5, aau.at PDF | 1/4 | p5, application screen | main finding in intro | **limitations paragraph in Discussion** / none / — | Discussion of an offline–online disagreement |
| D13 | Tian, Ganguly, Macdonald, *Is Relevance Propagated from Retriever to Generator in RAG?* (2025 Full), 978-3-031-88708-6_3, arXiv 2502.15025 | 5/1 | p3, framework | 2 contribution + 2 **finding** bullets | 1 sentence / †‡ vs controls / GitHub | Contributions kept separate from findings |
| D14 | Sun, Zhuang, Wang, Zuccon, *An Investigation of Prompt Variations for Zero-Shot LLM-Based Rankers* (2025 Full), 978-3-031-88711-6_12, arXiv 2406.14117 | 1/5 | p8, result grid | question-headed results | **"Further Discussion and Limitations" section, 0.8 pp** / t-test / code | Question headings plus a compact limitations section |
| D15 | Abbasiantaeb, Meng, Azzopardi, Aliannejadi, *Improving the Reusability of Conversational Search Test Collections* (2025 Full), 978-3-031-88708-6_13, arXiv 2503.09899 | 4/2 | p7, descriptive | 3 RQs, each with "To answer RQk, we …" | none / SD, κ / code | Parallel RQ numbering across sections |
| D17 | Liu, Zhang, Guo, Zhou, de Rijke, Cheng, *On the Robustness of Generative Information Retrieval Models: An Out-of-Distribution Perspective* (2025 Full), 978-3-031-88711-6_26, arXiv 2412.18768 | 0/7 | — | 4 named conditions | 1 sentence / "−" = significant drop / code | Taxonomy of conditions, then one result subsection each |
| D18 | Chandra, Ganguly, Ounis, *One Size Doesn't Fit All …* (2025 Full, **Best Paper**), 978-3-031-88708-6_5, arXiv 2403.06402 | 4/3 | **p2, worked example** | RQs in evaluation section | none / McNemar, ambiguous / code | Page-2 worked example |
| D19 | Qiao, Huang, Ma, Wang, Yin, Kanoulas, Yates, *LLM-Based Listwise Reranking Under the Effect of Positional Bias* (2026 Full, **Best Paper**), 978-3-032-21289-4_9, arXiv 2604.03642 | 6/3 | **p4, mechanism DAG** | RQs in results | none / paired t-test †‡ vs named rows / — | Diagnostic analysis section before the method; related work at §8 |
| D20 | Kruff, Bernard, Schaer, *Validating Search Query Simulations: A Taxonomy of Measures* (2026 Full), 978-3-032-21289-4_16, arXiv 2601.11412 | 2/2 | p5, the taxonomy (the paper's artifact) | 2 RQs; 3 ordinal contributions | none / none / in-paper appendix | The instrument drawn as Fig. 1 |
| D21 | Dietz, Li, Yang, Lawrie, Walden, Mayfield, *Insider Knowledge: How Much Can RAG Systems Gain from Evaluation Secrets?* (2026 Full), 978-3-032-21289-4_37, arXiv 2601.13227 | 5/0 | p5, workflow | **3 RQs; answers in headings "(Yes)" and captions "RQ1: Yes, …"** | threat-to-validity sentence / minimal / **online appendix on GitHub** | Answer-bearing headings and captions |
| D22 | Rampisela, Maistro, Ruotsalo, Lioma, *Measuring Individual User Fairness with User Similarity and Effectiveness Disparity* (2026 Findings), 978-3-032-21300-6_1, arXiv 2602.02516 | 4/3 | p8, result matrix | prose | none / SD / **online appendix with code** | Controlled variations and extreme cases |
| D23 | Santra, Basuchowdhuri, Ganguly, *Breaking Flat: A Generalised Query Performance Prediction Evaluation Framework* (2026 Findings), 978-3-032-21300-6_10, arXiv 2601.17359 | 2/3 | **p2, conceptual framework** | 3 bullets plus an out-of-scope sentence | 1 sentence / t-test matrix / code | Scope sentence after the contributions |
| D24 | Knyazev, Oosterhuis, *Sample-Free Almost-Exact Estimation of Plackett-Luce Propensities for Off-Policy Ranking* (2026 Full), 978-3-032-21289-4_11, Radboud repository | 3/0 | p10, result | RQs in setup, each answered explicitly | none / none / Zenodo | Derivation, then RQs that test it |
| D25 | Lionis, Ju, Nalmpantis, Thuis, MacAvaney, Yates, *To Case or Not to Case: An Empirical Study in Learned Sparse Retrieval* (2026 Full), 978-3-032-21289-4_33, arXiv 2601.17500 | 2/2 | p6, pipeline | 4 RQs in intro | none / t-test / GitHub | Answer the RQs, then the mechanism analysis |
| D26 | Dehghan, McDonald, *Who Benefits from RAG? The Role of Exposure, Utility and Attribution Bias* (2026 Full), 978-3-032-21289-4_19, arXiv 2603.24218 | 5/4 | p6, prompts | 3 RQs in methodology | none / none / code | Formal problem-statement section |
| D27 | Xion, Nejdl, *Training-Induced Bias Toward LLM-Generated Content in Dense Retrieval* (2026 Full), 978-3-032-21289-4_6, arXiv 2602.10833 | 1/6 | p12, result vs chance line | 3 bullets, **one "negative result"**; RQ3 "A Re-evaluation of the Perplexity Hypothesis" | none / none / code | Name the negative result; re-evaluate a prevailing explanation |
| D28 | Fröbe, Gienapp, Potthast, Hagen, *Bootstrapped nDCG Estimation in the Presence of Unjudged Documents* (2023 Full), 978-3-031-28244-7_20, webis PDF | 1/7 | **p2, teaser distributions** | prose with section pointers | none / t-test + Bonferroni, bootstrap / GitHub | Table of method properties before the evaluation |
| D29 | Penha, Câmara, Hauff, *Evaluating the Robustness of Retrieval Pipelines with Query Variation Generators* (2022 Full), 978-3-030-99736-6_27, arXiv 2111.13057 (ACM layout) | 4/7 | p6, result; p1 teaser table | bulleted findings with numbers | none / t-test / code | Bulleted findings (structure only) |

Per-paper section tables with page allocations are in the JSON field `sections_auto`. The heading texts are verbatim.

### C.4 Reuse and verification of the display survey
The display survey is `C:/dev/capsel_run_2026-09-24/displays_2026-09-25/ecir_display_survey.md`.
- **Overlap with the deep set.** The two sets share 9 papers: survey #2, #7, #10, #12, #15, #16, #17, #18 and #19 (deep IDs D02, D01, D08, D18, D14, D09, D11, D13, D10).
- **Float counts.**
  - Figure counts match the survey in 9 of 9.
  - Table counts match in 7 of 9. The two gaps (D18 tables, D10 Fig. 1) are misses by my caption detector, not contradictions.
- **Not re-verified.** The survey's tallies were not re-checked, because that needs rendering:
  - "13 of 19 lead with a table" (`ecir_display_survey.md:57`)
  - "Bold … 17 of the 18" (`:60`)
  - "11 of 19 papers use [per-cell significance markers]" (`:61`)

  They are cited as the survey's claims.
- **Extension to the 18 non-overlapping LNCS deep papers.**
  - The main result is shown by a table in 9 (D03, D05, D12, D17, D19, D23, D25, D27, D28), by a figure in 7 (D04, D06, D07, D20, D21, D24, D26), and by both in 2 (D15, D22).
  - Across all 37 LNCS papers that is **22 table-led, 12 figure-led and 3 mixed**.
  - Per-cell significance marks appear in the new set in D03, D17, D19, D23, D25 and D28.
  - A page 1–3 teaser that is a mechanism or example appears in the new set in D05, D23 and D28.
- **Survey claim supported.** The survey says "No paper has a float on page 1" (`:44`). In the deep set only D29 (non-LNCS) has one.

### C.5 Draft 13 against the corpus
Measured on `C:/dev/oss-d13/publications/ecir/main.pdf` (16 pages; references start on p13, top).

| Draft 13 section (`main.tex` line) | Pages | Corpus norm |
|---|---|---|
| 1 Introduction (`main.tex:75`), including "We separate three questions" (`main.tex:82`) and 3 enumerated contributions with section pointers (`main.tex:86-91`) | 1.72 | Median 1.56. Contribution bullets with pointers match D08, D11, D23 and D27. The three questions are not labelled as RQs; 16 of 28 corpus papers label them. |
| 2 The Population Identity and Its Measurement (`main.tex:93`) | 1.31 | A method or definitions section; median 2.55 when separate. |
| 3 From the Default Start, Trained Rankers Miss the Prediction (`main.tex:118`) | 1.80 | A results section with a claim heading. Heading style is similar to D21's answer-bearing headings. |
| 4 What the Textbook Inverse Does (`main.tex:157`) | 1.14 | Analysis. |
| 5 What Post-Hoc Maps Recover (`main.tex:185`) | 1.01 | Analysis. |
| 6 The Registered Decision (`main.tex:199`) | 2.74 | Setup plus results of the registered test. The registration table (Table 2, `main.tex:205-206`) has **no counterpart in 28 papers**. |
| 7 Related Work (`main.tex:257`) | **0.28** | Below the deep-set minimum of 0.40; median 1.30. Late placement has a precedent in D19 (Best Paper 2026) and D22, but both give it 0.8 and 0.4 pages. |
| 8 Limitations (`main.tex:264`) | 0.77 | A standalone section in 1 of 28 papers (D14, 0.83 pages, combined with discussion). |
| 9 Conclusion (`main.tex:273`) | 0.76 | Median 0.74. |

Floats: 3 figures and 3 tables. Fig. 1 is on p5 and shows a result (`main.tex:124-125`). **There is no page 1–3 mechanism or example**, which both Best Papers in the deep set have (D18 p2, D19 p4).

---

## D. Assessment axes (fixed for later reviewers)

Official sources for this table:
- ECIR 2027 call: https://www.ecir2027.co.uk/call-for-full-papers
- ECIR 2020 reviewing guidelines: https://ecir2020.org/reviewing-guidelines/. This is the newest public ECIR review form I could find; the 2024–2027 forms are not public.

The internal form is `C:/dev/capsel_run_2026-09-24/panel_2026-09-25/rubric.md`.

| Axis | Official anchor (verbatim) | ECIR 2020 form item | Internal rubric item (`rubric.md` line) | What a reviewer checks for our paper |
|---|---|---|---|---|
| Originality | Call: "high-quality and original papers" | Significance: "Is it clear how this work differs from previous contributions and is related work adequately referenced?" | 1 ORIGINALITY (`rubric.md:13-14`) | How the paper differs from label-shift and prior-correction work and from class-weighting practice. At 0.28 pages, related work is the weak point (C.5). |
| Research quality / technical soundness | Call: "high-quality"; "state-of-the-art research" | Clarity: "Is the result section or are the proofs clear enough so that expert readers will understand them" | 2 RESEARCH QUALITY (`rubric.md:15`) | Theorem conditions; registered-test logic; draws versus single runs; the margin. |
| Contribution and significance | Call: "which makes, or has the potential to make, a significant contribution to the field" | Significance: "major breakthrough or an incremental advance? Are other people … likely to use these ideas or build on them?" | 3 SIGNIFICANCE / CONTRIBUTION (`rubric.md:16`) and 7 PAPER SIGNIFICANCE (`rubric.md:22`) | Whether practitioners can apply the audit recipe; whether the verdict generalizes beyond the settings studied. |
| Relevance to IR / interest to ECIR | Call topic lists: "Recommender systems …", "Evaluation research, including new metrics … and novel methods for the measurement and evaluation of … recommendation systems". The reproducibility call adds the desk-reject item "Lack of topical fit for ECIR". | Interest to Audience: "Will this paper attract the interest of ECIR 2020 attendees? Will it be intriguing and inspiring?" | 4 RELEVANCE (`rubric.md:17`) and 6 INTEREST (`rubric.md:21`) | The top-K recommender framing (as in D01) rather than a generic ML framing. |
| Clarity and organization | Call: "The title and abstract have to be representative of the paper content" (A8) | Paper Clarity: "Is the paper clearly written? Is it well-organized?" | 5 PAPER CLARITY (`rubric.md:20`) and 16 MISREADINGS (`rubric.md:34-35`) | Direction and sign readability; answer-bearing headings (D21). |
| Reproducibility | Not a full-paper criterion. The reproducibility-track "Availability" questions are the closest official wording: "Are the code and datasets … available to the reviewers at the time of review?"; "Are there discrepancies between what is described in the paper and what is available in the shared material?" | Paper Clarity: "… can reproduce the results (if applicable)?" | Inside 2 RESEARCH QUALITY ("reproducibility", `rubric.md:15`) and 17 SUPPLEMENT DEPENDENCE (`rubric.md:36-38`) | An anonymous repository link, with the paper standing on its own because there is no supplement field (A12). |
| Claim–evidence consistency | No explicit call wording. Nearest: the ACM "Policy on Plagiarism, Misrepresentation, and Falsification" cited in the call; A8, abstract representative of content. | Overall Evaluation: "provide the clear rationale for your recommendation"; "acceptance depends on its novel contribution, not perfection" | Covered by 2 (validity of evidence for each claim, `rubric.md:15`), 9 WEAKNESSES and 17. There is no dedicated item. | Each claim's evidence tier (T1–T4); registered versus unregistered; no causal wording for the start. |

- **The Overall scale is not confirmed.** The ECIR 2020 guidelines name "Overall Evaluation" and "Reviewer's confidence" but give no numeric scale. The rubric's −3 to +3 scale (`rubric.md:25-26`) is therefore still an assumption, as the 09-21 memory already says.
- **The Findings item** (`rubric.md:29`) is consistent with the call (A5).
- **The rubric's supplement statement is consistent with A12.** It says "The submission form of this conference has a single file field" (`rubric.md:7`). That rests on the author's 09-21 screenshot, not on the public call.

---

## Structural recommendations for our paper (ranked)

Every item uses existing results only; none needs a new number.

1. **Put the answer in the heading and the caption.**
   - Source: D21 (2026 Full), whose headings read "RQ1: Does knowing … improve …? (Yes)" and whose captions begin "RQ1: Yes, …". D24 closes each RQ with "we answer RQ1 affirmatively". D25 has a subsection titled "Answering the Research Questions".
   - Why: our verdicts are directional (twin ahead, arm ahead, within margin). Internal panels found most misreadings concern direction, sign or denominator (87 of 150, MEMORY `assessment-calibration`).
   - Draft 13's claim headings (`main.tex:118`) already do half of this. The next step is to number the questions of `main.tex:82` as RQ1–RQ3 and print each registered answer, in its tier's wording, in the heading or caption.
2. **Put a mechanism or worked example on page 2, before any definition.**
   - Sources: D18 (Best Paper 2025, p2), D05 (p2), D28 (p2), D23 (p2). D19 (Best Paper 2026) places a mechanism DAG on p4. None of the 37 LNCS papers puts a main-result plot on pages 1–3 (display survey `:54`).
   - Why: slippage is a gap between the promised shift and the realized shift. One matched twin with one label drawn on page 2 lets the reader see it before §2.
   - Draft 13 has none: Fig. 1 is a result on p5.
3. **Separate the contributions from the findings, and label the negative or boundary result as such.**
   - Sources: D13 (contribution bullets and findings bullets), D27 (a bullet that reads "We present a negative result …"), D08 (each contribution with a section pointer).
   - Why: our three contributions are an instrument, a bound and a registration (`main.tex:88-90`). The outcomes (the start as a boundary condition, the inverse's failure) have different evidence tiers and should not ride inside the contribution bullets.
4. **Add an out-of-scope sentence right after the contributions.**
   - Sources: D23 ("… left for future work"), D07 ("the attack itself does not constitute the main contribution").
   - Why: it pre-empts the two recurring reject handles, a causal reading of the start and a "new method" expectation. Wording must follow the project rule: the start is a boundary condition, never causal.
5. **Number the questions in parallel across introduction, setup and results.**
   - Sources: D15 (each RQ followed by "To answer RQk, we …"; methodology and results subsections in the same order), D02, D07, D27.
   - Why: every registered comparison (T1/T2) gets one findable home. This serves the clarity and claim–evidence axes.
6. **Show the noise floor and reference before the effect.**
   - Sources: D02 (seed-to-seed table as RQ1, before the perturbation results), D01 (red zero line with a caption reading rule), D09 (nominal α line in every panel).
   - Why: our single full-data runs (T3) and the draws of the registered tests need a visible reference (the margin band, the draw spread) before a reader judges an effect.
7. **Keep the theory short and pair it with its check.**
   - Sources: D24 (derivation, then RQs that test it), D10 ("theoretical validation" before "empirical validation"), D04 (a short "connection" subsection plus a synthetic check).
   - Why: our bound is small. The corpus shows a theory block of about 1–3 pages placed immediately before the experiment that tests its practical claim.
8. **Place a short descriptive analysis before the prescriptive part.**
   - Sources: D19 (Best Paper 2026: §3 analysis of positional bias, then the method), D25 (answer the RQs, then a mechanism analysis).
   - Why: this is the order draft 13 already follows (§3–§5, then §6). Keep it, but phrase §3–§5 as description (realized share, saturation), never as cause.
9. **Give related work at least 0.5 pages, even if it stays late.**
   - Sources: D19 (0.8 pp at §8) and D22 (0.4 pp at §5) are the only late-placement precedents; the corpus median is 1.3 pp.
   - Why: the ECIR 2020 form ties Significance to "Is it clear how this work differs from previous contributions". Draft 13 gives 0.28 pages (`main.tex:257`), below every paper surveyed.
10. **Keep limitations compact, or fold them into discussion.**
    - Sources: D14 ("Further Discussion and Limitations", 0.83 pp) and D12 (a limitations paragraph inside Discussion). 23 of 28 papers do not mention limitations at all.
    - Why: a registered paper needs its scope stated. Accepted practice is under one page, so draft 13's 0.77 pages is within norm. Merging the section with the out-of-scope sentence (item 4) would free space.
11. **Explain the registration once, in one sentence, with one compact display.**
    - Source: none. 0 of 28 papers cite a preregistration. Of the display survey's pitfalls this is closest to "codes defined only in the text" (`ecir_display_survey.md:338`).
    - Why: reviewers have no template for registration tables or R1–R5 codes. The paper must teach them in the fewest words, and print verdicts as words, not codes.
12. **Use the online appendix only for non-decisive material.**
    - Sources: D21 (online appendix on GitHub), D22 ("online appendix together with the code repository"), D11 (anonymous repository for 2 of 3 datasets).
    - Why: there is precedent for pointing to an anonymous repository. However, the call gives no supplement channel (A12), and the rubric asks reviewers to judge the 12 pages alone (`rubric.md:7-10`). Every claim a verdict depends on must be decidable in the body.

---

## Findings-track facts

- **What it is.**
  - ECIR 2027 call: "Some high-quality submissions not accepted as main papers may be invited to be published as findings papers."
  - ECIR 2024 preface: "for the first time a new 'Findings' track, which was offered to some full papers that were deemed to be solid, but which could not make the main conference track". The ECIR 2025 preface has the same wording.
  - ECIR 2026 preface: "an outlet for solid and well-executed work that could not be accommodated in the main track".
  - ECIR 2026 LinkedIn post: "high-quality submissions that narrowly missed the main track but deserve a place in the programme".
  - Sources: front-matter PDFs of Part I from link.springer.com (bfm:978-3-031-56027-9, bfm:978-3-031-88708-6, bfm:978-3-032-21289-4); https://www.linkedin.com/posts/ecir-conf_accepted-papers-activity-7407687390036692997-YH5-.
- **How papers get there.** Full-paper submissions are reviewed as full papers and invited by the chairs. There is no Findings submission, no separate call and no opt-in field (ECIR 2027 call, and calls-home, which lists no Findings deadline).
- **Can authors opt in or decline?** Opt-in: no mechanism is published. Declining an invitation: **not stated anywhere I could access.**
- **Volume.** 18 Findings papers in 2024, 11 in 2025 and 10 in 2026, against 57, 52 and 46 Full papers. Findings are 24%, 17% and 18% of the main-track papers printed.
- **Publication.** Findings appear in the same LNCS volumes, inside the "Full Papers" parts, with no label in the Springer tables of contents. They have the same length (median 15–17 pages including references).
- **Presentation.** ECIR 2026 lists "Findings – Oral presentation" (https://ecir2026.eu/programme/information-for-authors-of-accepted-papers).
- **Acceptance rates.** Full papers were accepted at 23% in 2024 and 2025 (prefaces). The 2026 preface gives no rate.
- **Topic tilt** (B.2, small n):
  - Evaluation-methodology papers were 5 of 10 Findings papers in 2026, against 6 of 46 Full papers.
  - Diagnostic papers were 6 of 11 Findings papers in 2025, against 9 of 52 Full papers.
  - The Findings papers in the deep set (D06, D07, D12, D22, D23) report significance tests less often: 1 of 5 (D23), against 14 of the 23 Full papers in the deep set. This is descriptive only; nothing here says why a paper went to Findings.

---

## Sources read
- C:/dev/capsel_run_2026-09-24/fable_stage1/packs/COMMON_RULES.md
- C:/dev/capsel_run_2026-09-24/displays_2026-09-25/ecir_display_survey.md
- C:/dev/capsel_run_2026-09-24/panel_2026-09-25/rubric.md
- C:/dev/oss-d13/publications/ecir/main.tex (section, label and caption lines; lines 75–92 in full)
- C:/dev/oss-d13/publications/ecir/main.pdf (headings, float and reference positions only)
- <home>/.claude/projects/c--dev-odds-shift-slippage/memory/ecir27-strategy-2026-09-21.md
- <home>/.claude/projects/c--dev-odds-shift-slippage/memory/ecir27-official-review-criteria.md
- https://www.ecir2027.co.uk/call-for-full-papers
- https://www.ecir2027.co.uk/calls-home
- https://www.ecir2027.co.uk/call-for-reproducibility-papers
- https://www.ecir2027.co.uk/call-for-short-papers
- https://www.ecir2027.co.uk/call-for-ir-for-good-papers
- https://www.ecir2027.co.uk/call-for-resource-papers
- https://www.ecir2027.co.uk/faqs
- https://ecir2026.eu/calls/call-for-full-papers
- https://ecir2025.eu/call-for-full-papers/
- https://ecir2020.org/reviewing-guidelines/
- https://www.springer.com/gp/computer-science/lncs/conference-proceedings-guidelines
- https://cms-resources.apps.public.k8s.springernature.io/springer-cms/rest/v1/content/27852130/data/Instructions%20for%20Authors%20PDF
- https://link.springer.com/conference/ecir
- https://link.springer.com/book/10.1007/978-3-031-56027-9 (and 978-3-031-56060-6, -56063-7, -56066-8, -56069-9, -56072-9)
- https://link.springer.com/book/10.1007/978-3-031-88708-6 (and 978-3-031-88711-6, -88714-7, -88717-8, -88720-8)
- https://link.springer.com/book/10.1007/978-3-032-21289-4 (and 978-3-032-21300-6, -21321-1, -21324-2)
- https://link.springer.com/book/10.1007/978-3-030-99736-6 and https://link.springer.com/book/10.1007/978-3-031-28244-7 (TOC only)
- https://link.springer.com/chapter/10.1007/… (194 public chapter pages, abstracts and author metadata only)
- https://link.springer.com/content/pdf/bfm:978-3-031-56027-9/1, bfm:978-3-031-88708-6/1, bfm:978-3-032-21289-4/1 (front matter, prefaces)
- https://www.ecir2024.org/accepted-papers/
- https://ecir2025.eu/accepted-papers/
- https://ecir2026.eu/programme/accepted-papers
- https://ecir2026.eu/programme/information-for-authors-of-accepted-papers
- https://irlab.science.uva.nl/2026/03/31/best-paper-award-at-ecir-2026/
- https://www.linkedin.com/posts/ecir-conf_accepted-papers-activity-7407687390036692997-YH5-
- http://export.arxiv.org/api/query (title lookups only)
- Full-text open-access PDFs:
  - arXiv 2401.08444, 2307.13165, 2401.13434, 2305.03954, 2401.08267, 2401.04842, 2401.13823, 2501.03930, 2501.06362, 2502.15025, 2406.14117, 2503.09899, 2412.18768, 2403.06402, 2604.03642, 2601.11412, 2601.13227, 2602.02516, 2601.17359, 2601.17500, 2603.24218, 2602.10833, 2111.13057
  - https://downloads.webis.de/publications/papers/bevendorff_2024a.pdf, froebe_2025c.pdf, froebe_2023a.pdf
  - https://web-ainf.aau.at/pub/jannach/files/Conference_ECIR_2025.pdf
  - https://repository.ubn.ru.nl/bitstream/handle/2066/331470/331470.pdf

## Sources NOT read
- dblp (https://dblp.org/db/conf/ecir/, including its search API): BLOCKED by an Anubis anti-bot challenge; not bypassed.
- EasyChair ECIR 2027 submission form and topic list: NOT ACCESSED (login required). The single-Paper-field fact rests on the 2026-09-21 author screenshots.
- ECIR 2024–2027 PC review forms: NOT ACCESSED (not public). The ECIR 2020 form is used as the reference.
- https://www.dei.unipd.it/~ferro/papers/2025/ECIR2025-DFF.pdf (*Measuring Actual Privacy …*): BLOCKED (connection refused).
- *Reducing Human Effort … Stratified Sampling*, *When Reducing Representations Improves Performance*, *Semantically Proportioned nDCG*: NOT ACCESSED (no open-access full text; Springer and ResearchGate were not scraped).
- The claim from a search snippet that *When Reducing Representations …* received an ECIR 2026 Best Paper honourable mention: NOT VERIFIED; no ECIR 2026 awards page was found.
- Springer paywalled chapter full texts: deliberately not accessed.
- Draft 13 supplement, fx_text.tex, mock PDFs, briefing units, prereg/ and deviations: not needed for this corpus task; NOT READ.

## Forbidden areas
None were opened, listed or grepped:
- `C:/dev/capsel_run_2026-09-24/fx_results/`
- `fx_logs/` (JSON files and `analysis_*.log`)
- `fx_display_real_partial/`
- `G:/…/transfer/eb_results/factorial/`
- `C:/dev/msc-thesis/experiments/**factorial*`

Near-misses:
- The session scratchpad holds files from another agent (`build_claims*.py`, `macros*`, `raw.txt`, `schema.py`, `prose_head.md`). I did not open them.
- In draft 13, `main.tex` holds only macro names (for example `\FxKeepVerdict`) and `\IfFileExists{../shared/figures/factorial_numbers.tex}` (`main.tex:31`). I did not open the numbers file.
- No external query contained a local path, a project author name or private material. Queries were public paper titles, public URLs and generic ECIR terms only.

## Confidence
Medium. Parts A and B come from primary sources and are complete. The deep-survey structure is machine-extracted (±0.2 page) with manual checks of the key passages. The topic tags are one annotator's judgment from abstracts.

## Biggest concern
The venue has no precedent for what our paper is. Across 28 accepted ECIR full or Findings papers, none cites a preregistration. Only one paper in 194 sits in our exact niche (evaluation methodology × recommender × top-K). Evaluation and diagnostic papers are over-represented in Findings: 5 of 10 in 2026 and 6 of 11 diagnostic papers in 2025. Reviewers will therefore read the registration machinery as unfamiliar overhead, not as rigour, unless the paper teaches it in one sentence and prints verdicts as plain answers. The most likely outcome of a correct but code-heavy presentation is a Findings invitation, not a main-track acceptance. The redesign should spend its pages on:
- the page-2 mechanism example;
- answer-bearing RQ headings;
- related work of at least half a page.

It should spend fewer pages on registration bookkeeping, which can live in an anonymous-repository appendix as D11, D21 and D22 do, provided every decisive claim stays checkable in the 12 pages.

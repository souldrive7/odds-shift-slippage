# Annotation schema for the bilingual briefing (draft 13)

Write ONE JSON file per chunk: {"units": [...]} in reading order. Every *_ja field is natural Japanese written for the author.

unit = {
 "id": "U01",                       // U-numbers in reading order across the whole paper; the chunk brief gives the range
 "section": "Abstract | 1 Introduction | ... | Fig. 2 caption | Table 3",
 "kind": "abstract | paragraph | contribution | statement | caption | table",
 "page": 1,
 "title_ja": "a short Japanese heading of what the unit does (5-15 characters)",
 "point_ja": "the unit's point, 1-2 sentences",
 "serves": ["originality" | "quality" | "significance" | "relevance" | "clarity"],   // the ECIR criteria this unit mainly supports
 "scores": {"originality": 1-5 or null, "quality": 1-5 or null, "significance": 1-5 or null, "relevance": 1-5 or null, "clarity": 1-5},
 "score_notes_ja": {"quality": "why this score, one sentence", ...},   // only for criteria that are scored
 "registered": true | false,         // does it contain registered sentences (\Fx... macros)?
 "evidence": ["registered" | "single run" | "descriptive" | "chosen after the results" | "hypothetical (mock)" | "theory" | "literature" | "none"],
 "risks_ja": ["a reviewer objection this unit invites, with the criterion it would hurt"],
 "fix_ja": "the one change that would raise the weakest score, or ''",
 "sentences": [
   {"en": "the English sentence as printed (macros expanded as in the PDF)",
    "ja": "a faithful Japanese translation",
    "role": "claim | evidence | definition | method | registered | signpost | limitation | citation | caption",
    "clarity": 1-5,
    "issue_ja": "what a reviewer may stumble on, or ''"}
 ]
}

Scoring scale (the ECIR review form, calibrated): 3 = what a typical accepted full paper does at this point; 2 = below that;
4 = better than a typical accepted paper; 5 = exemplary; 1 = damaging. Score as a careful, typical ECIR reviewer: neither
harsher nor kinder than the text warrants. Score a unit only on criteria it bears on (null otherwise); clarity always.
The factorial's results in the PDF are HYPOTHETICAL (mock fill): judge how the text presents them, not the outcome.

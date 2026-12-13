# Paper 2: "Does a Class Weight Pay?"

Sources of the arXiv preprint *Does a Class Weight Pay? A Matched-Twin Audit of Weighted Configurations in Boosted
One-vs-Rest Top-K Ranking* (Akifumi Goto, Graduate School of Data Science, Shiga University).

- `main.tex`, `fx_text.tex`: the main text (Springer `llncs`). Every result number is a generated macro from
  `../shared/figures/`.
- `supplement.tex`, `supplement.pdf` (tracked): the supplement cited as "Supp." in the main text. It is not uploaded
  to arXiv; the main text links to this repository. Wide tables are set at their natural size and scaled down only
  where they exceed the column or 0.8 of the text height (the `fittab` environment).
- `make_arxiv.sh`: builds `main.pdf` and `supplement.pdf` and packs `arxiv_upload.tar.gz` (flat paths, `main.bbl`
  included, comments stripped, `00README.json` naming `main.tex`). It fails on LaTeX errors, undefined references,
  overfull lines, oversize floats and leftover placeholders. `main.pdf` and the tarball are ignored by git.

Build (TeX Live or MiKTeX with `llncs`, `acmart` and the Libertine fonts):

    bash publications/arxiv-audit/make_arxiv.sh

The registered analysis plans and their dated order are in `../../prereg/` and in Supplement Table S-P.

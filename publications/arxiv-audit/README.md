# arXiv version of "Does a Class Weight Pay?"

Derived from `../ecir/main.tex` and `../ecir/supplement.tex` at release-b6 (`ea35879`). The body text is unchanged;
the differences are the author block (Graduate School of Data Science, Shiga University), the code link
(https://github.com/souldrive7/odds-shift-slippage), a title footnote that relates the paper to arXiv:2609.13810,
and the supplement's references to the public repository.

Layout changes in `supplement.tex` only (no number or sentence changed): every table is set at its natural size and
scaled down only where it is wider than its column or taller than 0.8 of the text height (the `fittab` environment;
the former fixed `\resizebox{\textwidth}` calls, which also enlarged narrow tables, are removed); `[H]` floats became
`[!htbp]` so no float runs off a page. `make_arxiv.sh` fails on any overfull line or oversize float. Build with the
Libertine fonts acmart expects (MiKTeX installs them on demand; TeX Live: `texlive-fonts-extra`).

- `supplement.pdf` (tracked): the supplement cited as "Supp." in the main text. It is not uploaded to arXiv.
- `main.pdf` and `arxiv_upload.tar.gz` (ignored by git): the main text and its arXiv upload bundle.

Build both and pack the bundle:

    bash publications/arxiv-audit/make_arxiv.sh

The bundle has flat paths, includes `main.bbl`, and its `00README.json` names `main.tex` as the top-level file.

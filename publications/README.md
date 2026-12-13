# Paper versions

Two papers share one set of generated inputs. Every result number in every version is a macro from
`shared/figures/numbers.tex` (or another generated macro file in `shared/figures/`), and every table body
and figure comes from `shared/figures/`; the gate `shared/verify_numbers.py` scans all versions and fails
on any hand-typed result number or undefined macro.

| Directory | Paper | Format | Status |
|---|---|---|---|
| `arxiv/` | Paper 1, *Odds-Shift Slippage in One-vs-Rest Rankers* (arXiv:2609.13810, cs.IR, cross-list cs.LG) | acmart `sigconf,nonacm`; supplement as an ancillary PDF | released (tag `v0.4.1`) |
| `arxiv-audit/` | Paper 2, *Does a Class Weight Pay? A Matched-Twin Audit of Weighted Configurations in Boosted One-vs-Rest Top-K Ranking* | Springer `llncs`; supplement `arxiv-audit/supplement.pdf` (acmart) | arXiv preprint |
| `ibis/` | Japanese poster build helper (`make_ibis.py`) | -- | helper |

## What lives where

```
shared/
  make_tables.py        artifacts/results/canonical/*.json -> figures/numbers.{tex,json}, figures/tab_*.tex
  make_fig1.py          figures/fig1_decomposition_mechanism.pdf   (loss waterfall + step budget)
  make_fig_regime.py    figures/fig2_inversion_regime.pdf          (when the inversion pays)
  make_fig_mulan.py     figures/fig3_mulan_collapse.pdf            (11 MULAN datasets x 5 learners)
  make_fig2.py          figures/fig2_shift_vs_lnw.pdf              (supplement Fig. S1)
  make_fig_regime_twin.py figures/fig2_inversion_twin_ecir.pdf     (realized shift against the same-cap reference)
  --ecir                on make_fig1/make_fig_regime/make_fig_mulan: the LNCS-width variants (fig*_ecir.pdf) paper 2 uses
  figures/fig0_schematic.tex   data-free TikZ schematic (paper 1 only)
  verify_numbers.py     the number gate, run over every */main.tex and */supplement.tex
arxiv/        main.tex supplement.tex make_bundle.sh     (bundle: arxiv_upload.tar.gz, flat paths)
arxiv-audit/  main.tex supplement.tex supplement.pdf fx_text.tex make_arxiv.sh   (bundle: arxiv_upload.tar.gz)
```

The `*_ecir` suffix in figure and macro file names marks the LNCS-width variants; it names a layout, not a venue.
Paper 2's tables, figures and macros are written by the `scripts/make_*.py` generators from
`artifacts/results/factorial/` and the other result folders (`REPRODUCE.md`).

Each `main.tex` reads the shared inputs through two relative paths set in its preamble:
`\graphicspath{{../shared/}}` for figures and `\inputbody{figures/...}` for table bodies (a TeX
primitive `\input`, because the LaTeX `\input{...}` form runs file hooks that break inside `tabular`).
The bibliography is `../../tex/bibliography/references.bib` for all versions.

## Build

```bash
python publications/shared/verify_numbers.py          # regenerates numbers/tables, then checks every version
cd publications/arxiv && bash make_bundle.sh            # paper 1: PDF, supplement and arXiv tarball
cd ../arxiv-audit && bash make_arxiv.sh                 # paper 2: main.pdf, supplement.pdf and arXiv tarball
```

`make_arxiv.sh` fails on undefined references, on any overfull line or oversize float, and on leftover
placeholders; it strips comments from the uploaded `main.tex` and compiles the packed copy standalone as a check.

## AI-tool use

AI tools (Claude, Codex) were used for coding, language editing and manuscript review; every analysis, number
and citation was produced or verified by the author. Commit trailers that name an AI tool record that use;
they do not denote authorship.

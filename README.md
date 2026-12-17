# The Second Anthology

Forty self-contained papers on the web3 space, written from first principles, plus companion papers, reviews, the series plan, errata and the code behind every computation.

- `papers/` the forty papers (Markdown)
- `companions/` companion papers G1, S1, G2, C1 and the reviews
- `code/` one folder per paper: the script and its `output.txt`
- `PLAN.md`, `errata.md` the plan of the series and its corrections
- `docs/` the built website, served by GitHub Pages

## Rebuilding the site

Needs pandoc 3 and Python 3 with PyYAML:

    python3 build.py

This rewrites `docs/`. Commit it and Pages republishes. Set `SITE_REPO=owner/name` if the repository is not `idl3o/second-anthology` (used for the "Markdown source" links).

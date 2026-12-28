# checks/ (teacher only)

These files are not study material. They exist so that every number in the notes can be trusted.

- `run_all.py` runs every checking script and prints PASS/FAIL.
- `unit01_…py` to `unit08_…py` recompute each worked example and practice numerical in that unit, with `assert` lines that fail if a value in the notes is wrong.
- `pyq_numericals.py` recomputes every past-paper numerical.
- `dmlib.py` holds the shared helpers (Apriori, k-means, statistics, distances).
- `figures.py` + `figures.css` draw the 23 figures and step-through animations on the website (Apriori, FP-tree, k-means, DBSCAN, PageRank and more) from the same data the unit scripts check, and assert every number they show. A `<!-- fig:name -->` line in a unit's notes places a figure.
- `build_site.py` + `site_template.html` turn the Markdown notes into the one-page study website `docs/index.html`, which GitHub Pages serves.

Run from the repository root: `python checks/run_all.py`.

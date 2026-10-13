# Validation boundary

Publication checks (2026-10-13 JST): clean independent CPython 3.12.14 environment and the unchanged B2-F1 evaluator. Baseline Flask 2.2.2 / Werkzeug 2.3.8 exit 0; only Werkzeug changed with --no-deps to 3.0.0, evaluator exit 1 with expected url_quote ImportError; rollback to 2.3.8 exit 0. One publication smoke per phase, not three new independent reproductions or formal repair runs. Remaining runtime cases were not rerun. Manifest contains five historical cases. Formal Week 2 runs = 0. Original issue/discussion-derived P1/T1 evaluator code is withheld.

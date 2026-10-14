# Validation boundary

Publication checks (2026-10-13 JST): clean independent CPython 3.12.14 environment and the unchanged B2-F1 evaluator. Baseline Flask 2.2.2 / Werkzeug 2.3.8 exit 0; only Werkzeug changed with --no-deps to 3.0.0, evaluator exit 1 with expected url_quote ImportError; rollback to 2.3.8 exit 0. One publication smoke per phase, not three new independent reproductions or formal repair runs. Remaining runtime cases were not rerun. Manifest contains five historical cases. Formal Week 2 runs = 0. Original issue/discussion-derived P1/T1 evaluator code is withheld.

## Final archive checks — 2026-10-14

B2-F1 baseline evaluator: observed exit 0, expected observation matched; evaluator CLI help and Python syntax checks. No new changed/rollback benchmark, no historical benchmark repetition, and no Formal Week 2 runs.

All retained executable/Skill source bytes match the previously reviewed public commit. Python files were parsed without writing bytecode. The complete public file set, staged changes and release attachments are scanned for prohibited files, private paths, credentials and non-public links. No newly generated test data, dependency implementations or local logs are bundled. SHA256SUMS covers repository payload and the file manifest; the archive checksum is attached to the GitHub Release.

Five frozen cases have public metadata; only three authorized evaluators are included. P1 and B2-T1 evaluators remain withheld pending redistribution permission. Formal Week 2 runs = 0. No automated repair or commercial-product validation is claimed.

The previous file manifest used Windows CRLF bytes for `evaluators/starlette/conftest.py`, `evaluators/starlette/test_testclient.py`, `licenses/STARLETTE-BSD-3-Clause.txt`. Those hashes were verified after exact LF-to-CRLF conversion. This release corrects the manifest to actual Git blob / ZIP bytes; source content is unchanged.

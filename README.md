# Agent maintenance benchmark — final research archive

## FINAL ARCHIVE RELEASE — v0.1.0

This is the final archive of the currently completed public scope, dated 2026-10-14. It does not imply future maintenance, production maturity, commercial validation, or renewed development.

Five frozen cases have public metadata; only three authorized evaluators are included. P1 and B2-T1 evaluators remain withheld pending redistribution permission. Formal Week 2 runs = 0. No automated repair or commercial-product validation is claimed.

See CHANGELOG.md, RELEASE_NOTES.md, RELEASE_ASSETS.md, PUBLIC_FILE_MANIFEST.json and SHA256SUMS for release scope, validation and integrity records.

This small collection preserves five real dependency failures and the boundaries of their original experiments. It is a benchmark publication, with **Formal Week 2 runs = 0**. It does not contain an automated repair agent or repair-effectiveness results.

## Cases

| Case | Changed dependency | Historical observation | Public evaluator |
|---|---|---|---|
| S1 | HTTPX 0.26.0 → 0.28.0 with Starlette 0.36.3 | Removed `app` argument | BSD-licensed upstream TestClient slice |
| P1 | pydantic-settings 2.12.0 → 2.13.0 | Nested environment regression | Withheld; adapted issue snippet permission unresolved |
| B2-T1 | Click 8.1.8 → 8.2.0 with Typer 0.15.3 | Help rendering signature drift | Withheld; discussion example permission unresolved |
| B2-F1 | Werkzeug 2.3.8 → 3.0.0 with Flask 2.2.2 | Removed `url_quote` import | Local Flask request and unaffected control |
| B2-W1 | W&B 0.25.1 → 0.26.0 with Protobuf 6.32.0 | Generated-code/runtime incompatibility | Import evaluator |

Week 1 recorded three independent changed-state processes and successful rollback for each frozen case. Historical counts are distinct from this release's checks in VALIDATION.md. Only legally separable materials are included; raw logs, issue bodies, environments, wheels, and local account information are excluded.

## Minimal reproduction

Use a disposable Python 3.12 virtual environment. This example reproduces B2-F1:

```sh
python -m venv .venv
# Activate .venv.
python -m pip install -r requirements-b2-f1.txt
python evaluate.py B2-F1 --phase baseline
python -m pip install --no-deps werkzeug==3.0.0
python evaluate.py B2-F1 --phase changed
python -m pip install --no-deps werkzeug==2.3.8
python evaluate.py B2-F1 --phase rollback
```

`evaluate.py` checks an already prepared environment; it never installs dependencies or repairs source. An expected dependency failure is reported as a matched observation, not a repair PASS. To independently repeat the original changed state, run that phase in three fresh processes.

For S1 install `starlette[full]==0.36.3`, pytest, trio, `httpx==0.26.0`, `anyio==4.3.0`, and `python-multipart==0.0.9`; run `evaluate.py S1 --phase baseline`, upgrade only HTTPX to 0.28.0 with `--no-deps`, then run changed and rollback phases. The original ancillary packages were not fully locked, so future resolution may differ. The evaluator and its BSD license are preserved.

For B2-W1 on Windows x64/Python 3.12 install wandb 0.25.1 and protobuf 6.32.0, evaluate the baseline, change only wandb to 0.26.0 with `--no-deps`, and evaluate the changed state. Retain the remaining dependency inventory and restore 0.25.1. The original wheel hashes are in manifest.json. This case is platform-specific and was not newly run for publication.

P1 and B2-T1 metadata, pins and public anchors are available in manifest.json. Their original evaluator code is deliberately excluded pending redistribution permission; this release does not claim those two cases are executable out of the box. There are no new formal benchmark results.

See RIGHTS.md and THIRD_PARTY.md. Questions and reproduction reports are welcome in [Issues](https://github.com/laolao-dev/agent-maintenance-benchmark/issues).

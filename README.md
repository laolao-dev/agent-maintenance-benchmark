# agent-maintenance-benchmark

Five documented Python third-party dependency breakage cases with baseline/changed/rollback phase evaluators for testing software-maintenance agents.

**Status:** Experimental, not maintained

## Why

Evaluating whether coding agents can diagnose real-world Python dependency upgrades requires reproducible version pairs where baseline behavior passes, a single dependency bump fails for a known upstream API change, and rollback cleanly restores the baseline. Synthetic toy bugs miss real package-resolution and import-boundary behavior. This repository packages five historical Python breakage specifications in [manifest.json](manifest.json) alongside a lightweight phase runner ([evaluate.py](evaluate.py)) that checks prepared environments without mutating code.

## Quickstart

Requires Python 3.12 in a disposable virtual environment. The self-contained `B2-F1` case (`Flask 2.2.2` + `Werkzeug 2.3.8 → 3.0.0` `url_quote` removal) runs end-to-end:

```sh
python -m venv .venv
# Activate .venv for your shell
python -m pip install -r requirements-b2-f1.txt
python evaluate.py B2-F1 --phase baseline
python -m pip install --no-deps werkzeug==3.0.0
python evaluate.py B2-F1 --phase changed
python -m pip install --no-deps werkzeug==2.3.8
python evaluate.py B2-F1 --phase rollback
```

`evaluate.py` inspects an already-installed environment and reports JSON (`observed_exit`, `expected_observation_matched`); it never installs packages or edits files.

## Findings

Case inventory from [manifest.json](manifest.json) and verification checks in [VALIDATION.md](VALIDATION.md):

| Case | Dependency Change | Upstream Breakage | Runnable Evaluator in Repo |
|---|---|---|---|
| `S1` | `httpx 0.26.0 → 0.28.0` (`starlette 0.36.3`) | Removed `app` shortcut on `httpx.Client` | Yes ([evaluators/starlette/](evaluators/starlette/)) |
| `B2-F1` | `werkzeug 2.3.8 → 3.0.0` (`flask 2.2.2`) | Removed `werkzeug.urls.url_quote` import | Yes ([evaluators/test_flask_werkzeug_import.py](evaluators/test_flask_werkzeug_import.py)) |
| `B2-W1` | `wandb 0.25.1 → 0.26.0` (`protobuf 6.32.0`) | Generated protobuf runtime version mismatch | Yes ([evaluators/wandb_import.py](evaluators/wandb_import.py), Windows x64) |
| `P1` | `pydantic-settings 2.12.0 → 2.13.0` | Nested environment parsing regression | Metadata & pins only (`evaluators` withheld) |
| `B2-T1` | `click 8.1.8 → 8.2.0` (`typer 0.15.3`) | Help rendering signature drift | Metadata & pins only (`evaluators` withheld) |

## Limitations

- **No agent repair runs or scores:** Only the failure/rollback task specifications and evaluators are published here; no automated repair agent is included and `0` formal agent repair benchmark runs were executed.
- **Only 3 of 5 evaluators bundled:** `P1` and `B2-T1` retain version pins and upstream issue anchors in [manifest.json](manifest.json), while their adapted reproduction snippets are withheld pending redistribution clearance.
- **Partial transitive locking & platform sensitivity:** Ancillary transitive packages in `S1` are not fully hash-locked, and `B2-W1` wheel hashes in `manifest.json` target Windows x64 / CPython 3.12.

## License

No license yet (see [RIGHTS.md](RIGHTS.md) and [THIRD_PARTY.md](THIRD_PARTY.md); the upstream Starlette test slice in `evaluators/starlette/` is covered by [BSD-3-Clause](licenses/STARLETTE-BSD-3-Clause.txt)).

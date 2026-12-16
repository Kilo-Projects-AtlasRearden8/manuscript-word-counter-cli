# STATUS

## What was built

`manuscript-word-counter-cli` — a local-first Python CLI (package `mwc`) that
counts words, pages, and reading time for manuscript files, stores each result
in local JSON, and exports all records to CSV. Intended user: Dylan Asdale /
Asdale Dynamics, LLC, for book manuscripts written locally in Markdown.

## Files

- `idea.md` — problem framing and VERDICT: BUILD
- `mwc/__init__.py` — package marker, version 1.0.0
- `mwc/__main__.py` — enables `python3 -m mwc`
- `mwc/cli.py` — argparse CLI: `count`, `list`, `export`
- `mwc/counting.py` — word/page/reading-time logic
- `mwc/storage.py` — local JSON storage and CSV export
- `tests/test_counting.py` — pytest tests for count logic
- `pyproject.toml` — project metadata, `mwc` console script, pytest config
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` — usage with copy-paste commands, Asdale Dynamics credit
- `.gitignore` — excludes `.mwc_store/`, caches, venv
- `STATUS.md` — this file

## How to run

```bash
python3 -m mwc count chapter1.md
python3 -m mwc list
python3 -m mwc export manuscript_counts.csv
```

Or install the console script:

```bash
pip install .
mwc count chapter1.md
```

## Verification results

- `python3 -m pytest -q`: 6 passed (all count logic tests pass offline)
- CLI end-to-end smoke test: `count`, `list`, and `export` all ran correctly
  against a sample Markdown file; JSON records written to `.mwc_store/`, CSV
  produced with correct header and rows
- `python3 -m mwc --version`: `mwc 1.0.0`

## Known gaps

- Counts are keyed by absolute file path; moving or renaming a manuscript file
  creates a new record rather than updating the old one.
- Page estimate uses a fixed 250 words per page; no per-font or per-layout
  calibration yet.
- Reading time uses a fixed 250 words per minute; no per-user speed setting yet.
- No packaging artifacts beyond `pyproject.toml`; install with `pip install .`.

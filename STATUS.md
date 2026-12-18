# STATUS — EOB Tracker CLI

## What was built

A small, local-first Python CLI for logging Explanation of Benefits (EOB) statements, built for Asdale Dynamics, LLC.

Files:
- `eob_tracker.py` — CLI with three commands: `add`, `list`, `summary`. Stores provider, date, allowed amount, paid amount, and patient responsibility in a local JSON file (`eobs.json` by default, overridable with `--storage` or the `EOB_TRACKER_STORAGE` environment variable). Amounts are rounded to cents; dates validated as `YYYY-MM-DD`; each entry gets an incrementing ID. `--storage` defaults consistently to `eobs.json`.
- `tests/test_eob_tracker.py` — 10 pytest tests covering round-trip storage, incrementing IDs, summary totals, empty storage, missing file, money formatting, list/summary output, and amount rounding. No external dependencies (stdlib only).
- `README.md` — plain English, beginner-friendly, step-by-step usage with copy-paste commands, example output, field reference table, test instructions, license, and disclaimer. Credits Asdale Dynamics, LLC.
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`.
- `idea.md` — problem/who/today/alternatives/why this wins/verdict (Step 0). VERDICT: BUILD.
- `.gitignore` — excludes `__pycache__`, bytecode, and env files.
- `STATUS.md` — this file.

No `.github/workflows`, no secrets, no API keys, no personal data, no stubs or TODOs.

## How to run

```bash
# Add a statement (provider, date YYYY-MM-DD, allowed, paid, patient responsibility)
python3 eob_tracker.py add "Example Lab" 2026-01-05 200.00 150.00 50.00

# List all statements
python3 eob_tracker.py list

# Show totals
python3 eob_tracker.py summary

# Use a different storage file
EOB_TRACKER_STORAGE=/tmp/eobs.json python3 eob_tracker.py add "Clinic" 2026-02-10 120.00 90.00 30.00
EOB_TRACKER_STORAGE=/tmp/eobs.json python3 eob_tracker.py summary
```

## Verification results

- `python3 -m pytest` — 10 passed, 0 failed (offline, stdlib only)
- CLI smoke test — `add`, `list`, and `summary` all ran correctly with output matching the README examples
- README Usage section contains copy-paste commands (required by quality gate)
- LICENSE copyright line verified exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README credits Asdale Dynamics, LLC

## Known gaps

- Amounts use Python `float` rounded to cents rather than `decimal.Decimal`; fine for a small personal paperwork tool, not for formal accounting.
- No `delete` or `edit` command; remove the storage file or edit `eobs.json` directly to correct entries.
- Default storage is `eobs.json` in the current working directory; use `EOB_TRACKER_STORAGE` or `--storage` to keep data elsewhere.
- No duplicate detection for the same provider/date/amount.

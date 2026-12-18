# EOB Tracker CLI

A tiny, local-first command line tool for logging Explanation of Benefits (EOB) statements. Record the provider, date, allowed amount, amount paid by the insurer, and patient responsibility, then get a summary of what you owe. All data stays in a local JSON file on your machine — no account, no cloud, no subscription.

Built and maintained by Asdale Dynamics, LLC (Indiana), beginner-friendly tools and plain-English guides. See https://dylanasdale.github.io.

## Usage

Run with Python 3. No installation required.

Add an EOB statement:

```bash
python3 eob_tracker.py add "Example Lab" 2026-01-05 200.00 150.00 50.00
```

List all stored statements:

```bash
python3 eob_tracker.py list
```

Show totals (allowed, paid by insurer, patient responsibility):

```bash
python3 eob_tracker.py summary
```

Use a different storage file (default is `eobs.json` in the current folder):

```bash
EOB_TRACKER_STORAGE=/tmp/eobs.json python3 eob_tracker.py add "Example Clinic" 2026-02-10 120.00 90.00 30.00
EOB_TRACKER_STORAGE=/tmp/eobs.json python3 eob_tracker.py summary
```

Example output:

```
Added EOB 1: Example Lab on 2026-01-05 (allowed $200.00, paid $150.00, patient responsibility $50.00)

ID  Date        Provider                  Allowed     Paid    Responsibility
---- ---------- ------------------------ ---------- -------- ----------------
1    2026-01-05 Example Lab              $200.00    $150.00 $50.00

EOB Tracker Summary
Total entries:        1
Total allowed:        $200.00
Total paid by insurer: $150.00
Patient responsibility: $50.00
```

## Fields

- `provider` — the provider or facility name (for example "Example Lab" or "City Physical Therapy")
- `date` — statement date in `YYYY-MM-DD` format
- `allowed` — allowed amount the insurer recognizes
- `paid` — amount the insurer paid
- `responsibility` — patient responsibility (what you owe)

Amounts are stored in dollars and rounded to cents.

## Tests

Run the test suite offline with pytest:

```bash
python3 -m pytest
```

or:

```bash
pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Disclaimer

This tool organizes paperwork only. It is not medical advice and not a substitute for professional billing or insurance guidance.

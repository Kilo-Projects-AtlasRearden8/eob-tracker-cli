# EOB Tracker CLI

A small, local-first command line tool for logging Explanation of Benefits (EOB) statements.

An EOB is the paperwork your insurance company sends after you get care. It shows what the provider charged, what the insurance allowed, what the insurance paid, and — most importantly — what you still owe. It's easy to lose track of these, especially when you're juggling several providers. This tool helps you keep them in one place and see, at a glance, what you're responsible for paying.

All your data stays on your own computer in a plain JSON file. There's no account to create, no cloud service, and no subscription. You own your data.

Built and maintained by Asdale Dynamics, LLC (Indiana), a beginner-friendly AI education and practical tools company. See https://dylanasdale.github.io.

## What you'll need

- Python 3 (already installed on most Mac and Linux computers)
- A few minutes — no installation required

## Usage

Add an EOB statement. Tell the tool the provider, the date on the statement, the allowed amount, what the insurance paid, and what you owe:

```bash
python3 eob_tracker.py add "Example Lab" 2026-01-05 200.00 150.00 50.00
```

You should see something like:

```
Added EOB 1: Example Lab on 2026-01-05 (allowed $200.00, paid $150.00, patient responsibility $50.00)
```

List all your stored statements:

```bash
python3 eob_tracker.py list
```

Example output:

```
ID   Date         Provider               Allowed    Paid     Responsibility
----------------------------------------------------------------------------
1    2026-01-05   Example Lab            $200.00    $150.00  $50.00
```

See your totals — how much was allowed in total, how much insurance paid, and how much you still owe:

```bash
python3 eob_tracker.py summary
```

Example output:

```
EOB Tracker Summary
Total entries:        1
Total allowed:        $200.00
Total paid by insurer: $150.00
Patient responsibility: $50.00
```

Use a different storage file (handy for testing, or to keep your data in a specific folder):

```bash
EOB_TRACKER_STORAGE=/tmp/eobs.json python3 eob_tracker.py add "Example Clinic" 2026-02-10 120.00 90.00 30.00
EOB_TRACKER_STORAGE=/tmp/eobs.json python3 eob_tracker.py summary
```

By default, your statements are saved in a file called `eobs.json` in the folder where you run the command.

## What each field means

| Field | What it is | Example |
|-------|------------|---------|
| `provider` | The provider or facility name | "Example Lab" or "City Physical Therapy" |
| `date` | The date on the EOB statement | `2026-01-05` (YYYY-MM-DD format) |
| `allowed` | The amount your insurer allows for the service | `200.00` |
| `paid` | The amount your insurer actually paid | `150.00` |
| `responsibility` | The amount you owe (patient responsibility) | `50.00` |

Amounts are stored in dollars and rounded to the nearest cent.

## Run the tests

This project includes an automated test suite. You can run it offline — no internet connection needed:

```bash
python3 -m pytest
```

If you don't have pytest, you can install it with:

```bash
pip install pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Disclaimer

This tool helps you organize paperwork. It is not medical advice, and it's not a substitute for professional billing or insurance guidance. If you have questions about a specific bill, contact your provider or insurer directly.

"""EOB Tracker CLI.

Log Explanation of Benefits statements locally: provider, date, allowed
amount, amount paid, and patient responsibility. Data lives in a local JSON
file. Prints a summary of what the patient owes.

Copyright (c) 2026 Asdale Dynamics, LLC
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

DEFAULT_STORAGE = Path("eobs.json")
DATE_FORMAT = "%Y-%m-%d"


def storage_path():
    return Path(os.environ.get("EOB_TRACKER_STORAGE", DEFAULT_STORAGE))


def load_eobs(path):
    path = Path(path)
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        return []
    return data


def save_eobs(path, eobs):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(eobs, handle, indent=2)
        handle.write("\n")


def next_id(eobs):
    if not eobs:
        return 1
    return max(int(entry.get("id", 0)) for entry in eobs) + 1


def parse_date(value):
    try:
        datetime.strptime(value, DATE_FORMAT)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "invalid date: %r (expected YYYY-MM-DD)" % value
        )
    return value


def parse_amount(value):
    try:
        amount = round(float(value), 2)
    except (TypeError, ValueError):
        raise argparse.ArgumentTypeError("invalid amount: %r" % value)
    if amount < 0:
        raise argparse.ArgumentTypeError("amount must not be negative: %r" % value)
    return amount


def add_eob(path, provider, date, allowed, paid, responsibility):
    allowed = round(float(allowed), 2)
    paid = round(float(paid), 2)
    responsibility = round(float(responsibility), 2)
    if allowed < 0 or paid < 0 or responsibility < 0:
        raise ValueError("amounts must not be negative")
    eobs = load_eobs(path)
    entry = {
        "id": next_id(eobs),
        "provider": provider,
        "date": date,
        "allowed_amount": allowed,
        "paid": paid,
        "patient_responsibility": responsibility,
    }
    eobs.append(entry)
    save_eobs(path, eobs)
    return entry


def list_eobs(path):
    return load_eobs(path)


def summary_eobs(path):
    eobs = load_eobs(path)
    allowed = sum(float(entry.get("allowed_amount", 0)) for entry in eobs)
    paid = sum(float(entry.get("paid", 0)) for entry in eobs)
    responsibility = sum(
        float(entry.get("patient_responsibility", 0)) for entry in eobs
    )
    return {
        "count": len(eobs),
        "allowed_amount": round(allowed, 2),
        "paid": round(paid, 2),
        "patient_responsibility": round(responsibility, 2),
    }


def format_money(value):
    return "$%s" % format(round(float(value), 2), ",.2f")


def print_list(path):
    eobs = load_eobs(path)
    if not eobs:
        print("No EOB statements found.")
        return
    print(
        "%-4s %-12s %-22s %-10s %-8s %-16s"
        % ("ID", "Date", "Provider", "Allowed", "Paid", "Responsibility")
    )
    print("-" * 76)
    for entry in eobs:
        print(
            "%-4s %-12s %-22s %-10s %-8s %-16s"
            % (
                entry.get("id", ""),
                entry.get("date", ""),
                entry.get("provider", "")[:22],
                format_money(entry.get("allowed_amount", 0)),
                format_money(entry.get("paid", 0)),
                format_money(entry.get("patient_responsibility", 0)),
            )
        )


def print_summary(path):
    data = summary_eobs(path)
    print("EOB Tracker Summary")
    print("Total entries:        %d" % data["count"])
    print("Total allowed:        %s" % format_money(data["allowed_amount"]))
    print("Total paid by insurer: %s" % format_money(data["paid"]))
    print("Patient responsibility: %s" % format_money(data["patient_responsibility"]))


def build_parser():
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument(
        "--storage",
        default=None,
        help="path to the local JSON storage file (default: eobs.json)",
    )

    parser = argparse.ArgumentParser(
        prog="eob-tracker",
        description="Log Explanation of Benefits statements locally.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", parents=[parent], help="add an EOB statement")
    add.add_argument("provider", help="provider or facility name")
    add.add_argument("date", type=parse_date, help="statement date (YYYY-MM-DD)")
    add.add_argument("allowed", type=parse_amount, help="allowed amount")
    add.add_argument("paid", type=parse_amount, help="amount paid by insurer")
    add.add_argument(
        "responsibility", type=parse_amount, help="patient responsibility"
    )

    sub.add_parser("list", parents=[parent], help="list all EOB statements")
    sub.add_parser("summary", parents=[parent], help="show totals")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    path = args.storage if getattr(args, "storage", None) else storage_path()

    if args.command == "add":
        entry = add_eob(
            path,
            args.provider,
            args.date,
            args.allowed,
            args.paid,
            args.responsibility,
        )
        print(
            "Added EOB %s: %s on %s (allowed %s, paid %s, patient responsibility %s)"
            % (
                entry["id"],
                entry["provider"],
                entry["date"],
                format_money(entry["allowed_amount"]),
                format_money(entry["paid"]),
                format_money(entry["patient_responsibility"]),
            )
        )
        return 0

    if args.command == "list":
        print_list(path)
        return 0

    if args.command == "summary":
        print_summary(path)
        return 0

    parser.error("unknown command")
    return 2


if __name__ == "__main__":
    sys.exit(main())

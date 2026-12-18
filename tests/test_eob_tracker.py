import os
import tempfile
from eob_tracker import (
    DEFAULT_STORAGE,
    add_eob,
    load_eobs,
    save_eobs,
    summary_eobs,
    print_list,
    print_summary,
    format_money,
    storage_path,
)

import pytest


@pytest.fixture
def tmp_storage(tmp_path, monkeypatch):
    path = tmp_path / "eobs.json"
    monkeypatch.setenv("EOB_TRACKER_STORAGE", str(path))
    return path


def test_storage_defaults_to_local_eobs_json(monkeypatch):
    monkeypatch.delenv("EOB_TRACKER_STORAGE", raising=False)
    assert storage_path() == DEFAULT_STORAGE


def test_add_and_load_roundtrip(tmp_storage):
    entry = add_eob(tmp_storage, "Example Lab", "2026-01-05", 200.00, 150.00, 50.00)
    assert entry["id"] == 1
    assert entry["provider"] == "Example Lab"
    assert entry["date"] == "2026-01-05"
    assert entry["allowed_amount"] == 200.00
    assert entry["paid"] == 150.00
    assert entry["patient_responsibility"] == 50.00

    eobs = load_eobs(tmp_storage)
    assert len(eobs) == 1
    assert eobs[0]["id"] == 1


def test_ids_increment(tmp_storage):
    add_eob(tmp_storage, "A", "2026-01-01", 10, 5, 5)
    add_eob(tmp_storage, "B", "2026-01-02", 10, 5, 5)
    eobs = load_eobs(tmp_storage)
    assert [e["id"] for e in eobs] == [1, 2]


def test_summary_totals(tmp_storage):
    add_eob(tmp_storage, "A", "2026-01-01", 100.00, 80.00, 20.00)
    add_eob(tmp_storage, "B", "2026-01-02", 50.00, 50.00, 0.00)
    data = summary_eobs(tmp_storage)
    assert data["count"] == 2
    assert data["allowed_amount"] == 150.00
    assert data["paid"] == 130.00
    assert data["patient_responsibility"] == 20.00


def test_empty_storage_summary(tmp_storage):
    data = summary_eobs(tmp_storage)
    assert data["count"] == 0
    assert data["allowed_amount"] == 0.00
    assert data["paid"] == 0.00
    assert data["patient_responsibility"] == 0.00


def test_amounts_rounded_to_cents(tmp_storage):
    entry = add_eob(tmp_storage, "A", "2026-01-01", 19.996, 5.556, 14.446)
    assert entry["allowed_amount"] == 20.0
    assert entry["paid"] == 5.56
    assert entry["patient_responsibility"] == 14.45


def test_format_money():
    assert format_money(10) == "$10.00"
    assert format_money(1234.5) == "$1,234.50"
    assert format_money(0) == "$0.00"


def test_list_output(tmp_storage, capsys):
    print_list(tmp_storage)
    captured = capsys.readouterr()
    assert "No EOB statements found." in captured.out

    add_eob(tmp_storage, "Example Lab", "2026-01-05", 200.00, 150.00, 50.00)
    print_list(tmp_storage)
    captured = capsys.readouterr()
    assert "Example Lab" in captured.out
    assert "$200.00" in captured.out


def test_summary_output(tmp_storage, capsys):
    print_summary(tmp_storage)
    captured = capsys.readouterr()
    assert "Total entries:        0" in captured.out

    add_eob(tmp_storage, "Example Lab", "2026-01-05", 200.00, 150.00, 50.00)
    print_summary(tmp_storage)
    captured = capsys.readouterr()
    assert "Patient responsibility: $50.00" in captured.out


def test_missing_storage_file_is_empty(tmp_path):
    missing = tmp_path / "does-not-exist.json"
    assert load_eobs(missing) == []

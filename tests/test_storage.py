"""Tests for local JSON storage and CSV export."""

import csv
import os
import tempfile

from mwc.storage import DEFAULT_STORE_DIR, export_csv, list_records, save_count


def _sample_result():
    return {
        "words": 100,
        "pages": 1,
        "reading_time_minutes": 0,
        "reading_time_seconds": 24,
    }


def test_save_and_list_record(tmp_path):
    store_dir = str(tmp_path / ".mwc_store")
    record = save_count(store_dir, "/tmp/chapter1.md", "abc123", _sample_result())
    assert record["file"] == "/tmp/chapter1.md"
    assert record["words"] == 100
    assert record["file_hash"] == "abc123"
    assert record["mwc_version"] == "1.0.0"
    assert "counted_at" in record

    records = list_records(store_dir)
    assert len(records) == 1
    assert records[0]["file"] == "/tmp/chapter1.md"


def test_list_records_empty_dir(tmp_path):
    store_dir = str(tmp_path / ".mwc_store")
    assert list_records(store_dir) == []


def test_save_count_creates_store_dir(tmp_path):
    store_dir = str(tmp_path / "nested" / ".mwc_store")
    save_count(store_dir, "/tmp/chapter1.md", "abc123", _sample_result())
    assert os.path.isdir(store_dir)


def test_export_csv_writes_header_and_rows(tmp_path):
    store_dir = str(tmp_path / ".mwc_store")
    save_count(store_dir, "/tmp/chapter1.md", "abc123", _sample_result())
    save_count(store_dir, "/tmp/chapter2.md", "def456", {"words": 500, "pages": 2, "reading_time_minutes": 2, "reading_time_seconds": 0})

    out_path = str(tmp_path / "out.csv")
    records = list_records(store_dir)
    export_csv(records, out_path)

    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        rows = list(reader)

    assert rows[0] == [
        "file", "words", "pages", "reading_time_minutes",
        "reading_time_seconds", "counted_at", "file_hash",
    ]
    assert len(rows) == 3  # header + 2 records
    by_file = {row[0]: row for row in rows[1:]}
    assert by_file["/tmp/chapter1.md"][1] == "100"
    assert by_file["/tmp/chapter2.md"][1] == "500"
    assert by_file["/tmp/chapter2.md"][2] == "2"

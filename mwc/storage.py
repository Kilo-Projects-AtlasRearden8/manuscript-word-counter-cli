"""Local JSON storage for manuscript count records."""

import csv
import hashlib
import json
import os

from mwc.counting import timestamp_now

DEFAULT_STORE_DIR = ".mwc_store"


def ensure_store_dir(store_dir):
    os.makedirs(store_dir, exist_ok=True)
    return store_dir


def store_path_for(store_dir, abs_path):
    key = hashlib.sha256(abs_path.encode("utf-8")).hexdigest()
    return os.path.join(store_dir, key + ".json")


def read_record(store_path):
    with open(store_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def write_record(store_path, record):
    with open(store_path, "w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=2)
        handle.write("\n")


def list_records(store_dir):
    records = []
    if not os.path.isdir(store_dir):
        return records
    for name in os.listdir(store_dir):
        if not name.endswith(".json"):
            continue
        try:
            records.append(read_record(os.path.join(store_dir, name)))
        except (OSError, json.JSONDecodeError):
            continue
    records.sort(key=lambda r: r.get("counted_at", ""), reverse=True)
    return records


def save_count(store_dir, abs_path, file_hash, result):
    ensure_store_dir(store_dir)
    record = {
        "file": abs_path,
        "file_hash": file_hash,
        "words": result["words"],
        "pages": result["pages"],
        "reading_time_minutes": result["reading_time_minutes"],
        "reading_time_seconds": result["reading_time_seconds"],
        "counted_at": timestamp_now(),
        "mwc_version": "1.0.0",
    }
    write_record(store_path_for(store_dir, abs_path), record)
    return record


def export_csv(records, out_path):
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "file",
                "words",
                "pages",
                "reading_time_minutes",
                "reading_time_seconds",
                "counted_at",
                "file_hash",
            ]
        )
        for record in records:
            writer.writerow(
                [
                    record.get("file", ""),
                    record.get("words", 0),
                    record.get("pages", 0),
                    record.get("reading_time_minutes", 0),
                    record.get("reading_time_seconds", 0),
                    record.get("counted_at", ""),
                    record.get("file_hash", ""),
                ]
            )

"""Command-line interface for the manuscript word counter."""

import argparse
import os
import sys

from mwc import __version__
from mwc.counting import analyze_text, hash_text
from mwc.storage import (
    DEFAULT_STORE_DIR,
    export_csv,
    list_records,
    save_count,
)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mwc",
        description="Count words, pages, and reading time for manuscript files.",
    )
    parser.add_argument(
        "--version", action="version", version="mwc " + __version__
    )
    sub = parser.add_subparsers(dest="command")

    count_p = sub.add_parser("count", help="Count a manuscript file and store the result.")
    count_p.add_argument("file", help="Manuscript file to count (Markdown or plain text).")
    count_p.add_argument(
        "--store", default=DEFAULT_STORE_DIR, help="Storage directory (default: .mwc_store)."
    )

    list_p = sub.add_parser("list", help="List stored count records.")
    list_p.add_argument(
        "--store", default=DEFAULT_STORE_DIR, help="Storage directory (default: .mwc_store)."
    )

    export_p = sub.add_parser("export", help="Export stored records to CSV.")
    export_p.add_argument("out", help="Output CSV file path.")
    export_p.add_argument(
        "--store", default=DEFAULT_STORE_DIR, help="Storage directory (default: .mwc_store)."
    )

    return parser


def read_manuscript(path):
    """Read a manuscript file's text, or print an error and return None."""
    abs_path = os.path.abspath(path)
    try:
        with open(abs_path, "r", encoding="utf-8") as handle:
            return abs_path, handle.read()
    except OSError as exc:
        print("error: cannot read {}: {}".format(path, exc), file=sys.stderr)
        return None


def cmd_count(args):
    loaded = read_manuscript(args.file)
    if loaded is None:
        return 1
    abs_path, text = loaded
    file_hash = hash_text(text)
    result = analyze_text(text)
    record = save_count(args.store, abs_path, file_hash, result)
    print(
        "file: {}\nwords: {}\npages: {}\nreading time: {} min {} sec".format(
            abs_path,
            record["words"],
            record["pages"],
            record["reading_time_minutes"],
            record["reading_time_seconds"],
        )
    )
    return 0


def cmd_list(args):
    records = list_records(args.store)
    if not records:
        print("no records found in " + args.store)
        return 0
    for record in records:
        print(
            "{file} | words={words} | pages={pages} | {m} min {s} sec | {at}".format(
                file=record.get("file", ""),
                words=record.get("words", 0),
                pages=record.get("pages", 0),
                m=record.get("reading_time_minutes", 0),
                s=record.get("reading_time_seconds", 0),
                at=record.get("counted_at", ""),
            )
        )
    return 0


def cmd_export(args):
    records = list_records(args.store)
    export_csv(records, args.out)
    print("exported {} records to {}".format(len(records), args.out))
    return 0


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 1
    if args.command == "count":
        return cmd_count(args)
    if args.command == "list":
        return cmd_list(args)
    if args.command == "export":
        return cmd_export(args)
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())

# manuscript-word-counter-cli

Local-first Python CLI that counts words, pages, and reading time for manuscript
files, stores results in local JSON, and exports CSV. Built for Dylan Asdale and
Asdale Dynamics, LLC — plain English tools for authors, no network, no API keys,
and no third party ever sees your draft text.

## Install

```bash
pip install .
```

Or run directly from the source folder:

```bash
python -m mwc --help
```

## Usage

Count a manuscript file and save the result locally:

```bash
mwc count chapter1.md
```

Count with a custom storage directory:

```bash
mwc count chapter1.md --store .mwc_store
```

List all stored count records, newest first:

```bash
mwc list
```

List records from a custom storage directory:

```bash
mwc list --store .mwc_store
```

Export all stored records to CSV:

```bash
mwc export manuscript_counts.csv
```

Export from a custom storage directory:

```bash
mwc export manuscript_counts.csv --store .mwc_store
```

## What it counts

- **Words**: whitespace-separated tokens in the file
- **Pages**: standard manuscript estimate at 250 words per page
- **Reading time**: estimate at 250 words per minute, shown as minutes and seconds

Each count is stored as a JSON record in the storage directory (default
`.mwc_store`), keyed by file path, with the file's SHA-256 hash and a UTC
timestamp. Nothing is sent over the network.

## Credit

Created and maintained by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) —
beginner-friendly AI education, books, guides, and practical tools for authors
and small businesses. Learn more at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

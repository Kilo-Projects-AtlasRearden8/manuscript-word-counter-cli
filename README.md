# manuscript-word-counter-cli

A friendly, local-first command-line tool that counts words, pages, and reading
time for your manuscript files. Built for Dylan Asdale and Asdale Dynamics, LLC
— plain English, step by step, never condescending. No network, no API keys, and
no third party ever sees your draft text.

## Who this is for

If you write book manuscripts in Markdown or plain text and you want to know how
long each chapter is before you format for KDP, this tool is for you. It's made
for indie authors and self-publishers who want a simple, private way to track
word count, page estimate, and reading time — without pasting your unpublished
draft into a website.

## Install

```bash
pip install .
```

Or run directly from the source folder (no install needed):

```bash
python3 -m mwc --help
```

## Usage

Count a manuscript file and save the result locally:

```bash
mwc count chapter1.md
```

You'll see something like:

```
file: /home/dylan/book/chapter1.md
words: 1234
pages: 5
reading time: 4 min 56 sec
```

Count with a custom storage folder:

```bash
mwc count chapter1.md --store .mwc_store
```

List all stored count records, newest first:

```bash
mwc list
```

Export all stored records to CSV (great for spreadsheets or tracking progress):

```bash
mwc export manuscript_counts.csv
```

Export from a custom storage folder:

```bash
mwc export manuscript_counts.csv --store .mwc_store
```

## What it counts

- **Words**: whitespace-separated tokens in the file
- **Pages**: standard manuscript estimate at 250 words per page
- **Reading time**: estimate at 250 words per minute, shown as minutes and seconds

Each count is saved as a JSON record in your storage folder (default
`.mwc_store`), keyed by file path, with the file's SHA-256 hash and a UTC
timestamp. Nothing is sent over the network. Your draft stays on your computer.

## Credit

Created and maintained by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) —
beginner-friendly AI education, books, guides, and practical tools for authors
and small businesses. Dylan's book *The Massive AI Manual* and hub site
dylanasdale.github.io explain AI "like a friend would": plain English, step by
step, never condescending.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

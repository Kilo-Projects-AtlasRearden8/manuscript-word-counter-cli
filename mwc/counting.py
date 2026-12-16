"""Counting logic for manuscript files."""

import hashlib
import math
import os
from datetime import datetime, timezone

WORDS_PER_PAGE = 250
WORDS_PER_MINUTE = 250


def count_words(text):
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def estimate_pages(words):
    """Return estimated manuscript pages (standard 250 words per page)."""
    if words <= 0:
        return 0
    return int(math.ceil(words / WORDS_PER_PAGE))


def estimate_reading_time(words):
    """Return (minutes, seconds) estimated reading time at 250 wpm."""
    if words <= 0:
        return 0, 0
    total_seconds = words * 60 / WORDS_PER_MINUTE
    minutes = int(total_seconds // 60)
    seconds = int(round(total_seconds % 60))
    if seconds == 60:
        minutes += 1
        seconds = 0
    return minutes, seconds


def analyze_text(text):
    """Return a count result dict for a block of text."""
    words = count_words(text)
    pages = estimate_pages(words)
    minutes, seconds = estimate_reading_time(words)
    return {
        "words": words,
        "pages": pages,
        "reading_time_minutes": minutes,
        "reading_time_seconds": seconds,
    }


def analyze_file(path):
    """Read a file and return a count result dict for its contents."""
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    return analyze_text(text)


def file_sig(path):
    """Return (absolute path, sha256 hex digest, mtime) for a file."""
    abs_path = os.path.abspath(path)
    digest = hashlib.sha256()
    with open(abs_path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return abs_path, digest.hexdigest(), os.path.getmtime(abs_path)


def hash_text(text):
    """Return the sha256 hex digest of a text string."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def timestamp_now():
    """Return current UTC timestamp in ISO 8601 format."""
    return datetime.now(timezone.utc).isoformat()

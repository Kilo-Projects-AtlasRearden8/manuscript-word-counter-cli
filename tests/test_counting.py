"""Tests for the manuscript counting logic."""

from mwc.counting import analyze_text, count_words, estimate_pages, estimate_reading_time


def test_count_words_basic():
    assert count_words("hello world") == 2


def test_count_words_empty():
    assert count_words("") == 0
    assert count_words("   ") == 0


def test_count_words_punctuation_and_newlines():
    assert count_words("one,\ntwo three.") == 3


def test_estimate_pages():
    assert estimate_pages(0) == 0
    assert estimate_pages(250) == 1
    assert estimate_pages(251) == 2
    assert estimate_pages(500) == 2


def test_estimate_reading_time():
    assert estimate_reading_time(0) == (0, 0)
    assert estimate_reading_time(250) == (1, 0)
    assert estimate_reading_time(125) == (0, 30)


def test_analyze_text_returns_all_fields():
    result = analyze_text("a b c d e")
    assert result == {
        "words": 5,
        "pages": 1,
        "reading_time_minutes": 0,
        "reading_time_seconds": 1,
    }

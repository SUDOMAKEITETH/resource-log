import pytest

from resource_log.journal import EntryError, parse, summarize


def test_parse_and_summarize():
    entries = parse(["Python docs | docs", "", "# c", "Anki manual | tools"])
    assert entries == [("Python docs", "docs"), ("Anki manual", "tools")]
    row = summarize(entries)
    assert row["total"] == 2 and row["categories"] == 2


def test_malformed_line_rejected():
    with pytest.raises(EntryError):
        parse(["no separator"])

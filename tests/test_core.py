import pytest

from core import categorize, parse_expense, valid_date


@pytest.mark.parametrize(("text", "expected"), [("Uber ride", "Travel"), ("Starbucks", "Food"), ("mystery", "Other")])
def test_categories(text, expected):
    assert categorize(text) == expected


def test_parse_expense():
    parsed = parse_expense("Electricity bill 1800")
    assert parsed.description == "Electricity bill"
    assert parsed.amount == 1800


def test_invalid_expense():
    with pytest.raises(ValueError):
        parse_expense("missing amount")


def test_date():
    assert valid_date("2026-08-19") == "2026-08-19"


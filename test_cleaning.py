import pytest
from transit_pkg.cleaning import clean_temperatures


def test_clean_temperatures_standard():
    assert clean_temperatures(["12.5", " 18.0 ", "-3.2"]) == [12.5, 18.0, -3.2]


def test_clean_temperatures_missing():
    assert clean_temperatures(["10", "N/A", "n/a", "", "   ", "20.5"]) == [10.0, 20.5]


def test_clean_temperatures_empty():
    assert clean_temperatures([]) == []
    assert clean_temperatures(["N/A", " "]) == []


def test_clean_temperatures_invalid():
    with pytest.raises(ValueError):
        clean_temperatures(["10", "error", "20"])

        
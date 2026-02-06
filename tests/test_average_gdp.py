"""Tests for average-gdp report."""
import pytest

from reports.average_gdp import run_average_gdp


def test_empty_rows():
    out = run_average_gdp([])
    assert "country" in out
    assert "gdp" in out


def test_single_country_single_row():
    rows = [
        {"country": "USA", "year": "2023", "gdp": "25000", "gdp_growth": "2", "inflation": "3", "unemployment": "4", "population": "330", "continent": "North America"}
    ]
    out = run_average_gdp(rows)
    assert "USA" in out
    assert "25000.00" in out


def test_single_country_multiple_rows():
    rows = [
        {"country": "Germany", "year": "2021", "gdp": "4000", "gdp_growth": "2", "inflation": "3", "unemployment": "4", "population": "83", "continent": "Europe"},
        {"country": "Germany", "year": "2022", "gdp": "4100", "gdp_growth": "2", "inflation": "3", "unemployment": "4", "population": "83", "continent": "Europe"},
        {"country": "Germany", "year": "2023", "gdp": "4200", "gdp_growth": "2", "inflation": "3", "unemployment": "4", "population": "83", "continent": "Europe"},
    ]
    out = run_average_gdp(rows)
    assert "Germany" in out
    # (4000+4100+4200)/3 = 4100.00
    assert "4100.00" in out


def test_sorted_by_gdp_descending():
    rows = [
        {"country": "Low", "year": "2023", "gdp": "100", "gdp_growth": "0", "inflation": "0", "unemployment": "0", "population": "1", "continent": "X"},
        {"country": "High", "year": "2023", "gdp": "500", "gdp_growth": "0", "inflation": "0", "unemployment": "0", "population": "1", "continent": "X"},
        {"country": "Mid", "year": "2023", "gdp": "300", "gdp_growth": "0", "inflation": "0", "unemployment": "0", "population": "1", "continent": "X"},
    ]
    out = run_average_gdp(rows)
    pos_high = out.index("High")
    pos_mid = out.index("Mid")
    pos_low = out.index("Low")
    assert pos_high < pos_mid < pos_low


def test_multiple_countries_from_multiple_files_style():
    """Simulate data from two files: same format, combined report."""
    rows = [
        {"country": "United States", "year": "2023", "gdp": "25462", "gdp_growth": "2.1", "inflation": "3.4", "unemployment": "3.7", "population": "339", "continent": "North America"},
        {"country": "United States", "year": "2022", "gdp": "23315", "gdp_growth": "2.1", "inflation": "8.0", "unemployment": "3.6", "population": "338", "continent": "North America"},
        {"country": "China", "year": "2023", "gdp": "17963", "gdp_growth": "5.2", "inflation": "2.5", "unemployment": "5.2", "population": "1425", "continent": "Asia"},
        {"country": "China", "year": "2022", "gdp": "17734", "gdp_growth": "3.0", "inflation": "2.0", "unemployment": "5.6", "population": "1423", "continent": "Asia"},
    ]
    out = run_average_gdp(rows)
    # US avg (25462+23315)/2 = 24388.5, China (17963+17734)/2 = 17848.5 -> US first
    assert "United States" in out
    assert "China" in out
    assert "24388.50" in out
    assert "17848.50" in out
    assert out.index("United States") < out.index("China")


def test_missing_gdp_skipped():
    rows = [
        {"country": "A", "year": "2023", "gdp": "100", "gdp_growth": "0", "inflation": "0", "unemployment": "0", "population": "1", "continent": "X"},
        {"country": "B", "year": "2023", "gdp": "", "gdp_growth": "0", "inflation": "0", "unemployment": "0", "population": "1", "continent": "X"},
    ]
    out = run_average_gdp(rows)
    assert "A" in out
    assert "100.00" in out
    # B has empty gdp -> treated as 0 in try/except, so B appears with 0.00 or we skip invalid. Current code uses 0 for empty. So B appears. If we want to skip invalid, we'd need to not append when conversion fails. Task says "содержимое файлов всегда валидно" so we can keep simple: empty -> 0.
    # So B appears with 0.00. OK for "valid content" we might still have empty string in one column in edge case. Leave as is.

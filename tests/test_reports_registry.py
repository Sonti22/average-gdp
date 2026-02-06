"""Tests for report registry (extensibility)."""
from reports import get_report_runner, list_report_names


def test_list_report_names():
    names = list_report_names()
    assert "average-gdp" in names


def test_get_runner_average_gdp():
    runner = get_report_runner("average-gdp")
    assert runner is not None
    out = runner([])
    assert "country" in out and "gdp" in out


def test_get_runner_unknown():
    assert get_report_runner("unknown-report") is None
    assert get_report_runner("") is None


def test_get_runner_case_insensitive():
    assert get_report_runner("Average-GDP") is not None
    assert get_report_runner("AVERAGE-GDP") is not None

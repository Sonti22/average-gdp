"""
Report registry: map report name -> function(rows) -> table string.
Add new reports here to support new --report values.
"""
from typing import Callable

from reports.average_gdp import run_average_gdp

_REPORTS: dict[str, Callable[[list[dict[str, str]]], str]] = {
    "average-gdp": run_average_gdp,
}


def get_report_runner(name: str):
    """Return report function for given name, or None if unknown."""
    return _REPORTS.get(name.strip().lower())


def list_report_names() -> list[str]:
    """Return list of available report names."""
    return list(_REPORTS.keys())

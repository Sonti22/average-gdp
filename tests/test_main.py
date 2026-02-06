"""Tests for CLI: arguments, errors, integration."""
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

# Import after conftest has added path
import main


def test_unknown_report_exits_nonzero(capsys):
    with patch.object(sys, "argv", ["main.py", "--files", "x.csv", "--report", "unknown-report"]):
        code = main.main()
    assert code == 1
    err = capsys.readouterr().err
    assert "unknown" in err.lower() or "unknown-report" in err


def test_missing_file_exits_nonzero(capsys):
    with patch.object(sys, "argv", ["main.py", "--files", "nonexistent_file_12345.csv", "--report", "average-gdp"]):
        code = main.main()
    assert code == 1
    err = capsys.readouterr().err
    assert "not found" in err or "nonexistent" in err


def test_success_prints_table(tmp_path, capsys):
    csv_path = tmp_path / "data.csv"
    csv_path.write_text(
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "USA,2023,1000,2,3,4,100,NA\n",
        encoding="utf-8",
    )
    with patch.object(sys, "argv", ["main.py", "--files", str(csv_path), "--report", "average-gdp"]):
        exit_code = main.main()
    assert exit_code == 0
    out = capsys.readouterr().out
    assert "country" in out
    assert "gdp" in out
    assert "USA" in out
    assert "1000.00" in out


def test_report_average_gdp_integration(tmp_path, capsys):
    """Full run: two CSV files, average-gdp report."""
    d1 = tmp_path / "dataset1.csv"
    d1.write_text(
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "United States,2023,25462,2.1,3.4,3.7,339,North America\n"
        "United States,2022,23315,2.1,8.0,3.6,338,North America\n"
        "China,2023,17963,5.2,2.5,5.2,1425,Asia\n",
        encoding="utf-8",
    )
    d2 = tmp_path / "dataset2.csv"
    d2.write_text(
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "China,2022,17734,3.0,2.0,5.6,1423,Asia\n"
        "Germany,2023,4086,-0.3,6.2,3.0,83,Europe\n",
        encoding="utf-8",
    )
    with patch.object(sys, "argv", ["main.py", "--files", str(d1), str(d2), "--report", "average-gdp"]):
        exit_code = main.main()
    assert exit_code == 0
    out = capsys.readouterr().out
    # US: (25462+23315)/2 = 24388.5
    assert "24388.50" in out
    # China: (17963+17734)/2 = 17848.5
    assert "17848.50" in out
    assert "4086.00" in out
    assert "United States" in out
    assert "China" in out
    assert "Germany" in out
    # Order: US > China > Germany
    assert out.index("United States") < out.index("China")
    assert out.index("China") < out.index("Germany")

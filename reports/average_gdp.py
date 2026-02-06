"""
Average GDP report: per-country mean of column 'gdp', sorted by GDP descending.
"""
from collections import defaultdict

from tabulate import tabulate


def run_average_gdp(rows: list[dict[str, str]]) -> str:
    """
    Build table: country, average gdp (2 decimals), sorted by gdp descending.
    """
    if not rows:
        return tabulate([], headers=["", "country", "gdp"], tablefmt="grid")

    by_country: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        country = (row.get("country") or "").strip()
        try:
            gdp = float((row.get("gdp") or "0").replace(",", "."))
        except ValueError:
            continue
        by_country[country].append(gdp)

    if not by_country:
        return tabulate([], headers=["", "country", "gdp"], tablefmt="grid")

    data = [
        (country, sum(vals) / len(vals))
        for country, vals in by_country.items()
    ]
    data.sort(key=lambda x: x[1], reverse=True)

    table_data = [(i + 1, c, g) for i, (c, g) in enumerate(data)]
    return tabulate(
        table_data,
        headers=["", "country", "gdp"],
        tablefmt="grid",
        floatfmt=("d", "", ".2f"),
        numalign="left",
        stralign="left",
    )

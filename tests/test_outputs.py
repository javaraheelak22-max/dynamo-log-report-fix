import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_schema():
    """Criterion 1: /app/report.json exists and is a JSON object with exactly
    the keys total_requests, unique_ips, top_path."""
    assert REPORT.exists(), "no report.json found"
    data = _load()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests is the number of request lines (6)."""
    data = _load()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips is the count of distinct client IPs (3)."""
    data = _load()
    assert data["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    data = _load()
    assert data["top_path"] == "/index.html"

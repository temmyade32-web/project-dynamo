import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"
    return data


def test_report_schema():
    """Success criterion 1: /app/report.json exists with the three required keys."""
    data = _load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    data = _load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the count of distinct client IPs."""
    data = _load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    data = _load_report()
    assert data["top_path"] == "/index.html"

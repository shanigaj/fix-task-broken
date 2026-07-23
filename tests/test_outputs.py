import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_total_requests():
    """Criterion 1: total_requests is an integer counting every request line."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6, f"expected 6 total requests, got {data['total_requests']}"


def test_unique_ips():
    """Criterion 2: unique_ips is an integer counting distinct client IPs."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3, f"expected 3 unique IPs, got {data['unique_ips']}"


def test_top_path():
    """Criterion 3: top_path is the most-requested URL path."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data['top_path']}"

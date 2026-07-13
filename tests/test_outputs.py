import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json not found"

    with report.open() as f:
        return json.load(f)


def test_total_requests():
    """Success Criterion 1: report.json contains the correct total request count."""
    report = load_report()
    assert report["total_requests"] == 7


def test_unique_ips():
    """Success Criterion 2: report.json contains the correct unique client count."""
    report = load_report()
    assert report["unique_ips"] == 4


def test_top_path():
    """Success Criterion 3: report.json contains the most requested path."""
    report = load_report()
    assert report["top_path"] == "/"
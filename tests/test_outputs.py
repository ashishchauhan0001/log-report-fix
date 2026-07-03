import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    """Helper: load and return the parsed JSON report."""
    assert REPORT.exists(), "report.json not found at /app/report.json"
    text = REPORT.read_text().strip()
    assert len(text) > 0, "report.json is empty"
    return json.loads(text)


def test_report_is_valid_json():
    """Criterion 1: The output file is written to /app/report.json and is valid JSON."""
    data = _load_report()
    assert isinstance(data, dict), "report.json root must be a JSON object"


def test_total_requests():
    """Criterion 2: total_requests (integer) — the total number of HTTP request log lines."""
    data = _load_report()
    assert "total_requests" in data, "missing key: total_requests"
    assert data["total_requests"] == 6, (
        f"total_requests should be 6, got {data['total_requests']}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips (integer) — the count of distinct client IP addresses."""
    data = _load_report()
    assert "unique_ips" in data, "missing key: unique_ips"
    assert data["unique_ips"] == 3, (
        f"unique_ips should be 3, got {data['unique_ips']}"
    )


def test_top_path():
    """Criterion 4: top_path (string) — the most frequently requested path."""
    data = _load_report()
    assert "top_path" in data, "missing key: top_path"
    assert data["top_path"] == "/index.html", (
        f"top_path should be '/index.html', got '{data['top_path']}'"
    )

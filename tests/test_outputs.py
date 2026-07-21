import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_criterion_1_report_file_and_keys():
    """Criterion 1: /app/report.json exists, is valid JSON, and contains all required keys: total_requests, unique_ips, and top_path."""
    assert REPORT_PATH.exists(), "/app/report.json does not exist"
    assert REPORT_PATH.is_file(), "/app/report.json is not a file"
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json does not contain a JSON object"
    assert "total_requests" in data, "Missing key: total_requests"
    assert "unique_ips" in data, "Missing key: unique_ips"
    assert "top_path" in data, "Missing key: top_path"


def test_criterion_2_total_requests():
    """Criterion 2: total_requests matches the total number of request lines in /app/access.log."""
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data.get('total_requests')}"


def test_criterion_3_unique_ips():
    """Criterion 3: unique_ips matches the count of unique client IP addresses in /app/access.log."""
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"


def test_criterion_4_top_path():
    """Criterion 4: top_path matches the requested path with the highest frequency in /app/access.log."""
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)
    assert data["top_path"] == "/index.html", f"Expected '/index.html' as top path, got {data.get('top_path')}"

import csv
import subprocess
import sys
from pathlib import Path

# Dynamically determine the path to logsum.py
REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "src" / "logsum.py"
if not SCRIPT_PATH.exists():
    SCRIPT_PATH = REPO_ROOT.parent / "KATA" / "src" / "logsum.py"
if not SCRIPT_PATH.exists():
    SCRIPT_PATH = REPO_ROOT / "logsum.py"


def test_empty_input(tmp_path):
    """Empty input file (only headers) outputs empty summary with headers and exit 0."""
    input_file = tmp_path / "empty.csv"
    output_file = tmp_path / "summary.csv"
    
    input_file.write_text("timestamp,level,service,message\n")
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(input_file), str(output_file)],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 0
    assert output_file.exists()
    content = output_file.read_text().strip()
    lines = content.splitlines()
    assert len(lines) <= 1
    if len(lines) == 1:
        assert "service" in lines[0]
        assert "level" in lines[0]
        assert "count" in lines[0]


def test_normalisation_and_grouping(tmp_path):
    """Test grouping, level uppercase normalisation, and service lowercase/whitespace normalisation."""
    input_file = tmp_path / "events.csv"
    output_file = tmp_path / "summary.csv"
    
    csv_content = (
        "timestamp,level,service,message\n"
        "2026-01-01T10:00:00Z,info,  Auth-Svc  ,Login success\n"
        "2026-01-01T12:00:00Z,INFO,auth-svc,Token generated\n"
        "2026-01-01T11:00:00Z,warning,AUTH-SVC,Token expiring\n"
    )
    input_file.write_text(csv_content)
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(input_file), str(output_file)],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 0
    
    with open(output_file, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    assert len(rows) == 2
    row_map = {(r["service"], r["level"]): r for r in rows}
    
    assert ("auth-svc", "INFO") in row_map
    assert ("auth-svc", "WARNING") in row_map
    
    info_row = row_map[("auth-svc", "INFO")]
    assert int(info_row["count"]) == 2
    assert info_row["first_seen"] == "2026-01-01T10:00:00Z"
    assert info_row["last_seen"] == "2026-01-01T12:00:00Z"
    
    warn_row = row_map[("auth-svc", "WARNING")]
    assert int(warn_row["count"]) == 1
    assert warn_row["first_seen"] == "2026-01-01T11:00:00Z"
    assert warn_row["last_seen"] == "2026-01-01T11:00:00Z"


def test_missing_level_and_service(tmp_path):
    """Test missing or empty level (normalised to UNKNOWN) and missing service (normalised to unknown-service)."""
    input_file = tmp_path / "events.csv"
    output_file = tmp_path / "summary.csv"
    
    csv_content = (
        "timestamp,level,service,message\n"
        "2026-01-01T10:00:00Z,,   ,Missing fields test\n"
    )
    input_file.write_text(csv_content)
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(input_file), str(output_file)],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 0
    
    with open(output_file, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    assert len(rows) == 1
    assert rows[0]["service"] == "unknown-service"
    assert rows[0]["level"] == "UNKNOWN"
    assert int(rows[0]["count"]) == 1


def test_malformed_timestamp(tmp_path):
    """Malformed timestamp logs warning to stderr, assigns 1970-01-01T00:00:00Z, and continues processing."""
    input_file = tmp_path / "events.csv"
    output_file = tmp_path / "summary.csv"
    
    csv_content = (
        "timestamp,level,service,message\n"
        "not-a-timestamp,ERROR,payment-svc,Bad timestamp event\n"
        "2026-01-01T08:00:00Z,ERROR,payment-svc,Good timestamp event\n"
    )
    input_file.write_text(csv_content)
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(input_file), str(output_file)],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 0
    assert len(result.stderr) > 0
    
    with open(output_file, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    assert len(rows) == 1
    assert rows[0]["service"] == "payment-svc"
    assert rows[0]["level"] == "ERROR"
    assert int(rows[0]["count"]) == 2
    assert rows[0]["first_seen"] == "1970-01-01T00:00:00Z"
    assert rows[0]["last_seen"] == "2026-01-01T08:00:00Z"


def test_bad_input_exit_code(tmp_path):
    """Non-existent input file exits with code 1."""
    non_existent = tmp_path / "does_not_exist.csv"
    output_file = tmp_path / "summary.csv"
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(non_existent), str(output_file)],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 1


def test_malformed_arguments_exit_code(tmp_path):
    """Invalid CLI arguments or unknown flags exit with code 2."""
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "--invalid-flag"],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 2


def test_multiple_services_and_levels(tmp_path):
    """Test aggregation across multiple distinct services and log levels."""
    input_file = tmp_path / "events.csv"
    output_file = tmp_path / "summary.csv"
    
    csv_content = (
        "timestamp,level,service,message\n"
        "2026-03-01T10:00:00Z,INFO,users-api,User logged in\n"
        "2026-03-01T10:05:00Z,ERROR,users-api,Database connection failed\n"
        "2026-03-01T10:01:00Z,INFO,orders-api,Order created\n"
    )
    input_file.write_text(csv_content)
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(input_file), str(output_file)],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 0
    
    with open(output_file, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    assert len(rows) == 3
    row_map = {(r["service"], r["level"]): r for r in rows}
    
    assert ("users-api", "INFO") in row_map
    assert ("users-api", "ERROR") in row_map
    assert ("orders-api", "INFO") in row_map
    
    assert int(row_map[("users-api", "INFO")]["count"]) == 1
    assert int(row_map[("users-api", "ERROR")]["count"]) == 1
    assert int(row_map[("orders-api", "INFO")]["count"]) == 1


def test_min_count_filtering(tmp_path):
    """Test --min-count N flag filters out groups below threshold N."""
    input_file = tmp_path / "events.csv"
    output_file = tmp_path / "summary.csv"
    
    csv_content = (
        "timestamp,level,service,message\n"
        "2026-03-01T10:00:00Z,INFO,users-api,Login 1\n"
        "2026-03-01T10:01:00Z,INFO,users-api,Login 2\n"
        "2026-03-01T10:02:00Z,ERROR,users-api,Error 1\n"
    )
    input_file.write_text(csv_content)
    
    result = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(input_file), str(output_file), "--min-count", "2"],
        capture_output=True,
        text=True,
        check=False
    )
    
    assert result.returncode == 0
    
    with open(output_file, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    assert len(rows) == 1
    assert rows[0]["service"] == "users-api"
    assert rows[0]["level"] == "INFO"
    assert int(rows[0]["count"]) == 2


def test_default_paths(tmp_path):
    """Test default CLI invocation behavior."""
    events_path = Path("data/events.csv")
    if events_path.exists():
        result = subprocess.run(
            [sys.executable, str(SCRIPT_PATH)],
            capture_output=True,
            text=True,
            check=False
        )
        assert result.returncode in (0, 1)
    else:
        result = subprocess.run(
            [sys.executable, str(SCRIPT_PATH)],
            capture_output=True,
            text=True,
            check=False
        )
        assert result.returncode in (0, 1, 2)
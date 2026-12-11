#!/usr/bin/env python3
"""
Log Summary CLI Tool (`src/logsum.py`)
Implemented against `spec.md` using Python standard library only.
"""

import sys
import csv
import argparse
from collections import defaultdict
from datetime import datetime, timezone


def parse_timestamp(ts_str):
    """Parses ISO-8601 UTC timestamps. Returns default sentinel on failure."""
    if not ts_str or not ts_str.strip():
        return datetime(1970, 1, 1, tzinfo=timezone.utc), True
    
    # Clean up standard Z notation if needed
    cleaned = ts_str.strip()
    if cleaned.endswith('Z'):
        cleaned = cleaned[:-1] + '+00:00'
        
    try:
        dt = datetime.fromisoformat(cleaned)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt, False
    except ValueError:
        sys.stderr.write(f"WARNING: Malformed timestamp encountered: '{ts_str}'. Assigned sentinel 1970-01-01T00:00:00Z.\n")
        return datetime(1970, 1, 1, tzinfo=timezone.utc), True


def normalise_level(level_str):
    """Normalises log level to uppercase. Defaults to UNKNOWN if missing/empty."""
    if not level_str or not level_str.strip():
        return "UNKNOWN"
    return level_str.strip().upper()


def normalise_service(service_str):
    """Normalises service name to lowercase, trimmed. Defaults to unknown-service."""
    if not service_str or not service_str.strip():
        return "unknown-service"
    return service_str.strip().lower()


def process_logs(input_file, output_file):
    """Reads input events CSV, aggregates by (service, level), and writes summary CSV."""
    groups = defaultdict(lambda: {"count": 0, "first_seen": None, "last_seen": None})

    try:
        with open(input_file, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Verify required columns exist
            required_cols = {"timestamp", "level", "service", "message"}
            if not reader.fieldnames or not required_cols.issubset(set(reader.fieldnames)):
                sys.stderr.write("ERROR: Input CSV is missing required columns (timestamp, level, service, message).\n")
                return 2

            row_count = 0
            for row in reader:
                row_count += 1
                service = normalise_service(row.get("service", ""))
                level = normalise_level(row.get("level", ""))
                dt, _ = parse_timestamp(row.get("timestamp", ""))

                key = (service, level)
                g = groups[key]
                g["count"] += 1

                if g["first_seen"] is None or dt < g["first_seen"]:
                    g["first_seen"] = dt
                if g["last_seen"] is None or dt > g["last_seen"]:
                    g["last_seen"] = dt

    except FileNotFoundError:
        sys.stderr.write(f"ERROR: Input file not found: {input_file}\n")
        return 1
    except Exception as e:
        sys.stderr.write(f"ERROR: Failed to read input file: {e}\n")
        return 1

    # Write summary output
    try:
        with open(output_file, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["service", "level", "count", "first_seen", "last_seen"])

            # Sort for deterministic output
            for (service, level), data in sorted(groups.items()):
                first_str = data["first_seen"].isoformat().replace("+00:00", "Z") if data["first_seen"] else ""
                last_str = data["last_seen"].isoformat().replace("+00:00", "Z") if data["last_seen"] else ""
                writer.writerow([service, level, data["count"], first_str, last_str])

    except Exception as e:
        sys.stderr.write(f"ERROR: Failed to write output file: {e}\n")
        return 1

    return 0


def main():
    parser = argparse.ArgumentParser(description="Summarise synthetic events.csv logs.")
    parser.add_argument("input", nargs="?", default="data/events.csv", help="Input CSV path")
    parser.add_argument("output", nargs="?", default="data/summary.csv", help="Output CSV path")
    args = parser.parse_args()

    exit_code = process_logs(args.input, args.output)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()

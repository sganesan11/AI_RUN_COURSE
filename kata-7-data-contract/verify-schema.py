import re
from pathlib import Path

import duckdb

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "retail_data.duckdb"

EXPECTED_TABLES = {
    "gold_daily_sales",
    "gold_returns_rate",
    "dim_region",
}

con = duckdb.connect(str(DB_PATH), read_only=True)

try:
    columns = con.execute("""
        SELECT
            table_name,
            column_name,
            data_type
        FROM information_schema.columns
        WHERE table_schema = 'main'
        ORDER BY table_name, ordinal_position
    """).fetchall()

    violations = []

    found_tables = {row[0] for row in columns}

    for table in EXPECTED_TABLES - found_tables:
        violations.append(f"Missing table: {table}")

    for table, column, data_type in columns:

        if table not in EXPECTED_TABLES:
            continue

        if not re.fullmatch(r"[a-z][a-z0-9_]*", table):
            violations.append(
                f"Invalid table name: {table}"
            )

        if not re.fullmatch(r"[a-z][a-z0-9_]*", column):
            violations.append(
                f"Invalid column name: {table}.{column}"
            )

        if data_type == "DATE" and not column.endswith("_date"):
            violations.append(
                f"Date naming violation: {table}.{column}"
            )

        if data_type.startswith("TIMESTAMP") and not column.endswith("_at"):
            violations.append(
                f"Timestamp naming violation: {table}.{column}"
            )

        if data_type == "BOOLEAN" and not column.startswith("is_"):
            violations.append(
                f"Boolean naming violation: {table}.{column}"
            )

        if data_type == "FLOAT":
            violations.append(
                f"FLOAT used instead of DOUBLE: {table}.{column}"
            )

    print("\nSCHEMA VALIDATION RESULTS")
    print("-" * 50)

    if violations:
        for violation in violations:
            print("FAIL:", violation)
    else:
        print("PASS: Checked column naming and type rules")

finally:
    con.close()
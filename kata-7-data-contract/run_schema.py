from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parent

db_path = BASE_DIR / "retail_data.duckdb"
sql_path = BASE_DIR / "01-schema.sql"

con = duckdb.connect(str(db_path))

try:
    sql = sql_path.read_text(encoding="utf-8")

    con.execute(sql)

    print("Schema creation completed successfully.")

    tables = con.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'main'
        ORDER BY table_name
    """).fetchall()

    print("Created tables:")

    for table in tables:
        print(table[0])

finally:
    con.close()
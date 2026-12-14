import csv
import duckdb

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "products.duckdb"
SOURCE_PATH = BASE_DIR / "source" / "products.csv"


def create_table(con):

    con.execute("""
        CREATE SEQUENCE IF NOT EXISTS product_key_seq START 1
    """)

    con.execute("""
        CREATE TABLE IF NOT EXISTS dim_products (
            product_key INTEGER PRIMARY KEY
                DEFAULT nextval('product_key_seq'),

            product_id VARCHAR NOT NULL,
            product_name VARCHAR NOT NULL,
            product_category VARCHAR NOT NULL,

            valid_from DATE NOT NULL,
            valid_to DATE,

            is_current BOOLEAN NOT NULL
        )
    """)

    print("dim_products table created successfully")


def generate_products():

    SOURCE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    categories = [
        "Electronics",
        "Clothing",
        "Grocery",
        "Home",
        "Sports"
    ]

    with open(
        SOURCE_PATH,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "product_id",
            "product_name",
            "product_category"
        ])

        for i in range(1, 21):

            writer.writerow([
                f"PROD-{i:03d}",
                f"Product {i}",
                categories[(i - 1) % len(categories)]
            ])

    print("20 sample products generated")


def initial_load(con):

    existing_count = con.execute("""
        SELECT COUNT(*)
        FROM dim_products
    """).fetchone()[0]

    if existing_count > 0:
        print("Initial load skipped: table already contains data")
        return

    with open(
        SOURCE_PATH,
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)
        products = list(reader)

    con.execute("BEGIN TRANSACTION")

    try:
        for product in products:

            con.execute("""
                INSERT INTO dim_products (
                    product_id,
                    product_name,
                    product_category,
                    valid_from,
                    valid_to,
                    is_current
                )
                VALUES (?, ?, ?, DATE '2024-01-01', NULL, TRUE)
            """, [
                product["product_id"],
                product["product_name"],
                product["product_category"]
            ])

        con.execute("COMMIT")

    except Exception:
        con.execute("ROLLBACK")
        raise

    print(f"Initial load completed: {len(products)} products")


def verify_initial_load(con):

    result = con.execute("""
        SELECT
            COUNT(*) AS total_rows,
            COUNT(*) FILTER (
                WHERE is_current = TRUE
            ) AS current_rows,
            COUNT(*) FILTER (
                WHERE is_current = FALSE
            ) AS historical_rows
        FROM dim_products
    """).fetchone()

    print("\nINITIAL LOAD VERIFICATION")
    print("-----------------------------")

    print("Total rows:", result[0])
    print("Current rows:", result[1])
    print("Historical rows:", result[2])

    assert result == (20, 20, 0), (
        f"Initial load verification failed: {result}"
    )

    print("Initial load verification: PASS")


def main():

    con = duckdb.connect(str(DB_PATH))

    try:
        create_table(con)

        generate_products()

        initial_load(con)

        verify_initial_load(con)

    finally:
        con.close()


if __name__ == "__main__":
    main()
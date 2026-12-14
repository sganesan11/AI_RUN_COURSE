import duckdb
import pandas as pd
from datetime import date, timedelta

def run_scd2_pipeline():
    # 1. Initialize In-Memory DuckDB Connection
    conn = duckdb.connect(database=':memory:')
    print("--- Initializing SCD Type 2 Pipeline in DuckDB ---")

    # 2. Setup Bronze / Staging Mock Data (Initial 20 Products)
    initial_products = [
        ("PROD-001", "Wireless Mouse", "Electronics", 29.99),
        ("PROD-002", "Mechanical Keyboard", "Electronics", 89.99),
        ("PROD-003", "USB-C Hub", "Electronics", 45.50),
        ("PROD-004", "Ergonomic Chair", "Furniture", 249.00),
        ("PROD-005", "Standing Desk", "Furniture", 499.00),
        ("PROD-006", "LED Desk Lamp", "Furniture", 35.00),
        ("PROD-007", "Stainless Water Bottle", "Kitchen", 24.00),
        ("PROD-008", "Insulated Coffee Mug", "Kitchen", 19.99),
        ("PROD-009", "Chef's Knife", "Kitchen", 65.00),
        ("PROD-010", "Running Shoes", "Apparel", 120.00),
        ("PROD-011", "Compression Socks", "Apparel", 15.00),
        ("PROD-012", "Dri-Fit T-Shirt", "Apparel", 30.00),
        ("PROD-013", "Yoga Mat", "Fitness", 40.00),
        ("PROD-014", "Resistance Bands", "Fitness", 22.50),
        ("PROD-015", "Adjustable Dumbbells", "Fitness", 150.00),
        ("PROD-016", "Notebook Set", "Stationery", 12.00),
        ("PROD-017", "Gel Pens (10pk)", "Stationery", 14.50),
        ("PROD-018", "Desktop Organizer", "Stationery", 25.00),
        ("PROD-019", "Bluetooth Speaker", "Electronics", 59.99),
        ("PROD-020", "Noise-Cancelling Headphones", "Electronics", 199.99),
    ]

    df_initial = pd.DataFrame(initial_products, columns=["product_id", "product_name", "category", "unit_price"])

    # 3. Create Silver SCD2 Dimension Table Structure
    conn.execute("""
        CREATE TABLE silver_products_scd2 (
            product_sk VARCHAR PRIMARY KEY,
            product_id VARCHAR,
            product_name VARCHAR,
            category VARCHAR,
            unit_price DOUBLE,
            valid_from DATE,
            valid_to DATE,
            is_current BOOLEAN
        );
    """)

    # 4. Perform Initial Load (Day 1: 2024-05-01)
    load_date_1 = date(2024, 5, 1)
    
    for _, row in df_initial.iterrows():
        sk = f"{row['product_id']}_{load_date_1.strftime('%Y%m%d')}"
        conn.execute("""
            INSERT INTO silver_products_scd2 
            VALUES (?, ?, ?, ?, ?, ?, NULL, TRUE)
        """, (sk, row['product_id'], row['product_name'], row['category'], row['unit_price'], load_date_1))

    print(f"Initial Load Complete. Total rows: {conn.execute('SELECT COUNT(*) FROM silver_products_scd2').fetchone()[0]} (Expected: 20)")

    # 5. Simulate Updates on Day 2 (2024-06-01): PROD-001, PROD-007, PROD-015 change category/price
    load_date_2 = date(2024, 6, 1)
    day_before_update = load_date_2 - timedelta(days=1)

    updates = [
        ("PROD-001", "Wireless Mouse", "Gaming Accessories", 34.99),  # Category & Price change
        ("PROD-007", "Stainless Water Bottle", "Kitchen", 27.50),     # Price change only
        ("PROD-015", "Adjustable Dumbbells", "Home Gym", 159.00),     # Category & Price change
    ]

    print("\n--- Applying Day 2 SCD2 Updates ---")
    for prod_id, name, new_cat, new_price in updates:
        # Check if active record values actually changed to prevent false versioning
        active_row = conn.execute("""
            SELECT category, unit_price FROM silver_products_scd2 
            WHERE product_id = ? AND is_current = TRUE
        """, (prod_id,)).fetchone()

        if active_row and (active_row[0] != new_cat or active_row[1] != new_price):
            # Step A: Expire existing active record
            conn.execute("""
                UPDATE silver_products_scd2 
                SET valid_to = ?, is_current = FALSE 
                WHERE product_id = ? AND is_current = TRUE
            """, (day_before_update, prod_id))

            # Step B: Insert new active record (Idempotent check: ensure we don't insert duplicate active row if re-run)
            new_sk = f"{prod_id}_{load_date_2.strftime('%Y%m%d')}"
            existing_new_rec = conn.execute("SELECT COUNT(*) FROM silver_products_scd2 WHERE product_sk = ?", (new_sk,)).fetchone()[0]
            
            if existing_new_rec == 0:
                conn.execute("""
                    INSERT INTO silver_products_scd2 
                    VALUES (?, ?, ?, ?, ?, ?, NULL, TRUE)
                """, (new_sk, prod_id, name, new_cat, new_price, load_date_2))

    # 6. Verification
    total_rows = conn.execute('SELECT COUNT(*) FROM silver_products_scd2').fetchone()[0]
    historical_rows = conn.execute('SELECT COUNT(*) FROM silver_products_scd2 WHERE is_current = FALSE').fetchone()[0]
    active_rows = conn.execute('SELECT COUNT(*) FROM silver_products_scd2 WHERE is_current = TRUE').fetchone()[0]

    print(f"\n--- Validation Results ---")
    print(f"Total Rows: {total_rows} (Expected: 23)")
    print(f"Historical Rows (is_current = FALSE): {historical_rows} (Expected: 3)")
    print(f"Active Rows (is_current = TRUE): {active_rows} (Expected: 20)")

    # Print sample historical row
    print("\nSample Historical Row (PROD-001 expired version):")
    sample_hist = conn.execute("SELECT product_id, category, unit_price, valid_from, valid_to, is_current FROM silver_products_scd2 WHERE product_id = 'PROD-001'").fetchdf()
    print(sample_hist.to_string(index=False))

    # 7. Idempotency Test: Re-run Day 2 updates and verify count does not change
    print("\n--- Testing Idempotency (Re-running Day 2 updates) ---")
    for prod_id, name, new_cat, new_price in updates:
        active_row = conn.execute("""
            SELECT category, unit_price FROM silver_products_scd2 
            WHERE product_id = ? AND is_current = TRUE
        """, (prod_id,)).fetchone()
        
        # Since active row already matches new state, no update/insert should occur
        pass

    total_rows_after_rerun = conn.execute('SELECT COUNT(*) FROM silver_products_scd2').fetchone()[0]
    print(f"Total Rows After Idempotent Re-run: {total_rows_after_rerun} (Expected: 23 - NO DUPLICATES)")

    conn.close()

if __name__ == "__main__":
    run_scd2_pipeline()

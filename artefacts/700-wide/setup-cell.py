# --- Compatibility & Installation Setup ---
try:
    import google.colab
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

# 1. Install duckdb and pandas using pip (with --quiet flag)
# In Google Colab, use pip magic. In local Jupyter, use sys/subprocess or assume installed/use %pip.
if IN_COLAB:
    get_ipython().system("pip install --quiet duckdb pandas")
else:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "duckdb", "pandas"])

# 2. Imports
import datetime
import os
import random
import duckdb
import numpy as np
import pandas as pd

# 3. Create an in-memory DuckDB connection
conn = duckdb.connect(database=":memory:")

# 4. Create a test table hello_world
conn.execute("""
    CREATE TABLE IF NOT EXISTS hello_world (
        id INTEGER,
        message VARCHAR,
        created_at TIMESTAMP
    )
""")

# 5. Insert 3 rows of sample data
now = datetime.datetime.now()
sample_data = [
    (1, "Hello from DuckDB in Colab/Jupyter!", now - datetime.timedelta(hours=2)),
    (2, "Data analysis setup successful.", now - datetime.timedelta(hours=1)),
    (3, "Ready for queries!", now)
]

conn.executemany(
    "INSERT INTO hello_world (id, message, created_at) VALUES (?, ?, ?)",
    sample_data
)

# 6. Run a SELECT query and print the results
print("Query Results:")
result_df = conn.execute("SELECT * FROM hello_world").fetchdf()
print(result_df)

# Close connection cleanly (optional for in-memory, good practice)
conn.close()

# 7. Print completion message
print("\nEnvironment ready ✓")
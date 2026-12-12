# Data Quality Certificate (8/8 Checks Passed)

- **Target Files:**
  - `gold/daily_sales_by_category.parquet`
  - `gold/returns_rate.parquet`

## Validation Summary
All 8 automated DuckDB data quality checks executed successfully with zero failures:

```text
=== Running Gold Table Data Quality Checks ===

Check 1: Daily Sales - No Nulls in Key Columns ... PASS ✓
Check 2: Daily Sales - Positive Total Revenue ... PASS ✓
Check 3: Daily Sales - Positive Order Count ... PASS ✓
Check 4: Daily Sales - Unique Grain Combinations ... PASS ✓
Check 5: Returns Rate - No Null Order Date ... PASS ✓
Check 6: Returns Rate - Percentage Between 0 and 100 ... PASS ✓
Check 7: Returns Rate - Returned Orders <= Total Orders ... PASS ✓
Check 8: Returns Rate - Date Range Spans At Least 30 Days ... PASS ✓

==========================================
Summary: 8/8 checks passed.
==========================================
```

## Status
- **Verification:** Certified Clean & Valid (8/8 Checks Passed)
- **Artifact Path:** `artefacts/700-wide/dq-certificate.md`

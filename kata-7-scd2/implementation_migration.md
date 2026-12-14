# Implementation Script: Schema Migration & Compatibility View

-- =========================================================================
-- STEP 1: Connect to your data warehouse / analytics environment (e.g., DuckDB / Snowflake / PostgreSQL)
-- =========================================================================
-- Ensure you are in the correct database and schema context:
-- USE DATABASE analytics;
-- USE SCHEMA gold;

-- =========================================================================
-- STEP 2: Execute Migration Script (Adding `order_total_usd`)
-- =========================================================================
-- Add the new column alongside the legacy column to prevent breaking queries
ALTER TABLE gold.retail.daily_sales_by_category 
ADD COLUMN order_total_usd DOUBLE;

-- Populate the new column from the legacy column (converting cents to dollars if needed)
UPDATE gold.retail.daily_sales_by_category 
SET order_total_usd = CAST(total_net_sales AS DOUBLE);

-- Verify migration data integrity
SELECT sale_date, category_name, total_net_sales, order_total_usd 
FROM gold.retail.daily_sales_by_category 
LIMIT 5;

-- =========================================================================
-- STEP 3: Create Backward-Compatibility View
-- =========================================================================
-- This view allows legacy queries referencing `total_net_sales` and new queries 
-- referencing `order_total_usd` to run simultaneously during the 6-week window.
CREATE OR REPLACE VIEW gold.retail.v_gold_daily_sales_compat AS
SELECT 
    sale_date,
    category_name,
    COALESCE(order_total_usd, CAST(total_net_sales AS DOUBLE)) AS order_total_usd,
    COALESCE(total_net_sales, CAST(order_total_usd AS DECIMAL(12,2))) AS total_net_sales,
    units_sold,
    transaction_count
FROM gold.retail.daily_sales_by_category;

-- =========================================================================
-- STEP 4: Test Downstream Compatibility
-- =========================================================================
-- Test new query format
SELECT sale_date, category_name, order_total_usd 
FROM gold.retail.v_gold_daily_sales_compat 
LIMIT 5;

-- Test legacy query format
SELECT sale_date, category_name, total_net_sales 
FROM gold.retail.v_gold_daily_sales_compat 
LIMIT 5;

-- =========================================================================
-- STEP 5: Emergency Rollback (If Consumer Failure Occurs)
-- =========================================================================
-- Execute this script if downstream applications experience breaking errors.
-- Completes in < 2 minutes without restoring from database backups.

-- 1. Revert primary pointer/view to legacy state
CREATE OR REPLACE VIEW gold.retail.daily_sales_by_category AS
SELECT 
    sale_date,
    category_name,
    total_net_sales,
    units_sold,
    transaction_count
FROM gold.retail.base_daily_sales_snapshot;

-- 2. Log the rollback incident
INSERT INTO governance.audit_log (event_time, event_type, description, executed_by)
VALUES (CURRENT_TIMESTAMP, 'SCHEMA_ROLLBACK', 'Rolled back daily_sales_by_category schema change due to consumer mismatch.', 'Elena Rostova');

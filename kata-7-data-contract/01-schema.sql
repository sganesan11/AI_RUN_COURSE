-- ==================================================
-- Retail Sales Data Product
-- Schema Version: 1.0.0
-- Created: 2026-12-14
-- Approved by: PENDING - Data Product Owner
-- Database: DuckDB
-- ==================================================

-- TABLE 1: Daily Sales

CREATE TABLE IF NOT EXISTS gold_daily_sales (

    daily_sales_id BIGINT PRIMARY KEY,

    order_date DATE NOT NULL,

    product_category VARCHAR NOT NULL,

    order_count INTEGER NOT NULL,

    total_quantity INTEGER NOT NULL,

    total_revenue DOUBLE NOT NULL,

    average_order_value DOUBLE,

    created_at TIMESTAMP NOT NULL,

    updated_at TIMESTAMP,

    CONSTRAINT uq_daily_sales_grain
        UNIQUE (order_date, product_category),

    CONSTRAINT chk_order_count
        CHECK (order_count > 0),

    CONSTRAINT chk_total_quantity
        CHECK (total_quantity >= 0)

);


-- TABLE 2: Returns Rate

CREATE TABLE IF NOT EXISTS gold_returns_rate (

    returns_rate_id BIGINT PRIMARY KEY,

    order_date DATE NOT NULL,

    product_category VARCHAR NOT NULL,

    total_orders INTEGER NOT NULL,

    returned_orders INTEGER NOT NULL,

    return_rate DOUBLE NOT NULL,

    created_at TIMESTAMP NOT NULL,

    CONSTRAINT uq_returns_grain
        UNIQUE (order_date, product_category),

    CONSTRAINT chk_total_orders
        CHECK (total_orders > 0),

    CONSTRAINT chk_returned_orders
        CHECK (
            returned_orders >= 0
            AND returned_orders <= total_orders
        ),

    CONSTRAINT chk_return_rate
        CHECK (return_rate BETWEEN 0 AND 1)

);


-- TABLE 3: Region Dimension

CREATE TABLE IF NOT EXISTS dim_region (

    region_id INTEGER PRIMARY KEY,

    region_name VARCHAR NOT NULL,

    country_code VARCHAR NOT NULL,

    is_active BOOLEAN NOT NULL,

    created_at TIMESTAMP NOT NULL,

    updated_at TIMESTAMP

);
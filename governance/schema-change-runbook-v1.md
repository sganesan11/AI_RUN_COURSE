# Schema Change Runbook v1 — Breaking Change: `daily_sales_by_category`

* **Change ID:** CHG-2026-004
* **Target Table:** `gold.retail.daily_sales_by_category`
* **Change Summary:** Rename `total_net_sales` to `order_total_usd` and change data type from `DECIMAL(12,2)` (integer-stored cents) to `DOUBLE` (standardized float decimal dollars).
* **Owner:** Elena Rostova (Lead Data Engineer)
* **Target Execution Date:** January 15, 2027

---

## 1. Impact Analysis Table (Direct & Indirect Consumers)

| Consumer Name | Consumer Type | Dependency Type | Impact of Breaking Change | Required Consumer Action |
|---|---|---|---|---|
| **Weekly Sales Dashboard** | Streamlit App | Direct Reader (`total_net_sales`) | Dashboard queries will fail with `column not found` error on next refresh. | Update SQL queries in `app.py` to reference `order_total_usd` and adjust currency scaling. |
| **Finance Report API** | FastAPI Service | Direct Reader (`total_net_sales`) | API response schema mismatch; JSON contract broken for downstream clients. | Update Pydantic response models and SQL endpoint queries to use `order_total_usd`. |
| **Executive PowerPoint** | Automated Report / PDF | Indirect Consumer (reads via Finance Report API) | API failure leads to missing or zeroed financial metric blocks in the executive slide deck. | None directly required (auto-recovers once Finance Report API is updated). |

---

## 2. Migration SQL & Compatibility Views

To ensure zero downtime during the transition, we utilize a multi-phase schema evolution pattern: adding the new column, dual-writing/computing values, and maintaining a **compatibility view** so legacy queries do not break immediately.

```sql
-- Step 1: Add the new column alongside the legacy column
ALTER TABLE gold.retail.daily_sales_by_category 
ADD COLUMN order_total_usd DOUBLE;

-- Step 2: Populate the new column from the legacy column (converting cents to dollars if necessary)
UPDATE gold.retail.daily_sales_by_category 
SET order_total_usd = CAST(total_net_sales AS DOUBLE);

-- Step 3: Create a Backward-Compatibility View to support legacy consumers during the deprecation window
CREATE OR REPLACE VIEW gold.retail.v_gold_daily_sales_compat AS
SELECT 
    sale_date,
    category_name,
    COALESCE(order_total_usd, CAST(total_net_sales AS DOUBLE)) AS order_total_usd,
    COALESCE(total_net_sales, CAST(order_total_usd AS DECIMAL(12,2))) AS total_net_sales,
    units_sold,
    transaction_count
FROM gold.retail.daily_sales_by_category;
```

---

## 3. Deprecation Timeline (6-Week Window)

| Sprint / Date | Milestone | Status |
|---|---|---|
| **Week 1 (Jan 15, 2027)** | Deploy new column (`order_total_usd`), populate data, and release compatibility view `v_gold_daily_sales_compat`. | Planned |
| **Week 2–4 (Jan 16 – Feb 12)** | Notify all consumer owners. Direct consumers migrate codebases to read `order_total_usd` directly. | Planned |
| **Week 5 (Feb 15, 2027)** | Audit query logs to ensure 0 remaining queries hit the legacy `total_net_sales` column. | Planned |
| **Week 6 (Feb 22, 2027)** | **Deprecation Execution:** Drop the legacy `total_net_sales` column and retire the compatibility view. | Planned |

---

## 4. Consumer Notification Template (Slack / Email)

> **⚠️ [BREAKING CHANGE] Schema Update to `gold.retail.daily_sales_by_category`**
> 
> * **Effective Date:** January 15, 2027
> * **What is changing:** Column `total_net_sales` is being renamed to `order_total_usd`, and the datatype is transitioning from `DECIMAL(12,2)` to `DOUBLE`.
> * **Compatibility Window:** To prevent immediate outages, a compatibility view (`v_gold_daily_sales_compat`) is available starting January 15 and will remain active until **February 22, 2027**.
> * **Action Required:** Please update your downstream queries and API models to use `order_total_usd` before **February 22, 2027**.
> * **Support Contact:** Elena Rostova (`#data-engineering-support`)

---

## 5. Rollback Plan (< 10 Minutes, No Backup Restore)

If consumer applications experience catastrophic query failures or data corruption following migration, execute the following fast SQL rollback within 5 minutes:

```sql
-- FAST ROLLBACK SCRIPT (Execution Time: < 2 minutes)
-- 1. Restore the primary production view or pointer to rely fully on the legacy column
CREATE OR REPLACE VIEW gold.retail.daily_sales_by_category AS
SELECT 
    sale_date,
    category_name,
    total_net_sales,
    units_sold,
    transaction_count
FROM gold.retail.base_daily_sales_snapshot;

-- 2. Log incident for post-mortem review
INSERT INTO governance.audit_log (event_time, event_type, description, executed_by)
VALUES (CURRENT_TIMESTAMP, 'SCHEMA_ROLLBACK', 'Rolled back daily_sales_by_category schema change due to consumer mismatch.', 'Elena Rostova');
```

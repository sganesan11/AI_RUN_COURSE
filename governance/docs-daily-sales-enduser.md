# End-User Documentation: Daily Sales by Category (`daily_sales_by_category`)

## 1. What This Table Contains
The **Daily Sales by Category** table provides a clear, consolidated business summary of sales performance across all Meridian retail stores and digital channels. It aggregates daily revenue, product quantities sold, and transaction counts broken down by merchandise category (such as Apparel, Electronics, and Home Goods). It is designed to give merchandising and finance teams an immediate view of daily top-line performance without needing raw receipt-level data.

## 2. Update Schedule
* **Frequency:** Daily batch processing.
* **Update Time:** Automatically refreshes every morning by **06:00 UTC**, incorporating all completed transactions from the previous calendar day.

## 3. Column Glossary (Business Terms)
* **`sale_date` (Date):** The calendar day on which the customer purchases were finalized.
* **`category_name` (Text):** The official merchandise department category name (e.g., Footwear, Kitchen & Dining).
* **`total_net_sales` (Currency - EUR):** The total revenue collected in Euros after accounting for promotional discounts, markdown vouchers, and processed item returns.
* **`units_sold` (Integer):** The total physical count of individual items sold within that category during the day.
* **`transaction_count` (Integer):** The total number of separate customer checkout receipts that included at least one item from this category.

## 4. Example Use Cases
* **Use Case 1:** *“Use this table when you want to compare category revenue performance week-over-week or year-over-year in a spreadsheet or dashboard.”*
* **Use Case 2:** *“Use this table when you need to prepare weekly executive summary slides showing which product categories drove the highest unit sales during weekend promotional events.”*

## 5. Data Support & Data Quality Escalations
If you notice missing categories, unusual revenue drops, or discrepancies in daily totals:
* **Data Product Owner:** Elena Rostova (Lead Data Engineer)
* **Slack Support Channel:** `#data-engineering-support`
* **Email Escalation:** `elena.rostova@meridian-retail.internal`
* **Service Level Target:** Data freshness issues are triaged within 2 business hours during working days.

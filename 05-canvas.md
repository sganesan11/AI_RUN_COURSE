---
case: Case A (Meridian Retail Group)
date: 2026-12-07
---

# Opportunity Canvas: Real-Time Predictive Stock Availability (Classical ML)

## 1. Problem
When shopping online via Click & Collect, customers experience a 7% cancellation rate at store pickup because legacy batch-sync inventory systems display items as available online that are already out of stock on physical shelves.

## 2. Users
* **Primary Users:** Omnichannel retail shoppers (DACH and Benelux regions) placing Click & Collect (BOPIS) orders.
* **Secondary Users:** Store fulfillment associates and customer service desk managers handling order cancellations and customer complaints.

## 3. Value
Reduces Click & Collect order pickup cancellations by ≥25% within 90 days of deployment, directly recovering €1.8M in annualized lost basket value and increasing customer repeat-order retention by 12%.

## 4. Assumptions (Falsifiable Claims)
1. **Data Accuracy Threshold:** ≥85% of phantom stock discrepancies can be accurately predicted prior to checkout using historical POS transaction streams and real-time foot-traffic metadata.
2. **Customer Behavior Threshold:** ≥30% of shoppers alerted to a potential stockout pre-checkout will successfully substitute an alternative in-stock item rather than abandoning the purchase entirely.
3. **Operational Latency Threshold:** The predictive ML scoring model can evaluate checkout cart stockout risk in ≤500 milliseconds without impacting frontend e-commerce conversion latency.

## 5. Solution
An integrated machine learning inference service embedded in the e-commerce checkout flow. The model ingests real-time POS transaction logs, recent shelf scan telemetry, and inventory batch-sync state to calculate a probabilistic stockout score for every item in the customer's cart. If the stockout probability exceeds a calibrated threshold, the frontend dynamically displays a real-time availability warning and recommends verified alternative items *before* payment submission, preventing wasted customer trips and store-level pickup friction.

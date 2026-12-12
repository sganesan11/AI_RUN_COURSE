# 04-rca.md — Root Cause Analysis & Guard Test

## 1. Defect Summary
- **Title:** POS Terminal Accepts Pickup Confirmation for an Order Whose Inventory Was Cancelled 3 Minutes Earlier — Customer Leaves Empty-Handed.
- **Steps to Reproduce:**
  1. Initialize Click & Collect reservation for `ORD-2026-MIL-4491` (Customer: `CUST-IT-98214`, Store: `store-milano-01`).
  2. Trigger asynchronous background inventory cancellation in SAP ECC due to TTL expiration.
  3. Attempt store pickup scan at the POS terminal within 3 minutes of cancellation notification.
  4. Observe POS behavior.
- **Expected:** POS terminal rejects pickup scan with "Reservation Expired / Inventory Cancelled" error.
- **Actual:** POS terminal successfully confirms pickup and updates SAP status to Fulfilled despite prior inventory release.
- **Severity:** 1 (Blocker)
- **Priority:** 1 (Now)

---

## 2. Root Cause Analysis
- **Hypothesis Tracing & Evidence:** Walking backward from the failure, the system state at pickup confirmation queried SAP ECC inventory without validating the local reservation token TTL status. The condition that made this bug possible was that the SAP inventory read at pickup confirmation accepted a result older than 30 seconds, with no held-stock token written at reservation time to compensate for asynchronous cache lag.
- **Root Cause (Condition Statement):** 
  *The condition that made this bug possible was that the SAP inventory read at pickup confirmation accepted a result older than 30 seconds, with no held-stock token written at reservation time to compensate.*

---

## 3. Guard Test
- **ID:** GT-01
- **Title:** Stale SAP Read Check at Pickup Confirmation Under Asynchronous Cache Lag
- **Preconditions:** Order reserved in backend; background TTL expiration triggers inventory release in SAP ECC while customer is en route.
- **Steps:**
  1. Simulate an inventory hold expiration where SAP cache lag is $\ge 120$ seconds.
  2. Attempt POS QR scan for handover across three varying regional SKU classes (Apparel, Electronics, Cosmetics).
  3. Inspect POS terminal error handling and SAP sync ledger response.
- **Expected:** POS terminal blocks handover across all SKU classes with an explicit "Reservation Expired" error prompt, preventing phantom-stock fulfillment.

---

## 4. Fix Recommendation
Write a held-stock token to the cart when the customer reserves, expire it at the 48-hour window close, and enforce a 30-second maximum staleness ceiling on the SAP read at pickup confirmation.

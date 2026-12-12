# 03-defects.md — Meridian Click & Collect Defect Log

## Defect 1 (Priority 1 / Severity 1)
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

## Defect 2 (Priority 2 / Severity 2)
- **Title:** Cross-Region Cart Migration Fails to Prompt User Confirmation When Currency Differs Between Web Kiosk and Login IP.
- **Steps to Reproduce:**
  1. Start anonymous guest cart on UK mobile web (`CUST-UK-44182`).
  2. Log in using an Italian IP session profile (`CUST-IT-98214`).
  3. Proceed directly to checkout without currency confirmation prompt.
- **Expected:** System prompts user: *"Currency and fulfillment region changed to EUR / Italy. Confirm store assignment?"*
- **Actual:** System silently retains GBP currency formatting while applying Italian store fulfillment tax rules, resulting in payment mismatch.
- **Severity:** 2 (Major)
- **Priority:** 2 (High)

---

## Defect 3 (Priority 3 / Severity 2)
- **Title:** PSD2 SCA 3D Secure Authentication Timeout Results in Silent Order Abandonment Without Cart Preservation.
- **Steps to Reproduce:**
  1. Initiate EUR 150 checkout via Stripe for German customer (`CUST-DE-33109`).
  2. Trigger PSD2 SCA 3D Secure biometric challenge.
  3. Simulate 60-second gateway response timeout during challenge verification.
- **Expected:** Gateway timeout gracefully aborts authorization, preserves user cart items, and prompts for alternative payment method.
- **Actual:** Checkout screen displays generic error 500 and empties local shopping cart session, forcing user to restart order.
- **Severity:** 2 (Major)
- **Priority:** 3 (Medium)

---

## Defect 4 (Priority 4 / Severity 3)
- **Title:** Loyalty Points Credit Fails to Apply for Partial Pickup Orders Where Secondary Item Was Out of Stock.
- **Steps to Reproduce:**
  1. Place multi-item Click & Collect order (`ORD-2026-MUC-1102`) with 2 distinct SKUs.
  2. Complete store pickup for 1 available SKU while 1 SKU is cancelled due to stock discrepancy.
  3. Verify loyalty account ledger 30 seconds after pickup confirmation.
- **Expected:** Loyalty points credit proportionally for the successfully fulfilled item portion.
- **Actual:** Loyalty point ledger shows zero credit for the entire multi-item order due to partial fulfillment state mismatch.
- **Severity:** 3 (Moderate)
- **Priority:** 4 (Low)

---

## Stories & Unreproduced Leads
- *Observation:* During high concurrency testing in the Munich store cluster, inventory hold locks occasionally took >4 seconds to release upon cancellation. (Logged as a performance lead for the next test session; requires further profiling).

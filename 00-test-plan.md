---
case: Meridian Retail Group — Click & Collect
feature: Meridian Phase 1 Omnichannel Click & Collect
date: 2026-12-12
author: QA Engineering Lead
---

# 00-test-plan.md — Click & Collect Phase 1 Test Plan

## 1. In-Scope Features (3–5 Surfaces)
1. **The Click & Collect Cart Merging Flow:** Merging anonymous store-kiosk carts with authenticated digital customer profiles upon checkout initiation.
2. **Real-Time Inventory Hold via SAP ECC:** Reserving stock items at the designated local fulfillment store synchronously during checkout creation to eliminate phantom stock.
3. **PSD2 SCA Payment & Secure Confirmation:** Processing secure SCA-compliant payments and generating authenticated digital pickup passes via Stripe/Auth0.
4. **Store Pickup Confirmation & SAP Sync:** Scanning customer pickup passes at the store terminal and triggering synchronous SAP inventory status updates upon handover.

## 2. Out-of-Scope (Explicit Exclusions & Rationale)
1. **SAP ECC Inventory Ground-Truth Correctness:** Out of scope. Physical warehouse inventory accuracy is owned by Finance and governed by physical cycle-count controls, not Meridian application logic.
2. **Third-Party Carrier Home Delivery Routing:** Out of scope for Phase 1 Click & Collect, which is strictly restricted to in-store and curbside pickup journeys.

## 3. Top-3 Risks if In-Scope Work Fails
1. **Phantom-Stock Pickup Cancellations:** If SAP inventory hold synchronization lags during high-traffic windows, customers will successfully complete online checkout for out-of-stock items, resulting in direct revenue loss, customer friction, and store-ops overload (David Park's primary operational risk).
2. **Customer Identity Collision during Cart Merge:** If anonymous guest cart migration improperly maps to an existing customer account with a conflicting email/phone identifier, customer data privacy is breached under GDPR, risking severe regulatory penalties and customer distrust (Asha Sundaram's compliance risk).
3. **PSD2 SCA Authentication Drop-Off at Checkout:** If EU 3D Secure / SCA payment verification callbacks fail or time out during high-volume checkout confirmation, transaction abandonment rates will spike, threatening Marco Rossi's retail pilot conversion targets.

## 4. Entry Criteria
1. Meridian Phase 1 microservices (Cart, Identity, Checkout, Inventory) deployed and healthy in the staging/QA environment.
2. SAP ECC sandbox seeded with realistic store-specific inventory deltas and active catalog data.
3. Auth0 and Stripe sandbox environments fully configured with test credentials and webhook endpoints active.

## 5. Exit Criteria
1. **Pass Rate:** $\ge 95\%$ test pass rate on all critical-path Click & Collect journeys over 3 consecutive automated test suite runs.
2. **Zero Defect Tolerance:** Zero unmitigated P1/P2 defects related to phantom-stock checkout confirmations or identity collision errors.
3. **Formal Stakeholder Sign-Off:** Written sign-off received from David Park (Retail Ops) and Sarah Chen (Product Lead).

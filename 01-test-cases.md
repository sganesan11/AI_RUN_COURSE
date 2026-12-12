---
case: Meridian Retail Group — Click & Collect
feature: Meridian Phase 1 Omnichannel Click & Collect Test Suite
date: 2026-12-12
author: QA Engineering Lead
consumes: 00-test-plan.md
---

# 01-test-cases.md — Click & Collect Phase 1 Test Cases

## Reference: In-Scope Surfaces (from 00-test-plan.md)
1. **The Click & Collect Cart Merging Flow** (Anonymous kiosk cart merged with authenticated digital profile upon checkout).
2. **Real-Time Inventory Hold via SAP ECC** (Synchronous stock reservation at local fulfillment store during checkout).
3. **PSD2 SCA Payment & Secure Confirmation** (Secure SCA-compliant payment processing and pickup pass generation).
4. **Store Pickup Confirmation & SAP Sync** (POS scan of pickup pass triggering synchronous SAP inventory status update upon handover).

---

## 5 Seed Test Cases (Written by Hand)
1. **Seed 1 (Cart Merging):** An anonymous customer initiates a kiosk cart in Milano, logs in at checkout, and successfully merges guest items into their authenticated profile.
2. **Seed 2 (SAP Inventory Hold):** A customer reserves 2 units of SKU-8890 in Munich store, triggering an immediate synchronous stock hold in SAP ECC.
3. **Seed 3 (PSD2 SCA & Confirmation):** An EU customer completes a click & collect transaction passing 3D Secure / PSD2 SCA verification, receiving a secure QR pickup pass.
4. **Seed 4 (Pickup Confirmation & Sync):** A customer arrives at the Paris fulfillment counter, staff scan the pickup QR pass, and SAP inventory is updated to 'Fulfilled' within 30 seconds.
5. **Seed 5 (Negative / Failure Case):** A customer attempts pickup 50 hours after reservation, breaching the 48-hour expiration window, and the system rejects handover with an expired pass error.

---

## Expanded Test Suite (18 Test Cases: Happy Paths, Edges, & Explicit Negatives)

| ID | In-Scope Surface | Title / Scenario Description | Category | Priority (1–4) | Expected Behaviour & User Outcome |
|---|---|---|---|---|---|
| TC-01 | Cart Merging | **Milano Kiosk to Account Merge:** Anonymous kiosk session in Milan merges 3 items into newly created digital profile. | critical-path | 1 | Cart items retain selected store and pricing; user proceeds to checkout seamlessly. |
| TC-02 | Cart Merging | **Cross-Region Cart Migration:** UK customer starts cart on mobile web, logs in from Italian IP, cart adjusts currency and store context. | edge | 3 | Cart currency updates to EUR; local store assignment prompts user confirmation. |
| TC-03 | Cart Merging | **Merge Identity Collision (Negative):** Anonymous cart merges into account where email matches an existing locked user profile. | edge | 2 | System flags account conflict, triggers MFA verification before completing merge. |
| TC-04 | Inventory Hold | **Standard SAP ECC Stock Reservation:** Reserve 1 unit of high-demand jacket in Rome store during peak traffic. | critical-path | 1 | SAP ECC returns immediate hold lock; inventory decrement is reflected instantly. |
| TC-05 | Inventory Hold | **Boundary Inventory Hold (Edge):** Reserving the exact final available stock unit (`stock_qty = 1`) simultaneously across two sessions. | edge | 2 | First transaction locks inventory; second session receives out-of-stock prompt gracefully. |
| TC-06 | Inventory Hold | **SAP Timeout at Reservation (Negative):** SAP ECC experiences a network timeout during inventory hold creation. | critical-path | 1 | Checkout fails safe; user sees fallback error ("Inventory unverified—try again") with no card charge. |
| TC-07 | PSD2 SCA Payment | **EU 3D Secure Verification Success:** German customer completes €150 pickup order via Stripe with successful SCA challenge. | critical-path | 1 | Payment authorized; pickup pass QR code is generated and emailed within 15 seconds. |
| TC-08 | PSD2 SCA Payment | **Multi-Item Split Payment Partial Auth (Edge):** Order containing items from two regional warehouses triggers split payment authorization. | edge | 3 | Primary auth succeeds; secondary auth failure alerts customer to update payment method. |
| TC-09 | PSD2 SCA Payment | **SCA Authentication Decline (Negative):** Customer fails 3D Secure biometric/SMS challenge at checkout confirmation. | regression | 2 | Transaction rejected by payment gateway; cart preserved; user prompted for alternate card. |
| TC-10 | Pickup & SAP Sync | **Standard Counter Handover:** Paris store clerk scans valid QR pass; SAP updates stock status to Fulfilled. | critical-path | 1 | POS registers scan, SAP updates inventory in <30s, customer receives digital receipt. |
| TC-11 | Pickup & SAP Sync | **Late Pickup Window Boundary (Edge):** Customer scans pickup pass at 47 hours 59 minutes into the 48-hour holding window. | edge | 3 | Pass accepts successfully; handover completes just before automated stock release. |
| TC-12 | Pickup & SAP Sync | **Expired Reservation Handover (Negative):** Customer scans pickup pass at 50 hours (past 48h limit); stock was already restocked. | critical-path | 2 | POS terminal rejects QR pass with "Reservation Expired — Item Restocked" error prompt. |
| TC-13 | Pickup & SAP Sync | **SAP Offline at Pickup (Negative):** Store Wi-Fi or SAP ECC drops connection while clerk attempts pickup scan. | edge | 2 | POS caches offline confirmation token locally, syncing to SAP automatically upon reconnection. |
| TC-14 | Cart Merging | **Guest Checkout without Login:** Guest proceeds through Click & Collect without logging into digital profile. | smoke | 4 | Order completes successfully using guest email token for pickup pass generation. |
| TC-15 | Inventory Hold | **Zero-Inventory Reservation Attempt (Negative):** Customer attempts to reserve an item showing zero stock in backend. | regression | 2 | System blocks reservation submission and disables 'Reserve for Pickup' CTA button. |
| TC-16 | PSD2 SCA Payment | **Fraudulent Replayed Payment Webhook (Negative):** Attacker replays intercepted successful Stripe webhook for uncharged order. | edge | 1 | Cryptographic signature validation (`Stripe-Signature`) rejects replayed webhook; zero fulfillment. |
| TC-17 | Pickup & SAP Sync | **ID Mismatch at Handover (Negative):** Customer attempts pickup presenting QR pass belonging to another user account. | edge | 2 | Clerk prompted on POS to request government photo ID matching reservation profile name. |
| TC-18 | Cart Merging | **Duplicate Account Merge Collision (Negative):** Loyalty number resolves to two merged customer profiles with conflicting tier statuses. | edge | 3 | System flags account merger review for Customer Support before completing checkout. |

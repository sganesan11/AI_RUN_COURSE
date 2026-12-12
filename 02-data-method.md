# 02-data-method.md — Test Data Generation & Obfuscation Note

- **Tool Used:** DIAL ChatHub AI Assistant (Gemini Flash) seeded with prompt directives for multi-dimensional test generation.
- **Fields Obfuscated / Preserved:** All structural identifiers (`customer_id`, `order_id`, `store_id`, `payment_method`, `loyalty_number`) maintained schema shape while substituting fully fictional, GDPR Article 30 compliant synthetic values. No real production PII was used.
- **Variety Dimensions Exercised:** 
  1. *Market Band / Country:* Italy, Germany, Japan, UK, US, UAE.
  2. *Payment Methods:* Postepay, SEPA, Rakuten Pay, Satispay, Klarna Split-Pay, Apple Pay.
  3. *Identity States:* Guest checkouts (empty customer ID), cross-region reservations (Italian customer in German store), and merged-account loyalty collisions.
  4. *Localization & Script Support:* Italian accents (`ä`), German characters (`ß`), Japanese Kanji (`山田`), and Arabic script (`محمد`).
  5. *Boundary & Malformed Shapes:* Maximum string lengths, invalid store IDs, and expired reservation states.
- **Intentionally Omitted:** Records from unboarded retail regions and unverified legacy payment gateways are excluded per out-of-scope boundaries defined in `00-test-plan.md`.

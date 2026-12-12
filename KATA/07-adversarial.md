# 07-adversarial.md

## Adversarial Architecture Review & Pre-Mortem — Meridian Phase 1

* **Review Date:** 2026-12-11
* **Reviewer Role:** Hostile External Architecture Auditor (Fresh Session Review)
* **Scope:** Complete Architecture Pack (`00` through `06`)

---

### Executive Summary
An adversarial pre-mortem was conducted on the Meridian omnichannel architecture pack to stress-test resilience under extreme conditions. The review evaluated three core failure vectors: **10× Black Friday Peak Load**, **Hostile Inputs & Checkout Compliance Threats**, and **Partner/Legacy Outages**. Each identified vulnerability has been triaged into an immediate architectural patch or an explicitly accepted risk with a named owner.

---

### Stressor 1: 10× Black Friday Peak Load
* **Failure Point 1.1: Redis Inventory Read Cache Stampede on Cache Expiry**
  * *Vulnerability:* When store inventory cache keys expire during peak flash sales, thousands of concurrent GraphQL requests could bypass Redis and hammer legacy SAP ECC with synchronous requests simultaneously.
  * *Triaged Action (Patch Now):* Updated architecture to implement **Probabilistic Early Expiration (XFetch algorithm)** and distributed locking in the `AI Availability Assistant Service` to prevent cache stampedes.
* **Failure Point 1.2: Kafka Outbox Table Bottleneck under Massive Checkout Volume**
  * *Vulnerability:* During 10× peak order volume, the PostgreSQL `outbox` table sweeper may lag behind transaction writes, delaying asynchronous event publishing to downstream fulfillment nodes.
  * *Triaged Action (Patch Now):* Added partitioning on the outbox table by tenant/region and scaled outbox publisher worker threads in Kubernetes (ADR 002 update).
* **Failure Point 1.3: Apollo Gateway Connection Pool Exhaustion**
  * *Vulnerability:* Synchronous gRPC fan-out from the GraphQL gateway to backend microservices during high traffic spikes could exhaust gateway connection limits.
  * *Triaged Action (Accepted Risk):* Configured aggressive circuit breaking and request queueing limits at the gateway layer. **Owner:** Tomás Reyes (Principal Platform Architect).

---

### Stressor 2: Hostile Inputs & EU Checkout Compliance Threats
* **Failure Point 2.1: Stripe Webhook Replay Attacks on Order Fulfillment**
  * *Vulnerability:* Malicious actors capturing and replaying valid payment success webhooks could trigger duplicate order fulfillment without valid charges.
  * *Triaged Action (Patch Now):* Enforced strict cryptographic signature verification (`Stripe-Signature` header validation with a 5-minute timestamp tolerance) inside the `Checkout & Payment Service`.
* **Failure Point 2.2: Malformed PSD2 SCA Callback Injection**
  * *Vulnerability:* Tampered redirect parameters from external 3D Secure authentication providers could lead to unverified order confirmation states.
  * *Triaged Action (Patch Now):* Implemented stateful idempotency tokens tied to session JWTs for all checkout completion transitions.
* **Failure Point 2.3: PII Leakage via AI Availability Assistant Prompt/Telemetry**
  * *Vulnerability:* Customer session objects accidentally passed into logging or telemetry pipelines could expose user identity to AI telemetry storage, violating GDPR/CCPA.
  * *Triaged Action (Accepted Risk):* Enforced automated Semgrep static analysis gating in CI (NFR-05) combined with runtime payload sanitization middleware. **Owner:** Asha Sundaram (Compliance & Data Privacy Lead).

---

### Stressor 3: Partner & Legacy Outages
* **Failure Point 3.1: SAP ECC Complete Outage (>2 Hours)**
  * *Vulnerability:* If legacy SAP ECC experiences an extended outage, batch inventory synchronization halts completely, risking stale cache states across all 1,400 stores.
  * *Triaged Action (Patch Now):* Implemented an automated graceful degradation mode in the `Redis Inventory Read Cache`: if sync age exceeds 60 minutes, the AI availability badge automatically switches to *"Stock status unverified — verify on shelf"* instead of serving stale confidence scores.
* **Failure Point 3.2: Auth0 Identity Provider Degradation / Outage**
  * *Vulnerability:* A regional Auth0 outage would prevent customer logins and POS terminal token validations, locking users out of checkout.
  * *Triaged Action (Patch Now):* Enabled local JWT public-key signature verification in all microservices, allowing active user sessions to remain valid during short-term IdP outages.
* **Failure Point 3.3: Third-Party Notification Gateway (SendGrid/Twilio) Failure**
  * *Vulnerability:* SMS/Email notification queue backlog during peak checkout spikes due to downstream communication API throttling.
  * *Triaged Action (Accepted Risk):* Configured dead-letter queues (DLQ) in Kafka with exponential backoff retry policies. **Owner:** David Park (Retail Ops).

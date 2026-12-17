---
buyer: Meridian Retail Group
project: Real-Time Predictive Stock Availability
inputs: [00-rfp.md, 01-qualification.md]
kata_id: 10.W.3
status: Revised after adversarial review; conditional bid, not approved for submission
---

# 02-solution.md — Revised Solution Outline

## High-level approach

Propose an **EPAM-led, EPAM-accountable** 12-week pilot across up to 50 Meridian stores, integrating legacy POS telemetry with OMS reconciliation, a trained and evaluated stock-availability model, checkout inference (≤500 ms), checkout warning-banner API integration, and an associate pick-list/substitution workflow. Target ≤2-second POS-to-OMS feed latency and ≥25% fewer Click & Collect cancellations against an agreed baseline. Deliver in four acceptance-gated phases with staged store rollout, fallback for stale inventory, and documented privacy/AI governance. **€150,000 is a hard proposed pilot cap, not a verified estimate.** The bid remains conditional on a costed work breakdown, representative data, client access, and a verified POS specialist. Technical acceptance by Week 12 is distinct from business-outcome measurement, which may require a separately contracted 6–8-week observation window.

## Phases and acceptance gates

| Phase | Duration | Entry criteria | Exit criteria / evidence | Accountable owner |
|---|---|---|---|---|
| **1. Mobilize, data & feasibility** | **Weeks 1–2** | Signed scope; named client owners; POS/OMS and historical data access; approved discovery SOW for POS specialist | Interface and store-readiness inventory; POS lag/load baseline; historical data-quality report; baseline-model design, offline metric and cancellation KPI definitions; checkout UI/API contract; privacy/AI applicability screening; signed feasibility gate | Delivery lead; ML lead; client IT/data owners |
| **2. Build, train & integrate** | **Weeks 3–6** | Phase-1 gate; approved data; verified specialist under contract; test environments and release plan | Versioned POS adapters and reconciliation; trained baseline model with offline evaluation against agreed threshold and model-card draft; inference API; checkout warning integration in client test environment; associate MVP; automated tests, security review, deployment/rollback plan | Engineering lead; ML lead; Meridian e-commerce lead; POS specialist |
| **3. Pilot, validate & support** | **Weeks 7–10** | Integration/performance gate; store readiness signed by Week 4; training materials and operator schedule approved | Staged rollout up to 50 stores, per-wave checklist, associate training, hypercare and rollback rehearsals; measured p95 inference/feed latency under agreed load; model-quality and defect evidence; operational KPI collection | QA/performance lead; store operations lead; POS specialist |
| **4. Stabilize, accept & hand over** | **Weeks 11–12** | Pilot waves complete or exceptions signed; monitoring and ownership active | Technical acceptance evidence (SLA, security, integration, training, runbooks, defects); KPI interim comparison and measurement plan; support handover; signed acceptance or exceptions; priced optional 6–8-week outcome-observation proposal | Delivery lead; client sponsor |

**Boundary rules:** Phase exit requires the listed evidence and named approval; no silent scope carryover. If critical access, data, latency or model-quality gates fail, issue a change/stop decision with schedule and commercial consequences **only as agreed in the contract**. Proposed performance acceptance: **p95 checkout inference ≤500 ms** measured from API ingress to response at an agreed load profile; **p95 POS-event-to-OMS-availability ≤2 s** measured from source timestamp to accepted OMS update. Target throughput, regional load mix, test duration, clock synchronization and exclusions must be fixed at the Phase-1 gate, not invented in the bid. Technical delivery can be accepted at Week 12; a statistically defensible ≥25% cancellation-reduction result may require a **separately priced 6–8-week observation period** with agreed comparison stores, volume and confounders.

## Explicit workstreams and deliverables

- **ML engineering (ML lead):** historical orders, cancellations, stock adjustments and POS events; feature engineering; simple baseline then candidate model; leakage/bias checks; offline metric and acceptance threshold agreed in Phase 1; reproducible training/evaluation, model card, drift monitoring design and inference fallback. Model training on approved data is **in scope**, subject to cost and privacy approval.
- **Checkout frontend (Meridian e-commerce owner):** Meridian owns frontend changes, warning-banner UX, release windows and production deployment; our team provides API contract, example payloads and integration tests. If Meridian wants us to build the frontend, this requires a priced change request before commitment.
- **Associate workflow (product/operations lead):** agreed device/browser and MDM/distribution assumptions, pick-list/substitution MVP, store network validation, accessibility/UX checks, training guides, per-wave go-live checklist, rollback and hypercare through Week 12. Device procurement and enterprise-wide app management are excluded.
- **Hosting and operations (client cloud owner):** pilot infrastructure, monitoring, logging, licences and consumption charges must be explicitly assigned and priced or client-provided; no implicit free hosting. Post-Week-12 hosting and 24×7 operations require separate terms.

## Outsourced capability: legacy POS integration

- **Proposed specialist:** **N&N is an unverified kata placeholder**, not an appointed supplier. **Pre-bid gate:** procurement must verify the legal entity, references, named key personnel, availability, indicative rates and a signed teaming letter/LOI. Otherwise identify an approved POS-vendor professional-services or internal-SME fallback and reprice; if neither is feasible, **NO-BID**.
- **Phase-1 engagement:** paid discovery SOW before kickoff for interface mapping, access feasibility, event timing and data-quality baseline; no uncontracted work.
- **Integration ownership:** specialist supplies versioned connector code, mappings, idempotency/retry tests and documentation into our CI; EPAM engineering lead owns end-to-end integration and release approval.
- **Governance:** proposed back-to-back milestone/acceptance terms, key-person replacement SLA, defect-fix support through Week 12 plus a negotiated warranty, step-in/replacement rights, liability/IP terms and a **proposed 10–20% acceptance holdback** (all subject to legal/commercial agreement). No direct production access without approval.
- **Privacy gate:** assess whether the specialist is a processor/sub-processor; where applicable obtain Meridian's required authorization under GDPR Article 28 and flow down DPA, confidentiality, access, retention and deletion terms **before data access**.
- **Escalation:** specialist lead → EPAM integration lead within 1 business day → delivery/commercial lead and Meridian IT owner for unresolved critical blockers; contractual remedies govern missed milestones, not escalation alone.

## Client dependency register and remedies

*Dates below are proposed offsets from contract signature (T0), not guaranteed calendar dates. Confirm feasibility around holidays and vendor change freezes.*

| Dependency / evidence | Client-side owner | Proposed due | If late |
|---|---|---|---|
| POS vendor API/licence permissions, sample telemetry, support commitment and test endpoint | Meridian POS owner + POS vendor | **T0 + 5 business days** | Escalate; assess day-for-day relief, paid standby or change order subject to contract |
| OMS API/schema, reconciliation rules and vendor support | Meridian OMS owner + OMS vendor | **T0 + 5 business days** | Rebaseline integration gate; written change control |
| Historical orders, cancellations and stock adjustments (target 12+ months where available), lawful extract and baseline volumes | Meridian data/privacy owners | **T0 + 5 business days** | Adjust ML approach and acceptance metric; no implied training-data guarantee |
| Checkout UI owner, banner design, release windows and integration environment | Meridian e-commerce lead | **T0 + 10 business days** | Document blocked UI work; change request if our team must build it |
| 50-store network/device/MDM readiness and wave contacts | Meridian store IT/operations | **By end of Week 4** | Defer affected wave; jointly approve schedule/scope impact |
| Pen-test approach, security approvals, production access and GDPR/AI review | Meridian infosec, legal and DPO | **Before pilot go-live** | No live rollout until approval; invoke contract change/stop gate |
| KPI definition, pre-pilot baseline, comparison design and measurement access | Meridian business sponsor | **By end of Week 2** | Separate technical acceptance from unmeasurable outcome claim |

**Contract proposal:** Client-caused critical-path delay should trigger prompt notice, documented impact, negotiated day-for-day relief and a change order at agreed rates, or a right to pause. **These remedies are proposals, not existing contractual rights.** Client approval target: two business days after complete submission, subject to agreement.

## Commercial structure and pricing gate

**Cap: €150,000. No defensible allocation can be asserted without rates and effort estimates.** Before bid approval, the commercial lead must produce a priced schedule with these lines, totaling **≤€150,000** or formally revise scope/no-bid:

| Cost line | Required evidence |
|---|---|
| Phase 1 discovery, architecture, data/ML feasibility | Role-days × approved rates |
| ML feature engineering, training, evaluation and model card | ML role-days and compute assumptions |
| POS/OMS adapter and specialist subcontract | Verified supplier quote and milestone fees |
| Checkout API, Meridian frontend integration support and associate MVP | Engineering/UX role-days; client-built frontend boundary |
| Security, GDPR/AI/Omnibus review, testing, rollout, training and hypercare | QA/security/operations role-days |
| Pilot hosting, monitoring, licences and data costs | Named payer and forecast usage |
| Contingency | Explicit amount and drawdown authority |

**Decision rule:** If a fully costed 12-week MVP plus contingency cannot fit the cap with acceptable margin, reduce scope with Meridian's written agreement or **NO-BID**. Optional post-pilot 6–8-week KPI observation and ongoing hosting/support are separately priced and excluded from the €150k unless explicitly renegotiated.

## Compliance shape and controls

**Engagement shape:** **RFP-led greenfield bid**, proposing an **EPAM-led and EPAM-accountable pilot with a disclosed specialist subcontractor**; not an undisclosed all-in-house turn-key claim. Target delivery and tool permissions require legal/client confirmation. Use only approved EPAM/client tooling and classified datasets; no unapproved client PII sent to AI tools. Complete GDPR controller/processor role and DPA review, subcontractor authorization where applicable, transfer/retention assessment, AI Act applicability and transparency/model-auditability review, and **EU Omnibus Directive applicability assessment** with counsel. DPO/security sign-off, IP ownership, source-code access, tool allow-list and incident reporting must be contractually defined. These are planned reviews, not claims of certified compliance.

## Out of scope

Enterprise ERP migration or WMS replacement; consumer mobile redesign beyond checkout stockout warnings; frontend implementation by our team unless separately priced; rollout beyond 50 pilot stores; device procurement/enterprise MDM replacement; 24×7 managed services or post-pilot hosting; separately contracted outcome-observation window; and unapproved production-data sharing.

## Bid / no-bid conditions

**BID WITH CONDITIONS:** Before submission, secure a verified POS delivery path (N&N or fallback), a phase-level costed estimate within €150k, client commitments for historical data/interfaces/store readiness, proposed measurable performance and KPI acceptance terms, and legal/security review of GDPR, AI Act and Omnibus applicability. **NO-BID** if any non-negotiable gate remains unresolved. RFP requires explicit pricing and AI Act treatment; proposal submission is due **21 December 2026 at 17:00 CET**.

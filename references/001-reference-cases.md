---
type: reference-cases
created: 2026-05-22
tags: [reference-cases]
status: review
last_reviewed: 2026-06-16
title: Reference Cases
description:
- Case A: Omnichannel Commerce Platform for a Global Retailer. Meridian Retail Group unifies 22 regional e-commerce stacks into one headless platform—shared identity, cart, loyalty, and cross-channel inventory across 1,400 stores—over 18 months ($42M), strangler cutover only, no acceptable downtime.
- Case B: Cloud-to-Cloud Migration of 50 Legacy Applications. Kepler Insurance must migrate 50 critical apps from AWS and on-prem to Azure before contract expiry—18 months, $31M remaining— with zero-downtime claims, SOX-ready audit trail; 42 apps remain, 11 have no owner, and recent waves are over budget with post-go-live incidents.
- Case C: Customer 360 on Databricks for a Global Building Materials Manufacturer. Nordstar Materials must build a governed Customer 360 data product on Databricks, connecting sales, distributor, e-commerce, logistics, and product master data across 38 countries. Use only in the Data module.
---


# Reference Cases

Practice runs on your real current project first — that's always the highest-signal practice. Fall back to a reference case only when (a) you have no active project, or (b) an NDA prevents committing artifacts to a shared repo.

Three cases are available. **Pick one and stay on it for the entire module** — your kata outputs are designed to compound on the same project, and switching cases mid-module breaks that chain.

- **Case A** or **Case B** — for any role module.
- **Case C** — only in the Data module, where a kata needs a more technical data-platform scenario than Case A or Case B can provide.

---

## Case A — Omnichannel Commerce Platform for a Global Retailer

> **Meridian Retail Group is unifying 22 country sites, 12 mobile apps, and 1,400 in-store POS systems into a single headless commerce platform with shared identity, cart, and loyalty — 18 months, $42M, no Big Bang cutover.**

### Client snapshot

| | |
|---|---|
| Name | Meridian Retail Group (MRG) |
| Industry | Multi-category retail — home goods, electronics, fashion |
| Footprint | 1,400 stores across 22 countries (EU, APAC, North America) |
| Headcount | 12,000 employees |
| Revenue | $8.2B annual |
| Digital share | 31% of revenue, growing 18% YoY |

### The project

MRG grew through acquisitions: each region runs its own e-commerce stack (some Shopify, some bespoke .NET), its own mobile app, and its own loyalty program. There is no unified customer identity, no shared inventory view between online and store, and no shared promotions engine. The board approved an 18-month program to consolidate onto a single headless commerce platform with one customer identity, one cart, one loyalty program, and a live inventory view across channels.

Discovery wrapped two months ago. Phase 1 (unified identity + cart + checkout) is being built now. Phase 2 (loyalty + cross-channel inventory) starts in month 8. Phase 3 (ML personalization, marketing automation) starts in month 14. There is no acceptable downtime window — stores must keep selling throughout.

### Constraints

- **Budget:** $42M over 18 months, with quarterly stage gates.
- **Timeline:** Phase 1 GA in month 8; full program complete in month 18.
- **Regulatory:** GDPR (EU), CCPA (California), PCI-DSS Level 1, PSD2 SCA for EU payments, local payment-method requirements (Postepay/Satispay in Italy, PayPay in Japan, Klarna across Nordics).
- **Technical:** Must coexist with legacy SAP ERP (inventory ground truth) and 6 regional CRMs that will not be migrated in this program. Strangler-fig pattern mandated by CTO — no rip-and-replace.
- **Organizational:** Three SI partners involved (the firm running this course is one). Internal MRG product team is junior and learning the platform alongside delivery.

### Stakeholders

| Name | Role | Wants | Worries about |
|------|------|-------|---------------|
| Eva Müller | VP Digital (sponsor) | Personalization, faster release cadence | Board update visibility, regional GM resistance |
| Tomás Reyes | Lead Architect | Clean strangler-fig, no vendor lock-in | Headless platform becoming the new monolith |
| Sarah Chen | Head of CX | One customer identity, one loyalty | In-store experience regression during rollout |
| David Park | Head of Retail Ops | Stores keep selling, POS doesn't break | Store staff retraining cost, peak-season risk |
| Marco Rossi | Regional GM, Italy | Local payments, local language nuance | Italian customers churning to local competitors |
| Junichi Tanaka | Regional GM, Japan | PayPay support, native mobile UX | Westernized UX being forced on JP customers |
| Asha Sundaram | Head of Privacy & Legal | GDPR/CCPA compliance baked in | Cross-border data flows, consent management |
| Lena Park | Internal Product Lead (MRG) | Team upskilling, knowledge transfer | Being left with a platform they can't operate |

### Team

~80 people across three SIs and MRG. Six product squads (8–10 people each), one BA cell (4 people), one QA chapter (2 leads + 8 engineers), one architecture team (1 lead + 3), two PMs, one delivery manager, three embedded designers. Mixed seniority — about a third of the squad engineers are mid-level or junior.

### Current pain points

- Customer creates an account on the web, can't use it in-store. Store staff manually retype emails into the POS to look up loyalty.
- Inventory shown online doesn't match what's in store. ~7% of "click & collect" orders are cancelled at pickup due to phantom stock.
- One customer can have 3–4 fragmented loyalty accounts across regions, with points not transferable.
- Mobile app crashes during peak — Black Friday 2024 had a 40-minute outage in the EU.
- Marketing can't run cross-channel campaigns; each region runs its own promotions, sometimes conflicting.
- Regions release at different cadences (Italy weekly, Japan monthly, US bi-weekly), making any shared change painful.

### Tech stack

- **Legacy (per region, varies):** Shopify Plus, custom .NET monoliths, Magento 2, on-prem Oracle DBs, SAP ECC for inventory and finance, region-specific CRMs (Salesforce, Hubspot, Dynamics).
- **Target platform:** commercetools (headless commerce), Apollo GraphQL gateway, microservices on AWS EKS, Kafka for eventing, React Native for mobile, Next.js for web, Auth0 for identity, Segment for CDP.
- **Data layer:** Snowflake for analytics, dbt for transformations, MRG keeps SAP as inventory ground truth (read-only sync to platform).

---

## Case B — Cloud-to-Cloud Migration of 50 Legacy Applications

> **Kepler Insurance must move 50 critical applications from AWS and on-prem into Azure within 18 months, with zero downtime on claims, full audit trail for SOX, and a portfolio that includes 11 apps with no current owner.**

### Client snapshot

| | |
|---|---|
| Name | Kepler Insurance Holdings |
| Industry | Property, casualty, and health insurance |
| Footprint | 5 countries (US, UK, Germany, Brazil, Japan) |
| Headcount | 6,500 employees |
| Premiums written | $11B annual |
| History | Grew via 4 acquisitions in 8 years; never fully integrated the stacks |

### The project

A new CIO (Daniel Brooks, started 14 months ago) signed a strategic deal with Microsoft and committed to moving Kepler's full application portfolio to Azure. AWS contract expires in 18 months and cannot be renewed (a hard date). Target outcomes: 30% infrastructure cost reduction, unified governance, simpler compliance reporting, decommissioning of three remaining on-prem data centres.

The program is 6 months in. 8 of 50 applications have been migrated (mostly the lowest-risk Tier 3 systems). 42 remain. Two recent Tier 2 migrations had post-go-live incidents. The CFO is asking pointed questions about the 40% average overrun on completed waves. The program needs to stabilize.

### Constraints

- **Budget:** $36M total. $5M already spent. $31M remaining for 42 applications.
- **Timeline:** AWS contract expires in 18 months — non-negotiable cutover deadline.
- **Regulatory:** SOX, GDPR (EU operations), HIPAA (US health insurance subsidiary), LGPD (Brazil), APPI (Japan), local financial-services audit requirements.
- **Operational:** 99.95% SLA on Policy Admin and Claims systems. Zero downtime for claims processing during business hours. No production traffic mirroring allowed for security reasons.
- **Organizational:** Legacy infra team is being downsized after migration — motivation and knowledge-retention risk. 11 applications have lost their original owners.

### Stakeholders

| Name | Role | Wants | Worries about |
|------|------|-------|---------------|
| Daniel Brooks | CIO (sponsor) | Migration done on time, cost target hit | Personal reputation on this deal |
| Marta Silva | CFO | Cost reduction realized, no more overruns | Whether the 30% target is achievable |
| Hans Becker | Head of Claims | Claims engine survives migration intact | Any downtime during US business hours |
| Asha Anand | Head of Compliance | Audit trail on every migration decision | Going live without GDPR Article 30 updates |
| Yuki Tanaka | Head of Japan ops | Local data residency maintained | APPI compliance, Japanese-language outage comms |
| Wei Chen | Migration Delivery Lead | Realistic estimates, fewer post-cutover incidents | The next "mystery app" wave |
| Application owners (×39) | Varies | Their app keeps working | Becoming the post-mortem owner |
| Microsoft FastTrack lead | Partner | Smooth Azure adoption | Being blamed for migration delays |

### Team

~85 FTE on the program at any time, mixed between Kepler staff and SI partner. Per Tier 1 app: a squad of 6–8 (1 architect, 2 cloud engineers, 1 SRE, 2 app devs, 1 QA, sometimes 1 compliance analyst). Tier 2 and Tier 3 apps share squads. One program manager, three delivery leads (Wei is one), two principal architects, a dedicated compliance liaison.

### Current pain points

- 6 of 8 completed migrations had post-go-live incidents. Most caused by monitoring/alerting gaps in the new environment.
- Estimation accuracy is poor — 40% over-budget on completed waves on average.
- Knowledge gaps: 4 applications have no documentation. 7 have no current owner (devs left, business owner reassigned).
- Compliance documentation lags every migration by 2–3 weeks. Audit risk is rising.
- Application-discovery questionnaire return rate is ~60%. App owners don't show up to assessment workshops.
- One application (NOTIFY-WORKER-V2) makes outbound calls to 7 external SMTP servers including one in Russia, and nobody can explain why.

### Tech stack

- **Source (varies):** AWS (EC2, RDS, Lambda — primary), three on-prem data centres (VMware, Oracle, IBM mainframe still in scope but NOT migrating in this program), a small Azure footprint from one acquisition.
- **Languages in portfolio:** Java (1.6 through 17), .NET Framework 4.x, .NET Core, Node.js, Python, PHP 5.x, COBOL (mainframe interfaces only), some Ruby.
- **Target:** Azure (AKS for containers, Azure SQL, Azure Functions, Azure DevOps, Microsoft Entra ID for identity, Azure Monitor + Application Insights for observability, Azure Policy for governance).
- **Migration patterns in use:** Rehost (lift-and-shift), Replatform (lift-and-reshape), Refactor (containerize + modernize), Retire, Retain (mainframe stays).

---

## Case C — Customer 360 on Databricks for a Global Building Materials Manufacturer

> **Nordstar Materials wants to build a governed Customer 360 data product on Databricks for 38 countries, connecting direct sales, distributor orders, e-commerce, logistics, and product master data so regional commercial teams can identify strategic customer needs earlier and act on them consistently.**

Use this case **only in the Data module**.

### Client snapshot

| | |
|---|---|
| Name | Nordstar Materials Group |
| Industry | Building materials — cement, aggregates, insulation, façade systems, and dry-mix products |
| Footprint | Manufacturing in 24 countries; sales in 38 countries across Europe, North America, LATAM, and APAC |
| Headcount | 42,000 employees |
| Revenue | $18.6B annual |
| Commercial model | Mix of direct enterprise sales, distributor networks, contractor portals, and project-based tenders |

### The project

Nordstar sells to global construction groups, regional distributors, public infrastructure buyers, and thousands of contractors. Customer data is fragmented across SAP ECC, SAP S/4HANA pilots, Salesforce instances, distributor EDI feeds, e-commerce portals, logistics systems, and local spreadsheets. The same customer can appear as a legal entity, ship-to location, distributor account, contractor profile, and project participant with no reliable linkage.

The Chief Data Officer approved a 12-month program to build a Customer 360 data product on Databricks. The first release must support three high-value use cases: global account visibility for strategic customers, next-best-offer signals for regional sales teams, and early warning on churn or volume shift through distributor and logistics patterns.

Discovery starts with business needs and strategic commercial questions, not with source-system inventory. The data team must translate those needs into data contracts, entity-resolution logic, quality rules, feature tables, and governed access patterns that local markets can trust.

### Constraints

- **Budget:** $9.5M over 12 months, with a release every 10 weeks after the first 14-week foundation phase.
- **Timeline:** First usable Customer 360 slice for 5 pilot countries by month 4; global rollout by month 12.
- **Regulatory:** GDPR, local data-residency rules, distributor-contract confidentiality, anti-bribery controls for public-sector tender data.
- **Technical:** Databricks is the approved platform. SAP remains the system of record for orders and finance. Salesforce remains the engagement system. Master-data ownership is split between global and country teams.
- **Organizational:** Regional sales teams distrust global data because previous dashboards showed wrong customer hierarchies and stale distributor volumes.

### Stakeholders

| Name | Role | Wants | Worries about |
|------|------|-------|---------------|
| Karin Dahl | Chief Data Officer (sponsor) | A trusted data product tied to strategic commercial decisions | Another warehouse project that starts with ingestion and never changes field behavior |
| Mateo Ruiz | Global VP Sales | One view of strategic accounts across countries | Losing regional nuance in global account hierarchies |
| Priya Nair | Head of Data Platform | Reusable lakehouse patterns, clean governance, reliable pipelines | Country teams bypassing the platform with shadow spreadsheets |
| Elise Fournier | Master Data Lead | Customer hierarchy and product taxonomy quality improved | Being blamed for source-system errors she cannot fix alone |
| Omar Haddad | Regional Sales Director, MENA | Better project and contractor signals | Global model missing distributor relationships |
| Julia Weber | Data Protection Officer | GDPR-compliant access and minimization | Combining commercial and contact data without clear purpose |
| Victor Chen | Analytics Engineering Lead | Data contracts, testable transformations, lineage | Ambiguous business definitions turning into brittle pipelines |

### Team

~45 people across Nordstar and the SI partner. One data-product team (product owner, data architect, analytics engineer lead, 4 analytics engineers, 3 data engineers, 2 ML engineers, 2 QA/data-quality engineers, 1 data steward), one platform enablement team, one governance cell, and five country pilot representatives. Sales operations and master-data teams join weekly definition and validation sessions.

### Current pain points

- Global account managers cannot see total customer revenue across legal entities, countries, distributors, and project sites.
- Customer hierarchy matching is manual and inconsistent. The same multinational construction group appears under 17 naming variants across SAP and Salesforce.
- Distributor sell-through data arrives as EDI, CSV, and portal exports with different customer and product identifiers.
- Sales teams receive dashboards 10–15 days after month close, too late to act on demand shifts.
- Product master data differs by country, blocking reliable margin and product-mix analysis.
- Previous churn models failed because they used direct orders only and ignored distributor stock movement and project lifecycle signals.
- Local markets maintain spreadsheet exceptions for strategic accounts that are not visible to global teams.

### Tech stack

- **Source systems:** SAP ECC, SAP S/4HANA pilots, Salesforce Sales Cloud, distributor EDI feeds, contractor portal PostgreSQL databases, e-commerce event streams, WMS/TMS logistics systems, product master data from SAP MDG and local PIM tools.
- **Target platform:** Databricks Lakehouse Platform on Azure, Delta Lake, Unity Catalog, Delta Live Tables, Databricks Workflows, MLflow, Power BI semantic models.
- **Data patterns:** Medallion architecture, data contracts for priority sources, entity resolution for customer hierarchies, data-quality rules as pipeline gates, feature tables for churn and next-best-offer models.
- **Governance:** Unity Catalog for access control and lineage, country-level row filters, PII tagging, steward-owned quality thresholds, GDPR purpose mapping for each Customer 360 data domain.

---

## When to pick which case

Case A and Case B work for every role module. Pick based on what's closer to your actual context — your kata outputs will feel more useful when the case shape matches the work you do.

- **Case A** is greenfield-heavy, customer-facing, design-rich, with strong product/UX dimensions and multi-region complexity.
- **Case B** is brownfield-heavy, internal-facing, compliance-rich, with strong governance/risk dimensions and legacy-system archaeology.
- **Case C** is data-platform-specific, commercial-data-heavy, and technically deeper on Databricks, governance, entity resolution, and analytics engineering. Use it only in the Data module.

If your day job is closer to one of these shapes, pick that one. If you're not sure, default to Case A — it tends to surface more cross-functional questions for newer learners.

---

## Reference-case rotation matrix

The diversity gate (rule 37 of the bootcamp notes-n-rules) requires that across the ten role modules, neither Case A nor Case B dominates more than 6 of 10 modules. Case C is reserved for the Data module. The matrix below is the **proposed rotation** — role-module leads may swap with adjacent modules but should keep the 6-of-10 cap.

| Module | Role | Reference case | Why this case fits |
|--------|------|----------------|--------------------|
| 100 | Consulting / SME | Case A | Multi-stakeholder discovery surfaces well in the Meridian board context |
| 200 | PROD/BA | Case B | Migration backlog forces sharp prioritisation and rigorous estimation |
| 300 | Design | Case A | Customer-facing UX, multi-region brand, accessibility constraints |
| 400 | Architecture | Case B | Brownfield, strangler-fig, compliance-rich; rich ADR practice |
| 500 | Engineering | Case A | (Engineering team owns the case choice; placeholder.) |
| 600 | QA | Case B | Zero-downtime SLA on claims; production-traffic-mirroring forbidden surfaces real test design |
| 700 | Data | **Case C** | Databricks + medallion + entity resolution; Case C is data-platform-specific |
| 800 | Infra & Operations | Case B | AKS, Entra ID, Azure Monitor — operational maturity is the headline |
| 900 | Security | Case B | SOX + GDPR + HIPAA + LGPD + APPI in one portfolio surfaces deep threat-modelling work |
| 1000 | Management | Case A | Multi-SI co-delivery, regional GM politics, board sponsor — leadership surface area |

Distribution check: Case A appears in 4 modules (100, 300, 500, 1000), Case B in 5 (200, 400, 600, 800, 900), Case C in 1 (700). Within the 6-of-10 cap.

The three cross-cutting series in the AI Factories & EPAM foundation module — Series A on Case A, Series B on Case B, Series C on Case C — show the foundation cohort that the same end-to-end shape works on all three cases.

---

## Kata hooks per case

Each case below ends with a **Kata hooks** sub-section: a flat catalogue of role-specific tasks the case naturally surfaces. Kata authors pick from this catalogue when binding a series to the case. The hook list is suggestive, not exhaustive — add to it when a role module ships.

### Case A — Kata hooks (by role)

| Role | Kata hook |
|------|-----------|
| Consulting / SME | Score 10 candidate AI initiatives against Meridian's board-stage gates for value × feasibility |
| Consulting / SME | Draft the Meridian Constitution v0 (project context one-pager) from the discovery brief |
| PROD/BA | Write the Phase-1 PRD pack (problem, scope, anti-scope, success metrics, rollout) for unified cart |
| PROD/BA | Convert the eight stakeholder concerns into a prioritised risk register with mitigations |
| Design | Generate three accessible mobile-app flows for click-and-collect with Italian and Japanese local nuance |
| Design | Build a critique deck comparing the current EU app onboarding against a Lovable prototype |
| Architecture | Draft the headless-commerce C4 set (Context, Container, Component) for the cart microservice |
| Architecture | Write the ADR for the strangler-fig boundary between commercetools and the legacy Magento storefront |
| Engineering | (Owned by engineering team.) |
| QA | Author the end-to-end test plan for one-customer-identity rollout with cross-region session continuity |
| QA | Generate adversarial test cases for the GDPR consent layer using a fresh-session adversarial kata |
| Data | (Use Case C for data modules.) |
| Infra & Operations | Draft the AWS EKS multi-region SRE runbook for Phase-1 cart, including peak-season scale-out |
| Security | Build the PCI-DSS Level 1 evidence map for the new cart and identity service |
| Management | Generate the monthly board update from the program dashboard (RAG status, burn, top-3 risks) |

### Case B — Kata hooks (by role)

| Role | Kata hook |
|------|-----------|
| Consulting / SME | Score the 42 remaining Kepler applications on migration value × risk using the 6Rs as a feature vector |
| Consulting / SME | Draft the application-owner-discovery questionnaire and the AI-assisted intake summariser |
| PROD/BA | Rebuild the cost-model for the next four waves with sensitivity on the 40% overrun trend |
| PROD/BA | Generate the "mystery app" intake checklist for the 11 unowned applications |
| Design | Build a one-page operational dashboard mock for the Migration Delivery Lead (Wei) |
| Architecture | Author the Azure AKS landing-zone diagram and the per-app target-state pattern selector (Rehost vs Replatform vs Refactor) |
| Architecture | Write the ADR for the mainframe-stays decision and how downstream consumers reach it through Azure |
| Engineering | (Owned by engineering team.) |
| QA | Design the zero-downtime cutover test plan for one Tier-1 Policy Admin app |
| QA | Author the production-traffic-mirror-forbidden test strategy and a synthetic-load equivalent |
| Data | (Use Case C for data modules.) |
| Infra & Operations | Generate the Azure Monitor alert pack for one migrated app, derived from the AWS CloudWatch alarms it replaces |
| Infra & Operations | Build the FinOps tag taxonomy and the cost-anomaly query set for the migrating portfolio |
| Security | Build the SOX evidence pack for one wave: change tickets, approvals, segregation-of-duties checks, lineage |
| Security | Threat-model the NOTIFY-WORKER-V2 outbound-SMTP mystery (the Russia hop) and write the mitigation memo |
| Management | Generate the CFO answer-deck on the 40% overrun trend, with three corrective scenarios |

### Case C — Kata hooks (Data module only)

| Role | Kata hook |
|------|-----------|
| Data | Translate the global-account-visibility need into a Customer 360 data contract and a Unity Catalog access plan |
| Data | Resolve the 17 naming variants of one multinational construction group into a single customer hierarchy |
| Data | Build the Bronze→Silver→Gold pipeline for distributor sell-through with data-quality gates as pipeline stops |
| Data | Engineer the churn feature table combining direct orders, distributor stock movement, and project lifecycle signals |
| Data | Generate the GDPR purpose-mapping for each Customer 360 domain and the corresponding row-filter set |
| Data | Author the data-product onboarding doc that a regional sales analyst can self-serve from |

---

## Persona seeds

Every series binds to one or two **personas** — concrete people inside the case the learner is producing artefacts for. The personas below are seed identities; expand them in the module-level `0 — Role Context` section when needed.

### Case A — persona seeds

- **Eva Müller** (VP Digital, sponsor) — wants board-ready narratives every six weeks, no surprises. Reads a one-pager, asks two questions, decides. Allergic to jargon.
- **Tomás Reyes** (Lead Architect) — defends the strangler-fig boundary daily. Will read a 20-page ADR if it's clean. Hates re-litigation of settled decisions.
- **David Park** (Head of Retail Ops) — measures everything in store-uptime hours. Will flag any change that risks the POS. Trusts test plans more than promises.
- **Lena Park** (Internal Product Lead, MRG) — learning the platform alongside delivery. The post-SI handover lands on her. Cares about runnable artefacts she can operate without the SI team.

### Case B — persona seeds

- **Daniel Brooks** (CIO, sponsor) — committed publicly to the migration; cannot slip. Reads exec dashboards weekly. Trusts numbers; distrusts narratives.
- **Wei Chen** (Migration Delivery Lead) — running the wave plan. Estimation accuracy is his career risk. Wants confidence intervals, not single numbers.
- **Asha Anand** (Head of Compliance) — wants Article 30 records updated *before* go-live, not after. Will block a wave on missing evidence.
- **Application owners (×39)** — composite persona. Half are engaged; half ghost the intake questionnaire. Need both push (deadline) and pull (one-pager that saves them time).

### Case C — persona seeds

- **Karin Dahl** (CDO, sponsor) — burned by a previous warehouse program that delivered nothing. Wants the first usable slice in month 4, demonstrably tied to a strategic commercial question.
- **Omar Haddad** (Regional Sales Director, MENA) — distrusts global data because distributor relationships are missing. Will validate the slice or torpedo it. Wants distributor sell-through visible.
- **Elise Fournier** (Master Data Lead) — owns hierarchy quality but cannot fix all source-system errors alone. Wants the data product to *route* her work, not expose her blame surface.
- **Victor Chen** (Analytics Engineering Lead) — wants data contracts, testable transformations, lineage. Will not ship pipelines on ambiguous business definitions.

---

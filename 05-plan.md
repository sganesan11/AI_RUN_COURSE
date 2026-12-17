---
buyer: Meridian Retail Group
project: Real-Time Predictive Stock Availability
kata_id: 10.W.6
inputs: [02-solution.md, 03-staffing.xlsx, 04-estimate.xlsx]
status: Proposed rollout plan; client approvals and commercial gates pending
---

# 05-plan.md — Implementation, Governance and Adoption Plan

## Delivery baseline

**Proposed kickoff:** 15 January 2027 (from RFP). **Pilot duration:** 12 weeks, ending 8 April 2027 if kickoff is unchanged. **Scope:** up to 50 stores; POS→OMS reconciliation, ML stock-availability scoring, checkout warnings and store-associate workflow. **Commercial gate:** €150,000 cap, subject to a costed estimate and client approval. Dates below are planning targets, not approved commitments. If prerequisites are late, the steering committee must approve a revised baseline or change request; do not silently absorb delay.

## 1. Milestones and decision gates

| Milestone | Target date | Entry criterion | Exit criterion / evidence | Accountable owner |
|---|---|---|---|---|
| **M0 — Mobilize** | **15 Jan 2027** | Contract, funding cap, named client sponsor and core owners confirmed; specialist discovery route agreed | Signed RACI, access plan, dependency log, governance calendar, approved initial scope | EPAM delivery lead + Meridian executive sponsor |
| **M1 — Feasibility gate** | **28 Jan 2027** | POS/OMS test access and historical-data extract available; discovery underway | Interface inventory, data-readiness report, p95 latency test plan, baseline KPI definition, ML evaluation metric, privacy screening and 50-store rollout plan signed | Meridian IT lead + EPAM architecture/ML leads |
| **M2 — Integrated MVP gate** | **25 Feb 2027** | M1 approved; approved test data and subcontract terms; checkout release slot reserved | Versioned POS adapter, reconciliation and inference API, trained baseline/model-card draft, associate MVP, checkout warning integration, security/CI evidence, rollback plan | EPAM engineering lead + Meridian e-commerce lead |
| **M3 — Pilot rollout gate** | **25 Mar 2027** | M2 signed; store readiness verified by Week 4; training and monitoring prepared | Staged rollout to up to 50 stores, per-wave go-live checks, p95 performance evidence, champion feedback, defects/rollback log and active KPI tracking | Meridian store-operations lead + EPAM QA lead |
| **M4 — Technical acceptance and handover** | **8 Apr 2027** | Pilot operational or exceptions approved; runbooks and support owners available | Signed technical acceptance or exception register, operating handover, compliance evidence, interim cancellation KPI readout and priced optional 6–8-week observation plan | Meridian executive sponsor + EPAM delivery lead |

**Acceptance distinction:** The RFP's ≥25% cancellation-reduction target is a business outcome. With stores going live in waves, Week-12 technical acceptance does not guarantee sufficient post-launch observations to demonstrate it. A separately approved 6–8-week measurement window may be required. Proposed service thresholds are p95 checkout inference ≤500 ms and p95 POS-event-to-OMS freshness ≤2 seconds, with load and clock definitions signed at M1.

## 2. Governance cadence and decision rights

| Forum | Cadence | Attendees | Decisions and escalation |
|---|---|---|---|
| **Steering committee** | Monthly and at M1–M4 gates; extraordinary meeting within 2 business days for critical blockers | **Meridian executive sponsor (name to be confirmed at M0)**, Meridian IT and operations leads, EPAM delivery lead, commercial/security representatives as needed | Sponsor has **proposed written authority**, to be confirmed at M0, to approve client-side policy, budget, rollout pauses and escalations; contractual changes require both parties' authorized signatories. |
| **Sprint planning/review** | Biweekly (two-week sprints), plus weekly integration checkpoint | EPAM engineering/ML/QA leads, N&N or verified POS specialist, Meridian product owner and e-commerce/POS SMEs | Product owner prioritizes within approved scope; engineering lead accepts technical evidence; neither can unilaterally increase price, scope or release risk. |
| **Retrospective** | Biweekly at sprint end | Delivery team, product owner, store champion representative during rollout | Agree 1–3 corrective actions with owners and due dates; track completion in the backlog; material changes go to steering/change control. |
| **Go-live readiness huddle** | Daily during each store wave and first five business days of hypercare | Store-operations lead, store champions, service desk, EPAM QA/integration lead | Go/no-go for each wave against checklist; operations lead may pause rollout for safety, data or service failures and escalate to steering. |

**Executive sponsor:** Meridian's authorized omnichannel/retail-operations executive, **named individual pending client nomination at M0**. Do not treat a role title as evidence of delegated authority; obtain written decision rights and backup delegate before kickoff.

## 3. Change-management plan

### Resistance handling

| Scenario | Response pattern | Owner / escalation |
|---|---|---|
| **Skeptical POS engineer:** concerns about stale feeds, load or unsafe stock promises | Co-design latency and rollback tests, publish source-to-OMS timing evidence, run a supervised shadow mode before enabling checkout decisions; log unresolved technical objections | Integration lead; escalate failed M1/M2 gate to steering |
| **Anxious business analyst / store associate:** worries about incorrect substitutions or changed responsibilities | Walk through real pick-list exceptions, provide decision override and feedback path, pair with a champion for first shifts, publish how overrides affect model-quality review | Meridian operations/product owner |
| **Busy store manager:** no time for training or rollout preparation | Schedule a 20-minute readiness walkthrough in existing store meeting, give a one-page checklist, protect champion time and defer waves failing readiness | Store-operations lead; escalate repeated missed readiness to sponsor |

### Adoption measures (review weekly during rollout)

| Observable behavior | Measure and target (proposed) | Response if off target |
|---|---|---|
| **Stores actually use the workflow** | ≥80% of eligible pilot-store pick lists handled through the new workflow within 2 weeks of each store go-live; count from application events | Champion visit and usability review; do not equate training attendance with adoption |
| **Exceptions are handled safely** | ≥95% of stockout/substitution exceptions have a recorded outcome or override reason by end of next business day | Review UI friction and escalation workflow; sample unresolved cases |
| **Feedback changes the product** | At least one champion-raised issue per sprint triaged, with disposition and owner recorded in the backlog; review closure rate at retro | Escalate untriaged items to product owner and steering if systemic |

### Champion network

- **Network:** One nominated **store champion per rollout wave**, plus one Meridian e-commerce/checkout champion and one POS/OMS technical champion; exact number of waves and people fixed in M1 rollout plan.
- **Protected time:** Store champions **10% of weekly capacity** during readiness and first two weeks after their store's go-live; central technical/product champions **5%** during build and rollout, subject to Meridian staffing approval.
- **Responsibilities:** Validate local workflows, surface resistance, demonstrate overrides, collect structured feedback, help peers and attend weekly champion huddles; champions do **not** approve production security exceptions or contractual changes.
- **Support:** EPAM adoption lead supplies a short playbook, feedback form and escalation channel; operations owner tracks participation and ensures coverage during leave.

## 4. Stakeholder map

| Stakeholder | Interest | Influence | Key concerns | Engagement signal to monitor |
|---|---|---|---|---|
| **Meridian executive sponsor** (individual to be named) | Cancellation reduction, revenue recovery, €150k control | **High** | ROI credibility, store disruption, unresolved decisions | M1–M4 gates signed within 2 business days; no critical escalation older than 5 business days |
| **Meridian store-operations lead and champions** | Reliable pick lists and workable substitutions | **High** | Associate workload, training time, customer disappointment | ≥80% workflow adoption; champion attendance ≥75%; exception backlog trend |
| **Meridian POS/OMS and e-commerce owners** | Safe integrations and checkout performance | **High** | Vendor access, ≤2 s feed, ≤500 ms inference, release risk | Interface actions closed by due date; p95 telemetry and release approvals |
| **EPAM delivery/engineering team** | Feasible scope, quality gates, margin protection | **Medium** | Late dependencies, N&N capacity, rework, burnout | Sprint commitment completion ≥80%; blocked items >2 business days escalated |

## 5. Communications plan derived from influence and needs

| Audience | Why this cadence | Content | Channel and cadence | Owner |
|---|---|---|---|---|
| **High-influence Meridian executive sponsor** | Makes funding/policy decisions but needs exceptions, not daily task noise | One-page milestone RAG, budget exposure, adoption/KPI trend, top three decisions and owners | **Monthly steering pack**, plus **within 1 business day** for a critical gate/budget/privacy exception | EPAM delivery lead |
| **EPAM delivery/engineering team** (medium influence, high operational dependency) | Needs frequent blocker resolution and feedback to protect the 12-week critical path | Sprint goals, integration risks, blocked tasks, quality evidence, champion feedback and retro actions | **Twice-weekly delivery sync**, **biweekly sprint review and retro**, shared backlog updated daily | EPAM engineering lead |

Store operations and technical client owners also participate in weekly readiness/integration forums, but the two contrasting audience plans above demonstrate the required differentiated cadence.

## 6. Change control, monitoring and handover

1. Record each proposed change with scope, client dependency, effort, cost, schedule and privacy/security impact; obtain approval from authorized parties before implementation.
2. Track milestone RAG, p95 latency, defect severity, store-wave readiness, adoption, override rate and KPI baseline weekly; steer on trends rather than anecdotal training completion.
3. Escalate critical production/privacy defects immediately and pause affected rollout waves; keep a tested rollback path and named incident commander.
4. At M4, transfer runbooks, model card, alert thresholds, known defects, data retention responsibilities, champion support materials and a separately priced outcome-observation proposal.

**Out of scope:** ERP/WMS replacement, consumer mobile redesign, rollout beyond 50 stores, enterprise device procurement, post-pilot 24×7 operations and any unapproved data sharing. All dates, staffing percentages and targets are **proposals requiring client validation**.

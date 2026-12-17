---
buyer: Meridian Retail Group
project: Real-Time Predictive Stock Availability & Omnichannel Inventory Reconciliation
kata_id: 10.W.8
inputs: [00-rfp.md, 01-qualification.md, 02-solution.md, 02-review.md, 03-staffing.xlsx, 04-estimate.xlsx, 05-plan.md, 06-ai-native.md]
status: Consolidated conditional-bid draft; not authorized for RFP submission
---

# 07-proposal-pack.md — Meridian Retail Group Proposal Pack

## 1. Executive summary

**Fewer cancelled Click & Collect orders, without replacing Meridian's legacy estate.** We propose an EPAM-led, EPAM-accountable **12-week pilot for up to 50 stores** that reconciles legacy POS events with OMS availability, trains and evaluates a stock-availability model, provides checkout-time inference and warning integration, and supports store associates with pick-list/substitution workflows. The RFP targets **≤500 ms checkout inference, ≤2-second POS feed latency, ≥25% fewer pickup cancellations and €1.8 million annualized basket revenue recovery**. These are buyer targets, not yet demonstrated supplier outcomes.

**Why this approach can win:**

1. **Measured checkout confidence:** Instrument p95 latency, inventory freshness, model quality and a safe stale-data fallback, with evidence at each phase gate.
2. **Pilot-first modernization:** Integrate POS→OMS and the associate workflow across 50 stores without enterprise ERP/WMS replacement; use staged rollout, store champions and rollback controls.
3. **Business value with governance:** Define a defensible cancellation baseline, model card, privacy/AI Act review, audit trail and technical acceptance separate from business-outcome measurement.

**Delivery and commercial stance:** Four gated phases: feasibility (Weeks 1–2), build/integrate (3–6), validate/roll out (7–10), stabilize/handover (11–12). **Balanced staffing** combines onshore leadership with offshore engineering and specialist POS support. Recommend **hybrid commercial terms**, with capped discovery followed by a fixed-price, acceptance-gated MVP, subject to Meridian approval and a **total authorized pilot cap of €150,000**. The detailed estimate is **not priced to completion**: approved rates, hosting/licences, N&N fees and contingency validation are outstanding. The provisional 16% contingency reserve is distinct from the 12% target margin; neither is an approved quote.

**Top delivery risk and mitigation:** Legacy POS access/data quality may prevent the ≤2-second feed and ≤500 ms checkout objectives. Mitigate with a paid Phase-1 connector/data spike, representative feeds, clock-aligned p95 load tests, signed acceptance definitions, and a documented fallback/stop gate. The 25% cancellation-reduction target may require a **separately contracted 6–8-week observation window** beyond Week-12 technical acceptance.

**Accountability and proof:** **Proposed delivery lead:** EPAM Delivery Lead, **named individual to be assigned and approved before bid**. **Retail reference:** **verified named EU omnichannel/BOPIS customer reference required before bid**; no client endorsement is claimed. The specialist POS subcontractor **N&N is an unverified scenario placeholder**; procure a verified supplier/LOI or approved fallback before commitment. **Recommendation: BID WITH CONDITIONS; NO-BID if the critical gates cannot be met.**

## 2. RFP response matrix

| Evaluation criterion | Weight | How we propose to meet it | Evidence / gap |
|---|---:|---|---|
| **Technical architecture and latency feasibility** | **35%** | POS→OMS reconciliation, ML model development, checkout inference, p95 performance and freshness gates, fallback and phased rollout. | [02-solution.md](02-solution.md) phases/M1–M3; [05-plan.md](05-plan.md) milestones; [04-estimate.xlsx](04-estimate.xlsx) engineering effort. **Gap:** no measured latency benchmark yet. |
| **Domain expertise and retail references** | **25%** | Pilot-first BOPIS design, store-associate workflows, rollout champions and specialist legacy-POS integration. | [01-qualification.md](01-qualification.md) win themes; [02-solution.md](02-solution.md) outsourced capability; [05-plan.md](05-plan.md) change management. **Gap:** verified supplier and named retail reference. |
| **Pricing and commercial structure** | **25%** | Balanced resource mix, role/phase estimate, separately visible dependency/ramp/coordination impacts, contingency and margin; capped hybrid proposal within €150k if validated. | [03-staffing.xlsx](03-staffing.xlsx), [04-estimate.xlsx](04-estimate.xlsx). **Gap:** blank approved rates, supplier quote and hosting inputs; no final price breakdown. |
| **AI governance and regulatory compliance** | **15%** | Model card, human approval, GDPR/AI Act applicability and transparency review, subprocessor gate, documented tool allow-list and evidence-backed AI-native targets. | [02-solution.md](02-solution.md) compliance; [06-ai-native.md](06-ai-native.md) metrics/tool gate; [05-plan.md](05-plan.md) governance. **Gap:** legal/DPO approval and tool allow-list confirmation. |
| **Total** | **100%** | Conditional response, not a claim that all requirements have been met. | See open-items log below. |

**Submission rules:** The buyer requests a **PDF**, maximum **15 pages excluding cover/team bios**, by **21 December 2026 at 17:00 CET**. Explicit pricing and EU AI Act treatment are disqualification requirements. This Markdown pack is an internal assembly source, **not the final portal-ready PDF**.

## 3. Solution and delivery approach

**Architecture and scope:** Retain legacy ERP/WMS. Deliver POS event ingestion, OMS inventory reconciliation, historical-data readiness, baseline ML model/feature engineering and evaluation, checkout inference API, Meridian-owned checkout banner integration, and a store-associate MVP with training, per-wave readiness and hypercare. Model quality and throughput thresholds are proposed at Phase 1 and must be signed before fixed commitment. Device procurement, enterprise MDM replacement, broad ERP migration, consumer mobile redesign and post-pilot managed services are excluded.

**Phase boundaries:**

| Phase | Weeks | Gate evidence | Accountable role |
|---|---|---|---|
| Feasibility and mobilization | 1–2 | POS/OMS access, data profile, KPI baseline, ML metric, compliance screening and approved integration path | Delivery + ML + Meridian IT leads |
| Build, train and integrate | 3–6 | Tested adapters, trained/evaluated model, model-card draft, inference API, checkout integration, associate MVP and rollback design | Engineering + ML + e-commerce leads |
| Validate and roll out | 7–10 | p95 performance evidence, phased store rollout, training, hypercare, defects and adoption telemetry | QA + store-operations leads |
| Stabilize and hand over | 11–12 | Technical acceptance, runbooks, compliance evidence, interim KPI readout and priced optional observation plan | Delivery lead + client sponsor |

**Independent bid challenge:** The fresh-session review identified (1) missing ML/frontend/associate and outcome-measurement scope, (2) unverified N&N governance, and (3) unenforceable client dependencies. The revised solution adds explicit workstreams, subcontractor and data-protection gates, named client dependency roles, proposed contractual remedies and a pricing gate. **These are design corrections, not evidence that the supplier, contract or price is approved.** See [02-review.md](02-review.md).

## 4. Staffing and estimate

**Chosen variant:** Balanced, provisionally. Early onshore delivery/architecture coordination is paired with offshore data/POS, ML, API, associate-workflow and QA capacity, plus a separately identified POS specialist. Lean implies an indicative four-week extension and conflicts with the strict 12-week RFP; Fast adds early senior onshore capacity but increases commercial exposure. Detailed allocations and FTE-month calculations: [03-staffing.xlsx](03-staffing.xlsx), `Balanced` and `Recommendation` tabs.

**Commercial structure:** [04-estimate.xlsx](04-estimate.xlsx) separates role × phase effort, ramp inefficiency, dependency wait, specialist coordination, hosting/licences, risk-based contingency and profit margin. Its **16% reserve and 12% margin are illustrative inputs**, not accepted terms. No selling price is represented as validated until every rate and cost input is filled and the formula confirms **≤€150,000** with acceptable margin. Proposed **capped T&M discovery + fixed-price gated MVP** must be accepted by Meridian; the RFP permits fixed-price or capped T&M, so the hybrid structure is a negotiation proposal, not an assumed entitlement. EPAM carries fixed-scope delivery overruns; client-caused change and delay remedies require signed contractual terms.

**Risk and assumptions:** Top estimate risks are legacy POS feed availability/performance, ML data quality, client delays, POS specialist availability and privacy/AI approval. Each has an owner and active mitigation in `04-estimate.xlsx` → `Risks`; the `Assumptions` tab records measurable access dates, store readiness, latency tests and the €150k gate. No risk is presented as contractually transferred without agreement.

## 5. Implementation, governance and adoption

**Milestones:** M0 mobilize **15 Jan 2027**; M1 feasibility **28 Jan**; M2 integrated MVP **25 Feb**; M3 rollout **25 Mar**; M4 technical acceptance **8 Apr**. Dates assume the RFP's kickoff and remain subject to contract/access confirmation. The [05-plan.md](05-plan.md) contains entry/exit criteria and owners; [05-timeline.md](05-timeline.md) renders the dependency chain.

**Governance:** Monthly steering committee and phase gates with a Meridian executive sponsor whose **individual name and written authority must be confirmed**; biweekly sprint review and retrospective; daily wave-readiness huddles during rollout. Scope/budget changes require authorized signatories, not sprint-level discretion.

**Adoption beyond training:** A champion per rollout wave plus central e-commerce and POS/OMS champions, proposed 10% protected store-champion time and 5% central champion time; resistance response for skeptical engineers, anxious associates and busy store managers; measures include ≥80% eligible pick-list usage within two weeks of go-live, ≥95% exception outcome capture by next business day, and triaged champion feedback each sprint. These are proposed targets, not measured results.

## 6. AI-native delivery

AI assists intake, planning, build, validation, handoff and learning. Proposed targets are **L2 by M1** for intake/plan, **L2 by M2** for build, **L2 by M3** for validation/handoff, and **L1 by M3** for learning (L2 by M6 only if separately funded). Each has a numerator/denominator, evidence source and named risk in [06-ai-native.md](06-ai-native.md). EPAM DIAL, GitHub Copilot and M365 Copilot are **proposed tool baselines, not engagement-approved deployments**; validate current allow-list, licensing, data egress, security and actual cost before committing. No client PII enters unapproved AI tools. Human owners retain acceptance criteria, code/release approval, risk acceptance, client commitments, commercial changes and regulatory decisions.

**Evidence chain:** M500 PR/CI records, M600 QA evaluation/test reports, M800 telemetry/gateway logs and M900 security evidence should be cited **only when actual project artifacts and test results exist**. The available Kata 9 security materials are training artifacts for a different cart-api/JWT scope and **are not evidence of this Meridian POS/OMS pilot's production security posture**.

## 7. Reconciliation register

| Cross-artifact mismatch | Resolution in this pack | Remaining action |
|---|---|---|
| RFP strict 12 weeks vs Lean 16-week staffing hypothesis | Choose **Balanced**, target 12 weeks; Lean is not the proposed baseline. | Confirm resource availability and actual critical path. |
| Balanced staffing vs estimate phase allocation | Estimate embeds Balanced monthly allocations and splits three months into four phases using illustrative half-month mapping; **not a validated work breakdown**. | Reallocate role-days to signed phase deliverables; fill approved rates. |
| €150k cap vs unpriced staffing, subcontract, hosting and reserve | Treat cap as a **hard bid gate**, not as proof of affordability; separate contingency and margin. | Produce costed, approved price breakdown or re-scope/no-bid. |
| 25% cancellation reduction vs Week-12 technical acceptance | Separate technical handover from outcome measurement; optional 6–8-week observation separately priced. | Obtain buyer's written acceptance of measurement approach. |
| N&N placeholder vs critical-path supplier commitment | Disclose unverified specialist and require verified LOI/SOW or fallback before bid. | Procurement confirmation; no-bid if no viable path. |
| Meridian-owned frontend vs solution integration obligations | Meridian owns banner build/release; EPAM supplies API contract and test support. | Obtain named e-commerce owner and release slots. |
| Proposed tool use vs estimate/licence and governance | No tool is assumed approved or free; include licences/hosting in estimate or confirm client-provided approved capacity. | Tool allow-list, DPA, licence and budget sign-off. |
| M3 calendar vs 8 Apr pilot finish | Capture M3 metrics **by 8 Apr**, not automatically through 14 Apr; M6 is outside pilot. | Align final metric reporting to acceptance date. |
| EPAM-led subcontracted model vs 'turn-key' wording | Use **EPAM-led and accountable with disclosed specialist subcontractor**. | Legal/IP and subcontract terms. |
| Existing M900 cart-api threat model vs this retail inventory proposal | Do not claim reused security evidence proves pilot controls; request project-specific evidence. | Complete security threat model and validation for actual pilot architecture. |

## 8. Open-items log and bid decision gates

| Priority | Open item / decision | Owner role | Required by | Consequence if unresolved |
|---|---|---|---|---|
| **Blocker** | Costed role rates, N&N quote, hosting/licence forecast, contingency and margin prove ≤€150k | EPAM commercial + delivery leads | Before bid sign-off | Re-scope or **NO-BID** |
| **Blocker** | Verified POS specialist with named personnel, LOI/discovery SOW, privacy/IP terms or credible fallback | Procurement + integration lead | Before bid sign-off | **NO-BID** if critical capability unavailable |
| **Blocker** | Historical data, POS/OMS access, vendor support and store readiness commitments | Meridian IT/data/operations owners | Clarification and contract gate | Conditional scope/schedule; no unconditional fixed commitment |
| **Blocker** | Written acceptance of technical vs 25% business KPI measurement and any separately priced observation | Meridian sponsor + EPAM bid lead | Before proposal finalization | Re-negotiate outcome terms or **NO-BID** |
| **Blocker** | Named EPAM delivery lead and verifiable EU retail/BOPIS reference | EPAM account/bid lead | Before proposal finalization | Domain-reference scoring exposure |
| **Blocker** | GDPR, AI Act and Omnibus applicability, subprocessor/DPA and tool allow-list approval | Legal, DPO, security | Before client-data use; proposal approach before submission | Cannot assert compliance or enable unapproved tools |
| **High** | Validate performance test load/percentile/clock boundaries and ML accuracy gate | Architecture + ML + client IT | M1 / before fixed scope | Gate failure or change control |
| **High** | Client executive sponsor name and written decision rights; Champion network staffing | Meridian sponsor + operations | M0 | Escalation and adoption risk |
| **High** | Validate M500/M600/M800/M900 evidence actually applicable to this solution | Engineering/QA/platform/security leads | Before making evidence claims | Remove unsupported proof statements |
| **High** | Confirm proposed hybrid commercial model is acceptable; prepare mandatory explicit pricing | Procurement + EPAM commercial lead | Before 21 Dec 2026 submission | RFP disqualification / commercial mismatch |
| **High** | Format final response as ≤15-page PDF and submit via portal | Bid manager | **21 Dec 2026, 17:00 CET** | Disqualification if late or noncompliant |

**Clarification deadline:** **14 December 2026** per RFP; confirm whether questions were actually submitted before treating buyer responses as available.

## 9. Bid decision

**BID WITH CONDITIONS; NOT READY FOR UNCONDITIONAL SUBMISSION.** Advance only after commercial feasibility, critical POS capability, client dependency commitments, evidence-backed technical claims, compliant tooling and legal review are verified. If a blocker remains at the Go/No-Go gate, recommend **NO-BID** rather than an unsupported price or schedule promise.

### Source artifacts

- [00-rfp.md](00-rfp.md) — buyer scope, weights, dates and disqualification rules
- [01-qualification.md](01-qualification.md) — fit scores, win themes, deal-breakers and risks
- [02-solution.md](02-solution.md) — revised solution scope, phases and subcontractor governance
- [02-review.md](02-review.md) — adversarial critiques and patches
- [03-staffing.xlsx](03-staffing.xlsx) — Lean/Balanced/Fast variants and recommendation
- [04-estimate.xlsx](04-estimate.xlsx) — effort, costs, risk/assumption registers and commercial model
- [05-plan.md](05-plan.md) and [05-timeline.md](05-timeline.md) — milestones, governance, adoption and timeline
- [06-ai-native.md](06-ai-native.md) — per-phase maturity, measurable adoption and human-owned decisions

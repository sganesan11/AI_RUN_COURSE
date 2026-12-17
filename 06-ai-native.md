---
buyer: Meridian Retail Group
project: Real-Time Predictive Stock Availability
kata_id: 10.W.7
inputs: [01-qualification.md, 02-solution.md]
status: Proposed AI-native delivery targets; framework mapping and tool allow-list approval pending
---

# 06-ai-native.md — Measurable AI-Native Delivery

## Commitment and measurement basis

For the Meridian 12-week pilot (proposed kickoff **15 January 2027**), apply AI to **assist** requirements, engineering, QA and handover, not to approve business or regulatory decisions. The maturity targets below are **provisional working interpretations** of L1 (ad hoc assisted), L2 (repeatable, measured), and L3 (governed, evidence-backed). **Before bidding, map each target to the exact four dimensions and scoring anchors in EPAM AI-SDLC Maturity Framework Wide Theory §1.1; these were not supplied for verification.** Targets describe a delivery capability, not a claim that the organization already holds an assessed maturity rating.

**Months:** M1 = 15 Jan–14 Feb 2027; M2 = 15 Feb–14 Mar; M3 = 15 Mar–14 Apr. The contractual pilot ends **8 April**, so M3 evidence must be captured by that date; M6 = July 2027 is a proposed post-pilot follow-up **only if separately commissioned**. Each percentage is `qualifying items / all eligible items` during the stated measurement period. Eligible items and exclusions are frozen in the sprint baseline; an empty denominator is **N/A**, never 100%.

## Per-phase AI-native maturity targets

| SDLC phase | Target maturity by month | Adoption metric with denominator and evidence | Tooling baseline and allow-list status | Key risk / response |
|---|---|---|---|---|
| **Intake** | **L2 by M1** | **≥80%** of in-scope intake requests have an AI-assisted triage draft reviewed by a BA: numerator = reviewed drafts linked to intake tickets; denominator = all eligible intake tickets closed in M1. Evidence: Jira `ai-intake-reviewed` label + linked decision note. | **EPAM DIAL** for approved/sanitized text: *EPAM pre-approved baseline per kata reference; engagement-specific allow-list and data classification NOT YET CONFIRMED*. | Customer or POS data leakage into prompts; use synthetic/redacted inputs and log review, never paste raw PII. |
| **Plan** | **L2 by M1** | **≥75%** of committed user stories have AI-assisted acceptance-criteria drafts **approved by the product owner**: numerator = stories with reviewed AC version; denominator = all stories committed in M1 sprint baselines. Evidence: Jira AC history and reviewer identity. | **M365 Copilot** for internal planning documents: *named in kata pre-approved baseline; tenant entitlement, allow-list and client-data approval NOT YET CONFIRMED*. | Plausible but incorrect requirements; require traceability to RFP, human AC sign-off and change control. |
| **Build** | **L2 by M2** | **≥60%** of merged, eligible code PRs contain declared AI assistance and pass human review: numerator = merged PRs with `ai-assisted` declaration and reviewer approval; denominator = all merged eligible PRs in M2. Evidence: GitHub PR labels, reviews and CI logs. | **GitHub Copilot** in approved development environment: *named in kata pre-approved baseline; repository/org allow-list and code/data policy NOT YET CONFIRMED*. | Insecure or unlicensed generated code; enforce PR review, SAST/dependency gates and no secret exposure. |
| **Validate** | **L2 by M3** | **≥70%** of high-priority acceptance scenarios have an AI-assisted test proposal independently checked against expected behavior: numerator = reviewed scenarios with linked test evidence; denominator = all high-priority acceptance scenarios in the M3 test baseline. Evidence: QA eval pack, test report, CI run ID. | **EPAM DIAL** for sanitized test design plus **approved CI/pytest** for execution: *DIAL allow-list pending; CI tooling governed by repository policy*. | False-positive test coverage and fabricated pass claims; tests must execute and link to real logs. |
| **Handoff** | **L2 by M3 (by 8 Apr)** | **≥90%** of required handover artifacts have AI-assisted first drafts **accepted by named owners**: numerator = accepted, versioned artifacts; denominator = all items on signed handover checklist. Evidence: repository `/handover/`, approval record. | **M365 Copilot** for permitted internal documentation: *engagement allow-list and access rights pending*. | Missing operational nuance or PII in documentation; named operations/security owners review and redact. |
| **Learn** | **L1 by M3; L2 by M6 only if funded** | **≥75%** of completed sprint retros have at least one AI-assisted insight converted to a tracked action: numerator = retros with an action linked to backlog and closed or assigned; denominator = all completed retros in period. Evidence: retro minutes, Jira issue and closure status. | **EPAM DIAL / M365 Copilot** on sanitized retrospective summaries: *engagement approval pending*. | Automation bias and staff surveillance concerns; aggregate team patterns, avoid individual performance scoring, review actions with team. |

**L3 stretch (not contracted):** At a separately authorized M6 assessment, target L3 for **Validate** only if ≥90% of eligible critical tests have traceable input→eval→review→release evidence for two consecutive releases, with security approval. Do not claim L3 without assessment against the official four-dimension rubric.

## Evidence and reporting controls

- **Baseline:** At M0, delivery lead and client product owner freeze eligibility rules, labels, and denominator sources. Maintain a monthly metric export with numerator, denominator, exclusions, percentage, owner, and source link. Count missing evidence as **not adopted**, not as success.
- **Reporting:** Delivery lead reviews phase metrics at each biweekly sprint review; monthly steering pack includes actual vs target and exception owners. Module 500 PR/CI evidence, Module 600 QA evaluation reports, and Module 800 gateway telemetry are referenced **where those systems exist and are approved**; do not claim unimplemented telemetry.
- **Tool gate:** Security champion checks the current EPAM GenAI allow-list and Data Classification Matrix, tenant entitlements, permitted repositories, client contract/DPA, retention and egress before enabling each tool. **No tool is marked engagement-approved by this document.** If approval fails, perform the task manually and record the exception; no bypass via public chat.
- **Risk and benefits:** Track AI-assisted artifact acceptance and review/rework rate alongside adoption. A high adoption percentage without reduced defects or acceptable rework is not a success.

## What remains human-owned

AI may draft intake summaries, acceptance criteria, code suggestions, test ideas, handover notes and retrospective insights, but **humans approve specifications and acceptance criteria, architecture and security controls, code merges, model quality, release gates, client commitments, commercial prices and contract changes, risk acceptance, GDPR/AI Act classifications, personnel/performance conversations and final operational handover**. The authorized Meridian sponsor and EPAM delivery/commercial/security owners retain their documented decision rights. AI outputs are proposals with traceable human review, never signatures or automatic policy exceptions.

## Pre-bid verification checklist

- [ ] Obtain Wide Theory §1.1 four maturity dimensions and map each phase to the official EPAM AI-SDLC scoring rubric.
- [ ] Confirm EPAM GenAI allow-list and Data Classification Matrix for DIAL, GitHub Copilot and M365 Copilot in this engagement.
- [ ] Confirm approved tenants, licensing, client-data classification, DPA and telemetry availability.
- [ ] Validate targets and denominator instrumentation with delivery, QA, security and client owners.
- [ ] Resolve whether post-pilot M6 learning and any L3 stretch assessment are funded and in scope.

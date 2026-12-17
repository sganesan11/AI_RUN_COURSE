# 05-timeline.md — Meridian Pilot Milestone Timeline

The Mermaid view below is derived from the milestone table in `05-plan.md`. Dates assume kickoff on **15 January 2027** and a **12-week pilot**; changes require re-baselining both files.

```mermaid
gantt
    title Meridian Predictive Stock Availability — 12-Week Pilot
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b
    section Mobilize & feasibility
    Phase 1 — discovery, data, KPI and access      :p1, 2027-01-15, 14d
    M0 — Mobilize                                :milestone, m0, 2027-01-15, 0d
    M1 — Feasibility gate                        :milestone, m1, 2027-01-28, 0d
    section Build & integrate
    Phase 2 — ML, POS/OMS, checkout and associate MVP :p2, 2027-01-29, 28d
    M2 — Integrated MVP gate                     :milestone, m2, 2027-02-25, 0d
    section Pilot & validation
    Phase 3 — staged rollout, training, hypercare :p3, 2027-02-26, 28d
    M3 — Pilot rollout gate                      :milestone, m3, 2027-03-25, 0d
    section Handover
    Phase 4 — stabilize and technical acceptance :p4, 2027-03-26, 14d
    M4 — Acceptance and handover                 :milestone, m4, 2027-04-08, 0d
```

## Milestone dependency chain

| Gate | Date | Required proof to advance |
|---|---|---|
| M0 | 15 Jan 2027 | Signed scope, sponsor authority, RACI and access plan |
| M1 | 28 Jan 2027 | Feasibility evidence, data readiness, KPI definition and privacy screening |
| M2 | 25 Feb 2027 | Integrated MVP, model evaluation, CI/security and rollback evidence |
| M3 | 25 Mar 2027 | Staged store rollout, performance evidence, training and adoption monitoring |
| M4 | 8 Apr 2027 | Technical acceptance, runbooks, interim KPI readout and handover |

**Business outcome caveat:** The ≥25% cancellation reduction may require a separately contracted 6–8-week observation period after the technical pilot. It is **not** represented as guaranteed at M4.

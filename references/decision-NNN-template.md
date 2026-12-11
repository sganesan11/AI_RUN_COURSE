# 100 — Decision Memory template (`decision-NNN.md`)

**Decision Memory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) is the artefact that answers *"why did we frame it this way?"* months later, after the people who made the call have rolled off. In discovery it is where the calls that shape the brief get recorded: which opportunity to pursue, which SME types to consult, what to grade a risk gate, what to lighten on a small engagement. Without it, the next surge of the same idea gets re-litigated from scratch.

This is the consulting/SME-scope template. One file per significant decision, named `decision-001.md`, `decision-002.md`, … in a `decisions/` folder beside the opportunity brief. Each entry takes 5 minutes to write and saves the team an hour of re-deciding.

**The easiest way to write one:** when you make a call you'd have to explain later, append one entry. Fill the five fields below. The two that earn the file are **Options considered** and **What would re-open this** — a status note has the decision; Decision Memory has the *reasoning* and the trigger that brings it back.

**When the AI drafts it:** an agent can draft the entry from the meeting notes or the brief, but the draft must carry the *rationale* and the *rejected alternative* in its own words — not only the decision. A Decision Memory entry with no reasoning is a status line, and the agent's reasoning is the part a human reviews.

---

## Template (copy this block, fill the fields)

```markdown
# Decision: {{one-line title — the call being committed to}}

- **Date:** {{YYYY-MM-DD}}
- **Owner:** {{role + named person — not "the team"}}
- **Consulted:** {{which SME types / stakeholders informed the call}}
- **Downstream consumer:** {{who acts on this — PROD/BA, Architecture, Delivery}}
- **What would re-open this:** {{the signal or event that means "revisit" — a metric, a date, a new constraint}}

## Context
{{1–3 sentences. The state of the opportunity at decision time, and the constraint that forced the call.}}

## Options considered
1. **{{Option A}}** — pros: {{…}}; cons: {{…}}
2. **{{Option B}}** — pros: {{…}}; cons: {{…}}

## Decision
{{The option chosen, in 1–2 sentences, with the specific commitment.}}

## Rationale
{{Why this option over the others — the evidence or judgement that broke the tie. If it was a judgement call under uncertain evidence, say so.}}

## Rejected alternative
{{The strongest option you did not take, and what it would have done better. This is what a future reader most needs.}}
```

---

## Worked example

```markdown
# Decision: Proceed on the unified-loyalty opportunity with vertical-SME input only

- **Date:** 2026-05-12
- **Owner:** Priya Nair (Engagement Lead, Meridian discovery)
- **Consulted:** retail vertical SME; no horizontal identity SME available this cycle
- **Downstream consumer:** PROD/BA (spec co-creation)
- **What would re-open this:** an identity SME becomes available, or the identity-merge gate is graded below green in spec review

## Context
Meridian wants unified loyalty across 22 country sites. The retail vertical SME was available; the horizontal identity SME was booked through the quarter. We need to move the brief to PROD/BA this sprint.

## Options considered
1. **Proceed with vertical SME only, flag identity as a known blind spot** — pros: keeps the timeline; cons: cross-border identity-merge risk un-pressure-tested.
2. **Wait for the identity SME** — pros: both lenses covered; cons: three-week slip on a fixed delivery date.

## Decision
Proceed now with the vertical SME, and mark the identity-merge gate as an explicit blind spot the PROD/BA spec must close.

## Rationale
The dominant value risk (do shoppers want unified loyalty) is a retail-SME question, and that was covered. The identity risk is real but lands in spec, where it can still be caught cheaply — slipping the whole brief three weeks costs more than carrying one named blind spot forward.

## Rejected alternative
Waiting for the identity SME would have pressure-tested the merge logic before handoff. We gave that up to hold the date, and recorded the gate as the thing spec review must not wave through.
```

---

## Operating rules

- **Write the entry the day the decision is made.** Why-this-not-that fades within a week.
- **One entry per decision, not per meeting.** If the team changes course later, write a new entry that links back.
- **Drops and triage calls count.** A *"queue with trigger"* or *"drop with rationale"* is a decision — record it so the same idea doesn't get re-evaluated three times.
- **`What would re-open this` is the field that makes the archive a planning input.** Without a trigger, the entry sits unread.
- **Read the relevant entries at the start of each discovery checkpoint.** Decision Memory becomes a write-only archive if it isn't part of the rhythm.

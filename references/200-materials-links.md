## 2 — Materials and Links

### Required Materials

**Templates the module uses (copy-paste skeletons):**

- **One-page PRD** — Feature name · Description · User Stories · Acceptance Criteria · Eval Criteria · Traceability · Open Questions. (Used in K 2.W.7; full skeleton below under *Prompt Library → PRD*.)
- **Executable spec** with an embedded eval rubric (the AI-feature variant).
- **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) — probabilistic acceptance-criteria artefact: confidence thresholds (display vs hide), refusal triggers, latency ceiling, fallback contract, output-quality thresholds. (this module owns the canonical AC; the Design module co-authors UI-surface conditions.)
- **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) **entry** — Decision · Date · Context · Options considered · Rationale · Trade-offs · Reversibility (2-way/1-way) · Owner · Review trigger. Copy-paste skeleton and worked example: Decision Memory template (**100-CONSULTING-SME**, curriculum repo: `./modules/100-consulting-sme/decision-NNN-template.md`).
- **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) — rows = stories/requirements; columns = opportunity · design · impl · test · outcome metric.
- **Prioritisation sheet** — **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) / **WSJF** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#wsjf`) / **MoSCoW** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#moscow`) columns with a rationale cell per row.
- **Eval rubric** — 5–7 criteria, anchored 1–5 scales, one example response per level.
- **Golden-set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) **JSONL** — `{"id","bucket","prompt","expected_behaviour","stresses_criterion"}`.
- **DoR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`) / **DoD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-done`) **for AI stories** + **release-readiness brief** (eval gates · rollback triggers · 14-day monitors).
- **Stakeholder map + RACI** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#raci`) and power/interest grid.
- **Communication plan** — per stakeholder group: information · channel · cadence · owner (the engagement half of the stakeholder artefacts; RACI says who decides, the comm. plan says who is kept informed, how, and how often).

**Tools for AI-native PROD/BA work** — pick one per row. EPAM teams confirm allow-list status against the internal data-class matrix before pasting non-public material; external learners pick whichever vendor in each row they can access.

| Capability | Tools | Use in this module |
|---|---|---|
| Spec / story / AC drafting | CodeMie (EPAM, default); Claude; ChatGPT; Gemini; Copilot | K 2.W.5, Deep spec co-creation |
| Backlog, PRD, roadmap authoring | Notion; Productboard; Aha!; Jira + AI; Confluence | K 2.W.6–7, Deep refinement |
| Research & competitive scan | CodeMie (EPAM, default); Perplexity; Claude / ChatGPT / Gemini Deep Research | K 2.W.3–4 |
| Interview capture & synthesis | Otter; Fireflies; Granola; Dovetail; Gong | Deep interview synthesis |
| Eval platforms | Promptfoo (free); OpenAI Evals; Braintrust; LangSmith; Confident AI; Ragas | K 2.D.3–5 |
| Local model (zero-cost eval fallback) | Ollama (Llama, Mistral) | K 2.D.5 |
| AI-coded prototyping | v0; Bolt; Lovable; Replit; Cursor / Claude Code | Deep rapid prototyping |
| Journey / process / traceability diagrams | Whimsical; Miro; FigJam; Mermaid; draw.io | K 2.W.3, Deep current/future/gap |
| Spreadsheet (RICE/WSJF/TCO/backlog) | Google Sheets; Excel | K 2.W.6, Deep assess-options |
| Decision Memory / team context repo | GitHub repo (`/context /specs /decisions`); Confluence; Notion | Deep Expert |
| Release comms & demo docs | Jira-Confluence sprint-demo generator; Gamma; Outlook / Teams comms | K 2.W.8; §2 Rollout notes (2.7) |
| Role-agent build (Final Kata) | Claude Skills; Claude Code sub-agents; OpenAI Agents SDK | K 2.3 |

### Internal Knowledge

*EPAM-specific.*

- The SME source modules in `sme-input/` (`PM Module — AI Native Product Management`, `BA Module — AI Native Business Analysis`, plus the per-activity AI-tooling catalogue) — canonical for tool choices and the AI-vs-human split per activity.
- EPAM AI-tool allow-list (data-class matrix) — *"what can I paste where."*
- Internal spec/PRD templates, the Jira *Definition of Ready* automation, and the Jira-Confluence sprint-demo and Outlook/Teams release-comms generators.
- The DDO change templates (full / fast) — see *PM Breadth & Rollout Notes → DDO* below.

### External References (Optional)

Organised by theme. Each is a primary source from the originator or standards body behind a method this module teaches — the course is self-contained, so reach for these only when you want the canonical text.

**Product discovery & framing**
- [Teresa Torres — *Continuous Discovery Habits* / Product Talk](https://www.producttalk.org/).
- [Marty Cagan — *Inspired* / SVPG](https://www.svpg.com/) — origin of the four product risks.
- [Tony Ulwick — Jobs-to-be-Done / Outcome-Driven Innovation](https://strategyn.com/jobs-to-be-done/).

**Requirements & business analysis**
- IIBA — *BABOK Guide* (the BA body of knowledge).
- Gojko Adzic — *Specification by Example* and *Impact Mapping*.
- [Mike Cohn — *User Stories Applied* / INVEST](https://www.mountaingoatsoftware.com/agile/user-stories).

**Prioritisation & strategy**
- [Intercom — RICE prioritisation](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/); [SAFe — WSJF](https://scaledagileframework.com/wsjf/).
- A.G. Lafley & Roger Martin — *Playing to Win* (the strategy cascade).

**Metrics, data & UX literacy**
- Dave McClure — *AARRR / Pirate Metrics*.
- [Google — HEART framework (Rodden et al.)](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/).
- [NN/g — Nielsen's 10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/).

**Evals for AI features**
- [Anthropic — test & evaluate](https://platform.claude.com/en/docs/test-and-evaluate/develop-tests); [OpenAI Evals](https://github.com/openai/evals); [Promptfoo](https://www.promptfoo.dev/docs/intro); [Ragas](https://docs.ragas.io/).

**Decision-making & lean validation**
- Jeff Bezos — 1-way / 2-way door framing (Amazon shareholder letters).
- [Michael Nygard — Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).
- Eric Ries — *The Lean Startup* (Build–Measure–Learn, MVP).

### Reference Cases and task menu

Practice runs against real project material. **First choice is always your own current project.** Otherwise pick **one** of the two standard cases and stay on it across every kata so your artefacts compound (full case detail in the course **Reference Cases**, Learn portal or curriculum repo: `./modules/001-reference-cases.md`). The Wide/Deep katas let you use a learner-chosen public product/feature for the *reps*; the **carry-forward Spec Package you hand downstream (§4) is produced on the Reference Case** so Design/Architecture/Engineering inherit a coherent spec.

- **Case A — Omnichannel Commerce Platform (Meridian Retail Group).** *Primary fit for PROD/BA.* Unifies 22 country sites, 12 mobile apps, and 1,400 POS systems into one headless commerce platform with shared identity, cart, and loyalty — 18 months, $42M, phased (no Big Bang), strict EU/JP/US regulatory layer. Feature-rich, multi-region, measurable acceptance criteria.
- **Case B — Cloud-to-Cloud Migration (Kepler Insurance).** *Secondary fit.* Move 50 critical apps from AWS/on-prem to Azure in 18 months — zero downtime on claims (99.95% SLA), SOX-ready audit trail, 11 owner-less apps. Strong for spec work under hard constraints, cutover criteria, and rollback thresholds.

#### Role-specific task menu

When a kata says *"use a real, recurring task,"* pick from this menu — tasks the PROD/BA role would actually own on each case.

**Case A — Meridian (PROD/BA):**
- Write the executable spec for cross-channel **click & collect** with behavioural ACs and an **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) for the stock-availability predictor (target: phantom-stock ≤ 2%).
- Build a story-to-outcome-metric **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) for unified loyalty across 22 country sites; flag any dead metric or unjustified story.
- Prioritise the unified-identity backlog with **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) across regional GMs' conflicting requests; record the call and the rejected option in **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`).
- Define the **golden set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) + eval rubric for the next-best-offer recommender (happy / edge / adversarial / multilingual / sensitive across EU/JP/US consent regimes).
- Write the release-readiness brief for the headless-cart rollout: eval gates, rollback triggers (numeric + time window), 14-day monitors, phased gating.

**Case B — Kepler (PROD/BA):**
- Reverse-engineer requirements from one of the 11 owner-less legacy apps into a spec with **intent + traceability** (not a line-by-line transcription).
- Write **DoR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`)/**DoD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-done`) for an AI-assisted compliance-documentation feature (SOX-ready trail) with eval coverage, fallback, and observability hooks.
- Define scope boundaries + a change-control baseline for the claims-app cutover (99.95% SLA, zero downtime); name in/out of scope explicitly.
- Build the dependency map + critical path for migrating a Tier-1 claims app; classify technical / business / team dependencies and surface the fatal one before commit.
- Author the release-readiness brief for a migrated app: rollback triggers tied to an SLA breach (numeric + window), 14-day hypercare monitors with named owners.

---

### Prompt Library

Copy-paste and adapt; mark placeholders with `{{ }}`. These are the templates the theory and katas reference.

**PRD (one-page skeleton)**
```
# {{FEATURE NAME}}
## Description       — problem, target user, the one behaviour, success metric
## User Stories      — As a {{role}}, I want {{action}}, so that {{outcome}}
## Acceptance Criteria — Gherkin for top stories; AI Eval Card for AI behaviours
## Eval Criteria     — thresholds that define "working" (gate vs monitor)
## Traceability      — each story → the outcome metric it moves
## Open Questions    — unresolved scope/business-rule decisions + owner
```

**Metric interpretation (weekly dashboard)**
```
Here are last week's product metrics: {{PASTE}}. We shipped {{FEATURE}} on {{DATE}}
and ran {{EXPERIMENT}} since {{DATE}}. Identify: (1) metrics that moved meaningfully
post-ship; (2) whether the change matches our hypothesis; (3) unexpected movements to
investigate; (4) what to report to stakeholders vs investigate first.
```

**Nielsen heuristic review (run before the design meeting)**
```
Here is the user flow for {{FEATURE}}: {{PASTE}}. Evaluate against Nielsen's 10 heuristics.
For each: pass / fail / flag. For each fail or flag: the specific problem + one fix.
Output as a table: Heuristic | Status | Issue | Suggested fix.
```

**Elicitation — Prepare phase**
```
I'm preparing elicitation for a {{PROJECT TYPE}} project. Scope: {{...}}. Known
stakeholders: {{LIST}}. Org type: {{INDUSTRY/SIZE}}. Help me: (1) identify missing
stakeholder categories; (2) recommend techniques per group with rationale; (3) flag likely
conflicts/sensitivities. Output: a stakeholder analysis + technique-selection matrix.
```

**Interview synthesis (across N transcripts)**
```
You are analysing {{N}} interview transcripts. Context: {{problem + segment}}. Per transcript:
primary JTBD (functional+emotional), key pains with direct quotes, current workarounds. Then
across all N: top 3 theme clusters with quotes, contradictions/segment splits, assumptions the
interviews support or challenge. Output: structured markdown, 1 page, no padding. (Verify quotes.)
```

**Competitive review mining**
```
Here are {{N}} reviews of {{COMPETITOR}} from {{SOURCE}}. I'm a PM evaluating the market for
{{PROBLEM}}. Extract: top 5 recurring pains (frequency + quotes); top 3 praised features; top 3
gaps; switching signals and why. Output: structured list, direct quotes, no summaries of summaries.
```

**AI-assisted prioritisation (RICE × OKR cross-check)**
```
Backlog with RICE inputs: {{PASTE}}. Current OKRs: {{PASTE}}. (1) Flag items mapping to no active
KR — cut/defer candidates; (2) flag Confidence scores inconsistent with the evidence; (3) name
dependencies the RICE ranking ignores; (4) propose the top 5 for this sprint with rationale.
```

**Single-role challenge (PM without BA / BA without PM)**
```
PM→BA: Act as a senior BA reviewing this spec {{PASTE}}. What edge cases are missing? What
business rules are underspecified? What would make an engineer ask a question before building?
BA→PM: Challenge me — is this the right problem? Who validated users have it? What's the riskiest
unvalidated assumption? {{PASTE}}
```

**Estimation candidate ranges (team-velocity grounded)**
```
Here are 50 closed stories (size + actual time): {{PASTE}}. New story: {{PASTE WITH ACs}}. Suggest
a size range + confidence band from the historical comparables. Flag the 3 most similar and 3 most
divergent past stories. Show your reasoning so the team can challenge it. (The team sets the number.)
```

**Dependency mapping**
```
Backlog for the next 2 sprints: {{PASTE}}. Known technical dependencies: {{PASTE}}. (1) Identify
likely additional deps (technical/business/team); (2) build a candidate dependency map; (3) identify
the critical path; (4) suggest mitigations for the 3 highest-risk deps. Output = candidates; BA confirms.
```

**Kill analysis**
```
12 months of usage for {{FEATURE}}: {{PASTE}}. Maintenance history (bugs, tickets, eng time): {{PASTE}}.
Current strategy: {{PASTE}}. Build the case to kill: quantify cost vs value; name the most-affected
segment; suggest a migration path; draft the user comms. Flag anything that would change the call.
```

---

### BA Technique Notes

The elicitation *techniques* the Deep delivery rhythm rests on, plus the dev-collaboration review work.

**Documentation analysis.** Internal-artefact mining before/at project start: legacy specs, prior docs, RFPs, contracts, regulatory documents. Extract five things — explicit requirements/rules · implicit requirements (the doc assumes them) · gaps/inconsistencies · stakeholder-clarification questions · related processes/dependencies. Output a **findings doc with evidence references (quoted line + location)**, *not* a re-summary (re-summarising is the #1 AI failure here). Watch: AI presents contradictory old docs as equally valid (date-rank them); paraphrases away regulatory precision (verify by quoting); invents plausible domain terms it doesn't recognise. *(Prompt: feed doc + analysis focus → structured findings with evidence refs.)*

**Stakeholder interviews.** Not a user interview — different goal (calibrate constraints vs validate problem framing). Three phases: **pre-interview brief** (one-sentence objective, 6–10 ranked questions, consent, time box, peer/AI review against the stakeholder map); **conducting** (open-ended, follow the energy, capture quotes verbatim, end with *"what didn't I ask that I should have?"*); **post-interview** (24-hour synthesis window; AI transcription gets words but misses emphasis — re-listen). Anti-patterns: outsourcing synthesis to AI without re-listening; yes/no questions; skipping the synthesis window (week-later notes are ~30% accurate).

**Domain research.** Before engaging SMEs, compress domain learning across four axes — **industry structure** (players, value chain, business models) · **regulation** (compliance load, recent changes, jurisdictional differences) · **terminology** (what jargon means *here*) · **domain norms** (table-stakes vs premium, professional ethics). The SME conversation should then be calibration and edge cases, not 101-level teaching. Anti-pattern: trusting AI domain output without SME validation — the model assembles plausible-sounding knowledge that is sometimes wrong in load-bearing ways (regulatory thresholds, recent precedent).

**Dev-team collaboration — the PROD/BA review role.** Beyond DoR validation (covered in K 2.D.6) and dependency mapping (Deep theory); the UAT-coverage check, defect triage, and readiness call are practised in K 2.D.8:

- **Resolve developer questions** — automated validation of Jira tickets (Story / Change Request / Task / Spike) against the *Definition of Ready* before development starts; the BA answers ambiguity questions during the sprint and patches the spec, not only the ticket.
- **Defect review & triage** — the BA/PM *reviews defects and prioritises by business impact* (severity × reach × strategic fit); QA owns the defect lifecycle and root-cause, the PROD/BA owns the priority call and whether a defect blocks release. AI clusters/dedupes incoming defects and drafts an impact summary.
- **UAT script review** — the BA *reviews* UAT scripts for coverage against acceptance criteria (every AC has a UAT step; error paths and NFRs are exercised); QA/users author and run them. AI drafts candidate UAT scenarios from the ACs for the BA to check.
- **BA task-status reporting** — keep BA task status current as the input to the project status report; AI drafts the weekly rollup from ticket states, the BA corrects and adds the narrative.

---

### PM Breadth & Rollout Notes

Breadth topics summarised here so the theory stays concept-dense.

**Rollout & product communication.** The PROD/BA owns the *framing and accuracy* of the release story; AI drafts the artefacts; the named tools execute. Practised in K 2.W.8 (the Wide release-comms pack). The work, in order:

- **Align release scope** with product/delivery leads; **confirm scope readiness** and surface open risks (a go/no-go input feeding K 2.D.7's release brief).
- **Prepare the internal increment / sprint-demo doc** — auto-generated from Jira + Confluence (the sprint-demo generator); the PROD/BA curates the narrative.
- **Conduct demos** to requestors; capture feedback into the backlog and Decision Memory.
- **Notify stakeholders** about release content and timelines — automated two-channel comms (Outlook + Teams); the PROD/BA owns the *do-not-overstate* line (marketing/comms often oversell what isn't built).
- **Update user guides and customer-facing materials**; **prepare "What's New" / release notes** — AI drafts from the merged stories; the PROD/BA verifies accuracy against what actually shipped.
- **Update specifications** — close the loop: the spec and **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) reflect what shipped, and any drift from intent is logged (**eval-gated** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#eval-gated`) specs are versioned; see Expert layer).

**Strategy execution reporting.** Track each strategic bet and its **OKRs** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) against milestones on a named cadence; report progress as *outcome movement vs target*, not features shipped. AI drafts the rollup from the metrics dashboard; the PM owns what a movement means and what to escalate. (Also in Deep Advanced.)

**GTM & launch.** GTM is a product responsibility Marketing executes. The PM owns *what problem, for whom, why now, why us*, the top-3 deal-blockers from sales conversations, and a measurable "launch success" (user behaviour in the first 30 days). The most common failure: launching with no distribution plan — usage is flat and the team wrongly concludes "users don't want it."

**Product-Led Growth (PLG).** A model where the product drives acquisition/activation/conversion/expansion. The North Star is almost always an **activation** metric — the moment the user first gets real value; the **aha moment** is empirical (compare retention of users who did X in session 1 vs those who didn't). Even in regulated enterprise, the mindset applies: reduce activation friction, build expansion paths, use product data as the primary signal.

**Tech debt as a product decision.** Tech debt is a product problem Engineering reports on. The PM makes it visible (a register: description, delivery impact, remediation cost), translates "400 hours of debt" into business impact, reserves ~15–20% sprint capacity, and logs every deferral in **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) with the expected consequence and a revisit trigger.

**DDO change creation (EPAM-specific).** A "DDO change" is a change-request artefact produced from a user-story description using one of two templates — **full** (high-impact/regulated changes: full context, impact analysis, approvals) or **fast** (low-risk changes: minimal fields). AI-assisted recipe: (1) classify the change full vs fast by impact/reversibility (the **Decision Memory** door test applies); (2) draft the chosen template from the user story + the change baseline; (3) the BA validates against the change-control baseline and routes for approval. *(Org-specific; external learners can map it to their own change-request template.)*

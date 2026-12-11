# Glossary

Key terms used throughout the AI SDLC Bootcamp curriculum. Entries are ordered alphabetically by term.

---

### 7-block prompt anatomy
The foundational structure under all named prompt frameworks: (1) Role, (2) Task, (3) Context, (4) Data/Input, (5) Constraints, (6) Output Format, (7) Examples (few-shot). Different frameworks reorder or emphasize different blocks; the anatomy itself is invariant. A structured prompt may use a smaller Role / Context / Style / Scope / Constraints subset; a **Promptframe** is different because those prompts are attached to regions of a wireframe for UI generation.

### AARRR
**Acquisition, Activation, Retention, Referral, Revenue.** A product-metrics funnel ("pirate metrics") naming the five stages a user moves through, used to locate *where* a feature should move the needle before choosing how to measure it. In Module 200 it helps place a feature's success signal in the funnel rather than asserting a vague lift.

### acceptance criteria
The falsifiable conditions a user story must meet to be considered done — each one testable to a pass/fail. At L3, criteria for AI behaviour are written so they are evaluable by a human or an LLM-as-judge, and captured in an AI Eval Card when the condition is probabilistic. An acceptance criterion you cannot evaluate is a wish; Module 200 owns the canonical criteria for a feature.

### ADR (Architecture Decision Record)
A short structured document capturing the *why* behind one architecture decision: context, decision, alternatives considered, NFR budgets, status, and consequences. Format introduced by Michael Nygard (2011); the L3 extension adds agent-readable summaries, explicit NFR numbers, and traceability so AI agents can consume the decision as a constraint, not only humans as documentation. See Context Pack.

### Agent
An AI system that perceives its environment, reasons about goals, and takes autonomous actions using tools. Unlike a simple chatbot, an agent can plan and execute multi-step tasks.

### Agent harness
The control plane wrapping an autonomous agent: the loop that calls the model, dispatches tool calls, enforces time and cost budgets, collects decision-lineage traces, handles retries, and surfaces escalations. The harness owns *how* the agent runs; the sandbox owns *where* it runs. See also **agent sandbox**. Module 800 Deep Theory Topic 1 (Runtime Reliability).

### Agent Runtime
The long-lived execution environment for an agent — distinguished from a REST API by long duration (minutes to days), checkpointed state, non-determinism, variable cost, and explicit human-in-the-loop placement. Architects specify checkpoint placement, resumability contract, HITL triggers, failure budget, idempotency requirements, observability, and cost ceiling. See HITL.

### Agent sandbox
The isolated execution environment in which agent-generated actions run: ephemeral microVM or container, scoped credentials, configurable TTL, network restrictions, snapshot/resume capability. The sandbox protects the host system from agent actions; the harness protects the agent from runaway behaviour. See also **agent harness**. Module 800 Deep Theory Topic 1 (Runtime Reliability).

### Agent Skill
A reusable packaging primitive for *procedures and instructions* — distinct from MCP servers (which package *capabilities and data*) and from prompt content (which packages *one-off framing*). Anthropic launched Agent Skills in October 2025 and published them as an open standard in December 2025: a folder with a `SKILL.md` frontmatter (name + description preloaded by progressive disclosure; body loaded on demand) and optional executable scripts. The architect's three-way choice — skill vs MCP server vs prompt content — is in Module 400 §4.7.3.2. See Skill.

### Agentic Development
A software development approach where AI agents are autonomous participants in the SDLC — beyond assistant scope — capable of writing, testing, and shipping code with minimal human direction.

### Analytics Development Lifecycle (ADLC)
EPAM's end-to-end lifecycle framework for analytics and data delivery, grounded in the principle that "analytical systems are software systems." Covers traditional BI, predictive modelling, ML, and GenAI workflows — from raw data ingestion to served insights. Defines eight iterative, interconnected phases: **Learn** (investigate domain and data before building), **Plan** (define objectives, KPIs, and governance), **Validate** (confirm data readiness and architecture fit), **Build** (implement pipelines, models, dashboards, and agents), **Verify** (test correctness, performance, and safety), **Deploy** (promote validated artifacts to production via CI/CD), **Operate** (manage live reliability, access, and governance), and **Observe** (analyse drift and behaviour, feed insights back into Learn). Three stakeholder personas participate across all phases — the *engineer* (creates pipelines, models, and metrics), the *analyst* (conducts investigations and surfaces insights), and the *decision-maker* (turns insights into actions) — with "hats, not badges" flexibility: practitioners switch between personas as the work demands. Analytical artefacts (pipelines, dashboards, ML models, prompts, agents) are versioned, governed, and reused throughout the cycle. The spine of Module 700 (Data). Distinct from generic Agentic Development, which names the build approach, not the lifecycle. Full framework reference: EPAM ADLC Framework.

### AI Champion
Named team member who pilots AI tools, builds reusable workflows, helps teammates, and surfaces use cases — the *Enthusiast* in the three-role change-management triad (Enthusiast / Manager / Executive Sponsor). At AI Maturity Matrix L2, at least one Champion covers their own role and maybe an adjacent one. At L3, **every core role has a Champion**, with budgeted protected time (typically 10–20%) and a named backfill. A Champion without protected time is paper-only and disappears under delivery pressure. Module 1000 (Delivery & PM) owns the Champion-network design — see Kata K 10.W.6 (the rollout plan ships the named Champion network).

### AI Costs
**AI costs** — operational expenditure on AI tools, models, and inference, read as a **delivery metric**, not a finance line. Attributed at team / feature / model granularity from the Module 800 gateway logs. Module 1000 (Delivery & PM) treats AI costs as a delivery metric read alongside throughput and quality (Wide Theory, Economics), sourced per team / feature / model and cited in the estimate (Kata K 10.W.5). Without per-feature attribution, the manager cannot answer *"what did the L2 jump cost us, and was it worth it?"*

### AI Eval Card
Probabilistic acceptance-criteria artifact replacing or augmenting classic Gherkin (Given/When/Then) for AI features. Captures confidence thresholds for display vs. hide, refusal triggers, latency ceilings, fallback contracts when AI is unavailable, and output quality thresholds. Module 200 (PROD/BA) owns the canonical AC; Module 300 (Design) co-authors the UI-surface conditions.

### AI Factory
EPAM's term for an AI-native delivery team — a team that produces software *and* the reusable artefacts (prompts, agents, skills, rule files, playbooks, workflow templates) that compound across engagements instead of dying with the chat window. The L3 distinction reads in three places: every retro produces a version-controlled artefact; every core role has a named AI Champion with protected time; AI costs are treated as a delivery metric attributed per team / feature / model. Module 1000 (Delivery & PM) trains the delivery manager who runs the team toward that standard; the Handoff Matrix is the architect's primary contract with the rest of the AI Factory.

### AI Gateway
A platform-capability proxy that sits between agents and LLM providers, centralising routing, caching tiers, fallback, per-tenant rate-limiting (Bulkhead), API-key vaulting, cost attribution, audit logging, and guardrails. Mature 2025 deployments converge here (Kong AI Gateway, Portkey, LiteLLM, Cloudflare AI Gateway). Architectural decision in Module 400 §4.7.8.2: build-vs-buy and what features live in the gateway vs in each feature.

### AI Maturity Matrix
The EPAM AI Maturity Program model that scores delivery maturity across five dimensions — AI Capabilities, Reusability, AI Champions, Performance Tracking, and DAU (Daily Active Usage) — each scored Level 1 to Level 3 with dimension-specific labels (e.g. AI Capabilities: Assisted / Augmented / Agentic; Reusability: Siloed / Shared / Codified). Maturity is a profile across the five, not a single number, and is scored at team level; the overall team profile summarises on an At Risk (L1) / Baseline (L2) / Frontier (L3) scale, with L0 marking a team or phase not yet using AI at all. At L3 two further dimensions apply — Novel Tools and AI Costs. The bootcamp's destination is L3 (Frontier); the full diagnostic is Module 020 — introduced in Module 010. The same model is what AI-SDLC Maturity Framework refers to when Module 1000 (Delivery & PM) applies it per SDLC phase.

### AI risk register
A one-page, version-controlled register of an AI feature's ethical, usability, and accessibility risks, each scored likelihood × impact (1–5), paired with a mitigation and a single named owner *role* (never "the team"), with the top 3 flagged for escalation to product / legal before launch. Module 300 (Design) produces it in Kata K 3.D.8 as a Deep carry-forward; a prospective input to Module 900 (Security) and Module 1000 (Delivery & PM). See Residual risk.

### AI Security Champion
A delivery team member (engineer, DM, QA lead) — not a Security specialist — who completes the Deep track of Module 900 (Security), acts as the team's first point of contact for security questions, reviews intake forms and risk-acceptance notes before they reach the Security function, flags security-relevant decisions in design reviews before they are locked, and escalates what exceeds their competence. Requires organizational support: a minimum 10% time allocation, a defined escalation path, and quarterly review of four effectiveness metrics (intake-form submission rate, time-to-decision on intake, escalation accuracy, governance-charter coverage). The security-specific instance of the change-management AI Champion role. Module 900 Deep Theory E3 (§10.1–10.4).

### AI swimlane
Dedicated row in a Service Blueprint for AI tool actions, distinct from User Actions, Frontstage UI, Backstage Systems, Support Processes. Can decompose into OODA stages for trust-UX and HITL-review surfaces.

### AI System Register
Module 900's centralized inventory of every AI system in production or active development. Minimum fields per entry: system name and description, owner (a named person, not a role), autonomy tier (1–3), data classification, models and versions in use, MCP tools / external APIs, last security review date, and kill-switch location and owner. A living document — updated on any change of model, tool, data source, or autonomy level; at L3 it is populated automatically from deployment pipelines. Distinct from the AI risk register (Module 300's design-risk artefact). Module 900 Deep Theory §9.1 and Kata K 9.D.6 (the charter's register entry).

### AI-SDLC Maturity Framework
The canonical EPAM rubric in `resources/ai-sdlc-maturity-framework.md` that scores teams across five dimensions — AI Capabilities, Reusability, AI Champions, Performance Tracking, and DAU — each rated L1 (At Risk) → L2 (Baseline) → L3 (Frontier), with L0 for a team or phase not yet using AI; at L3 two further dimensions apply (Novel Tools, AI Costs). The same model as AI Maturity Matrix — the matrix is the team-level view (Module 020); here it is applied per SDLC phase (intake, plan, build, validate, handoff, learn), naming the per-phase evidence behind each dimension's score. Module 1000 (Delivery & PM) sets per-SDLC-phase maturity targets against this rubric in Kata K 10.W.7 (the AI-native delivery section).

### Architecture Context (layer)
The third of the four Architecture Context layers (below Business and Product, above Engineering). Holds system boundaries, integrations, NFR budgets, technology choices, fitness functions, trust boundaries, and ADRs. Owned by the architect; refreshed on each architecture decision or NFR revision. Consumed by AI DevOps and AI Engineer agents.

### ATX
**Agentic Transformation Framework.** EPAM's structured methodology for converting cognitive work into governed Digital Labour — the spine of Deep-level discovery in Module 100 — Consulting & SME. Five capability areas: Concepts, Assessment, Use-Case Scoring, Agent Mapping, and Economics. ATX changes the unit of analysis from *processes* to *cognitive work*: it starts from a business problem, grounds every decision in token economics and Sigma calibration, and builds platform assets that compound across waves instead of stacking isolated pilots. Deep katas K 1.D.1–8 apply it to a client function; the same framework applies to the discovery function itself. The PROD/BA module (200) applies it to the requirements function in its Deep coda (K 2.D.10–11).

### Autonomy Matrix
Also *Decision Authority Matrix* — the operational contract from ATX agent mapping (Module 100) stating what an agent may decide alone versus what needs a human. Four bands: agent decides alone (no Human-in-the-Loop (HITL)); agent acts, human notified after; agent proposes, human approves before action; human takes over with the agent supporting — each with named triggers (value thresholds, sensitive-data changes, confidence below X, compliance flags). Finer-grained than the **Autonomy Spectrum**: it pins authority per decision, not per system.

### Autonomy Spectrum
The range from fully human-controlled to fully autonomous AI execution. Most teams operate somewhere in the middle, increasing autonomy as trust in agent reliability grows.

### Autonomy tier (T1 / T2 / T3)
Module 900's production-governance classification of an AI system by what it does without human approval: **Tier 1 (Assisted)** — AI produces outputs, a human reviews and acts; **Tier 2 (Augmented)** — AI recommends, a human approves consequential actions; **Tier 3 (Agentic)** — AI acts autonomously within a defined scope. The tier sets which governance artefacts are mandatory: a Tier 3 system requires a governance charter, a named accountable owner, policy-as-code, an eval rubric, and a tested kill-switch. Under-tiering to dodge governance is a governance failure, not a design choice. Distinct from the per-decision Autonomy Matrix (Module 100) and the generic Autonomy Spectrum. Module 900 Deep Theory D8 (§8.2) and D9 (§9.2 Autonomy Tiers), and Kata K 9.D.6.

### Bias spot-check
A file inside the Module 600 Eval Pack that tests an AI feature for harmful or unfair behavioural deltas across protected or sensitive attributes while holding user intent constant. The canonical shape is one realistic base scenario plus at least 12 prompt variations that change one attribute at a time (for example gender, age, region, ethnicity, or language), with rubric scores and a one-paragraph human conclusion naming whether the delta is acceptable, mitigable, or escalated. Produced in Kata K 6.D.6 and carried into production regression checks.

### Blended delivery
Staffing an engagement with a mix of on-shore, near-shore, and off-shore people so the blended hourly rate lands below an all-on-shore team while keeping client-facing roles local. EPAM's standard global-delivery model; a staffing variant's cost / speed / risk bet is costed against the blended rate and the standard role-and-grade ladder, not ad-hoc seniority labels. See Kata K 10.W.4.

### Bounded runtime
The set of platform-enforced limits on an agent's execution: maximum retries with exponential backoff and jitter, wall-clock time budget, per-run cost cap, fallback path on exhaustion, and circuit breaker on dependency failure. The default behaviour of an agent is unbounded — the platform either bounds it, or the bill does. Module 800 Deep Theory Topic 1 (Runtime Reliability).

### Business Context (layer)
The topmost of the four Architecture Context layers (Business → Product → Architecture → Engineering). Holds strategy excerpts, value drivers, regulatory constraints (PCI DSS, GDPR), market boundaries, and cost ceilings. Owned by the Consultant / BA; mined into the Architecture Context Pack by the architect. Consumed by AI BA and AI QA agents.

### Capacity planning (AI features)
The discipline of sizing token throughput (RPM, TPM) for an AI feature before deploy, applying a burst multiplier (2.5–3×), comparing the result against provider tier ceilings, and designing layered burst-handling controls (priority queues → backoff → admission control → graceful degradation → user-visible status). Required TPM = peak RPM × avg tokens/request × avg LLM calls/request. Module 800 Deep Theory Topic 1 (Runtime Reliability).

### Carry-forward artefact
The one reusable thing a module produces that a later module consumes as input — committed, versioned, named, and readable without its author present. Each module's `consumes_from` is wired to an upstream module's `carries_forward_to`, forming a directed pipeline along the SDLC value stream. A chat log is not a carry-forward artefact. See running case, which threads them into one portfolio.

### CodeMie
EPAM's in-house variant of agentic coding tools (Claude Code analogue). Internal SDLC platform integrating with Git, Jira, Confluence; commonly used as the Day 2 composition agent in EPAM teams.

### Cognitive Load Map
The pre-classification artefact in ATX discovery (Module 100, Kata 100.2.3): a table scoring each micro-task across eight dimensions — Cognitive Load, Input Structure, Decision Determinism, Exception Frequency, Turn-Taking Degree, Latency Constraint, Compliance/Risk Sensitivity, and Tool/API Availability (each High/Medium/Low). Built *before* any agent is proposed, it turns vague "complexity" into a precise topology that drives Delegation Archetypes assignment. Decomposed from the Jobs to be Done (JTBD) for the function under study.

### Cognitive Zones / Cognitive Breakpoints
Two units for reading a Jobs to be Done (JTBD) in ATX. **Cognitive Zones** are clusters of similar cognitive activity (intent recognition, retrieval, diagnosis, resolution, documentation), each with its own data dependencies, error tolerance, and latency. **Cognitive Breakpoints** are the points where control hands off — customer→agent, system→human, rule→judgment — where agents create disproportionate value *or* risk. Mapping them precedes archetype assignment in Module 100 discovery.

### Commercial model
How a contract allocates delivery risk between buyer and supplier. **Fixed-price** — the supplier bears cost and scope-overrun risk and prices in a buffer; the buyer gets price certainty. **Time & Materials (T&M)** — the buyer pays for actual effort and bears scope / cost risk, controlling it through governance. **Hybrid** — risk is shared, e.g. T&M discovery then fixed-price execution. Every pricing model is a risk-allocation mechanism; pick it from the engagement's risk profile, not habit. See Kata K 10.W.5.

### Commodity vs Novel
Opportunity-classification cut used in Module 100 — Consulting & SME. **Commodity** opportunities are the well-understood, productised problem spaces where prior art (vendors, patterns, reference architectures) is rich; the L2 move is *"don't reinvent."* **Novel** opportunities are the problem spaces where no off-the-shelf answer exists yet — the L3 move is *"design and prototype."* Distinguishing them on first read is a Wide-level skill (Kata 100.1.2 uses it). Drawn from Simon Wardley's commodity / custom-built distinction.

### Content safety
The named filter stages in the Pipe-and-Filter pipeline that classify inputs and outputs against a versioned policy — Llama Guard, Azure Prompt Shields, OpenAI Moderation are common implementations. One filter before the LLM (input classification), one after (output classification). Not a black box; the policy has an eval suite and a release process. One of five OWASP LLM01 controls (Module 400 §4.7.10 control 4).

### Context Layer
One of the four layers of context an L3 architect mines and maintains (Business, Product, Architecture, Engineering). Each layer is owned by a specific role, refreshed on specific triggers, and consumed by specific AI agents per the Handoff Matrix. If a layer is not in the repository, it does not exist for agents. (The Module 400 Wide path teaches a simplified four-layer cut — business / product / engineering / regulatory — where the regulatory slice later folds into the Business and Architecture layers; the canonical agent-facing set is Business / Product / Architecture / Engineering.)

### Context Pack
A version-controlled artefact that bundles the project knowledge AI agents need to produce accurate output. The curriculum distinguishes three variants by owner and scope:

- **Industry Context Pack** (Module 100 — Consulting & SME) — domain knowledge: market, segments, regulatory context, value drivers, prior-art catalog. Survives past one engagement; reused across opportunity-discovery work.
- **Architecture Context Pack** (Module 400 — Architecture) — the full L3 architecture deliverable bundling the four context layers (Business / Product / Architecture / Engineering), ADRs, diagrams, fitness functions, and governance handoffs. Often abbreviated *ACP*. Consumed by every downstream role module (500–900).
- **Engineering Context Pack** (Module 500 — Engineering) — the engineer's layered context bundle: the hot rule file (`CLAUDE.md` / `AGENTS.md`), the warm reference docs (stack/architecture docs, pattern catalog), and the cold archive (ADRs, incident notes). The *Engineering Context seed* inside the Architecture Context Pack is its upstream input.

### Context Window
The amount of text (tokens) an AI model can process in a single interaction. Agents must manage context carefully in long-running tasks to avoid exceeding this limit.

### CONTEXT.md
Product/feature-level context file for AI build agents: feature in one sentence, audience/users, technical environment, hard constraints (regulatory + brand + data), out-of-scope, related artifacts. Written once, reused across all AI sessions. Team artifact, version-controlled. Companion to **SPEC.md**. Authored by the designer acting as Context Architect at the Day 1 → Day 2 handoff (Module 300).

### Contingency reserve
Money or time set aside for *identified* risks ("known unknowns") inside the cost baseline, controlled by the delivery manager and released as risks materialise. It is **not** profit — Margin is the separate profit markup. Conflating the two (*"contingency that's margin in disguise"*) lies about both the risk reserve and the profit, and whichever gets cut at negotiation breaks delivery. There is no standard percentage — size it from the risk register, not a flat number (a 15–20% buffer is a common rule of thumb, not an industry norm). See Kata K 10.W.5.

### Continuous Discovery
The L3 marker for Module 100 — Consulting & SME. Discovery is *always-on*: the opportunity backlog is refreshed by production signal, customer conversations, regulatory shifts, and competitive moves on a named cadence — not produced once at project kickoff and frozen. Operationalised via a `loop.md` per opportunity (named triggers, refresh cadence, named owners, retirement criterion). Contrasted with *"discovery as kickoff phase"* (the L2 pattern). Term popularised by Teresa Torres.

### Custom Agent
An AI agent configured for a specific role or task, with a tailored system prompt, curated tool set, and domain-specific knowledge. More reliable than general-purpose agents for narrowly defined jobs.

### Dark Factory
A fully automated development pipeline where AI agents handle execution end-to-end (from spec to deployment) with humans involved only at high-level decision points and escalations. The autonomy end-state of the Autonomy Spectrum; contrast HITL gate.

### Data product
Data served with guarantees and a named owner, contrasted with a one-off pipeline that is built, handed over, and forgotten. The six components: owner (one accountable person), contract (schema + refresh cadence + breaking-change policy), lineage (known sources and consumers), SLA, quality monitors that fire alerts, and a deprecation policy. A pipeline without these works on day one and becomes a liability by month six. The unit of delivery in Module 700 (Data).

### Data-flow diagram
**Data-flow diagram (DFD).** A map of how data moves through a system — processes, data stores, external entities, and the labelled flows between them — with trust boundaries drawn wherever the level of trust changes (user → app, app → model, retrieved content → prompt). The first artefact in a threat model: you cannot enumerate threats against a system you cannot see. Module 900 Kata K 9.W.1 produces a Level-1 DFD with at least two AI trust boundaries.

### DAX (Data Analysis Expressions)
The formula language for defining calculations in a Power BI semantic model. A **measure** is a reusable DAX aggregation evaluated at query time over the model's relationships — for example, net revenue as the sum of completed-order amounts minus returns. DAX is where a metric specification's formula becomes the single source of truth every visual references, rather than being re-derived per chart.

### Day 1 Design
Generative scaffolding phase: prompt-to-UI via Figma AI / Lovable / v0.dev; fast concept generation with high audit overhead; *blank-canvas overcoming*. The team re-pays the audit cost on every generation until **CONTEXT.md** exists.

### Day 2 Design
Productionization phase: context-driven composition via Figma MCP + Claude Code, reading from real Storybook component inventory; lower audit overhead. Requires CONTEXT.md to exist and Storybook to be the build target.

### Deal-breaker
The one unresolved condition that would turn a qualification call into a *no-bid* — a capability gap, a commercial term, or a compliance wall the supplier can't meet. Naming at least one in writing is the discipline that stops a team bidding on a deal it will lose money on; *"we can do it all"* is the failure mode it guards against. See Kata K 10.W.2.

### Decision lineage
The observability primitive that records *why* an agent took a decision, alongside *what* it did. Each decision span captures: inputs (prompt hashes, prior tool outputs, model version), reasoning text or full prompt, chosen branch with confidence, and outcome (tool result, used in final answer). Complements execution lineage (which records what happened). Without decision lineage, post-incident reconstruction of agent behaviour is guesswork. Module 800 Deep Theory Topic 1 (Runtime Reliability).

### Decision Memory
Version-controlled record of *why a decision was made, what alternatives were considered, what evidence was cited, what was deferred, and what would re-open it.* Authored at consulting/SME scope in Module 100 (`decision-NNN.md` — copy-paste [template](100-consulting-sme/decision-NNN-template.md)), at spec scope in Module 200, and at portfolio scope in Module 1000 — the three layers reinforce. The L3 cut over a status-update doc is the *rejected alternatives* and *what would change the answer* sections. Cousin of an Architecture Decision Record (ADR).

### Deep path
The vertical stroke of the course's T-shape — mastery of one role module, the learner's own. Goal: capability, the ability to produce and defend the role's L3 artefacts. Adds ~6h to that role (180 min theory + a ~6–9 kata series at 30 min each, varying by module) on top of its Wide path, building a specialist-grade artefact pack. Contrast with the Wide path.

### definition of done
**Definition of Done (DoD).** The checklist a story must satisfy to be called complete — tested, reviewed, documented, deployed or deployable. For AI stories it adds: golden dataset pass rate clears the threshold, the eval is wired as a monitor, the rollback trigger is named. The L3 cut over a generic DoD is that "done" includes the Eval-as-monitor hook.

### Definition of Handoff Done
The six-point gate a design handoff pack must clear before it ships to engineering: (1) user story + base AC present; (2) ≥3 AI-AC refined to component / variant / token / placement / visual gate; (3) CONTEXT.md covers feature + audience + environment + constraints + out-of-scope; (4) SPEC.md lists ≥2 components with states + token references; (5) asset / data reference explicit and resolvable; (6) negative AC carried into SPEC.md verbatim. Module 300 (Design) owns it (Kata K 3.W.7); a pack that fails any point isn't done. Gates the Agent-Ready Handoff carry-forward. See CONTEXT.md, SPEC.md.

### definition of ready
**Definition of Ready (DoR).** The checklist a user story must satisfy *before* a team commits to building it — clear acceptance criteria, named dependencies, sized, traceable to an outcome. For AI stories it adds: eval criteria defined, data or source available, fallback specified. Module 200's Deep kata K 2.D.6 authors it alongside the definition of done.

### Delegation Archetypes
The five stable operating modes ATX assigns to each task — design choices, not maturity levels: **Human Only** (tacit, ethical, irreversible); **Human-led + Automation Support** (tools accelerate, judgment stays human); **Human-led + Agent Support** (agent synthesises and recommends, human decides); **Agent-led + Human Oversight** (execution delegated, supervision mandatory); **Fully Agentic** (autonomous within defined bounds). The archetype follows from the Cognitive Load Map scores; Module 100 Kata 100.2.3 forces every task into exactly one.

### Digital Labour
The third enterprise scaling mechanism after deterministic software and human headcount: GenAI agents that absorb cognitive load, reason over unstructured input, and act with bounded autonomy. They scale like software but, being *statistical* rather than deterministic, must be governed like a workforce — designed with purpose, tested and calibrated, supervised, and **owned, not rented**. Renting pre-built vendor agents creates hidden outsourcing (lock-in, no compounding), so ATX caps it the way enterprises cap human outsourcing. Core concept of ATX in Module 100.

### Drift
When an AI feature's behaviour degrades over time with no code change — usually after a vendor model upgrade, an upstream prompt tweak, or a shift in real traffic. Invisible to latency and error dashboards; only the online eval pass rate per rubric rule reveals it. Caught by Eval-as-monitor; the drift-monitor plan (Module 600, Kata K 6.D.5) names the numeric alert threshold and duration that trigger a rollback.

### Drift-monitor plan
A file inside the Module 600 Eval Pack that defines how production drift is detected and acted on: which daily eval subset runs, which online sample is scored, which numeric alert rule fires, which recall criteria trigger rollback or feature-flag disablement, who reads the dashboard, and what escalation path they follow. It turns "watch quality" into thresholds, durations, owners, and actions. Produced in Kata K 6.D.5 and consumed by Module 800 production monitoring.

### Edit Distance
Metric for how much rework AI-generated output required before it was production-ready. High Edit Distance = the tool or workflow is creating rework, not saving time. PM-tracked across the engagement; designer feeds the data. Minimum-viable instrumentation: a tally file per feature in the sandbox repo.

### Egress filter
A filter stage in the Pipe-and-Filter pipeline that inspects the model's output *before* it reaches downstream tools or the user. Blocks: URLs to unapproved domains, tool calls outside an allow-list, structured payloads carrying secrets, image references with embedded query parameters (the EchoLeak exfiltration channel). One of five OWASP LLM01 controls (Module 400 §4.7.10 control 3).

### Engineering Context (layer)
The deepest of the four Architecture Context layers. Contains repository map, code patterns, dependency graph, rule files (`CLAUDE.md`, `.cursorrules`), naming conventions, and semantic-layer references. Owned by the engineering role; seeded by the architect via the Engineering Context seed inside the Architecture Context Pack. Consumed primarily by AI Engineer agents during Spec-Driven Development.

### EPAM AI DIAL
EPAM's open-source, vendor-agnostic AI gateway (and orchestration platform): one front door that sits between an organisation's applications, copilots, and agents and many model providers. It gives a platform team access control (per-application/per-user keys deciding which models a caller may reach), cost limiting (per-key and per-deployment spend caps enforced before the call lands on the invoice), and usage analytics (per-application, per-project, per-model token and cost telemetry) on one governed, audited surface. In Module 800 it is the lived example of the [AI Gateway](#ai-gateway) — the place AI cost becomes a capped, attributed signal — and the substrate the cost-guardian agent operates on (Wide Theory §1, §3; Deep Theory Topic 1; Deep Kata 8.D.2). Open-source at [dialx.ai](https://dialx.ai/); EPAM staff use the hosted instance at [chat.lab.epam.com](https://chat.lab.epam.com/).

### Escalation
The act of an agent pausing its work and surfacing uncertainty or a decision to a human. Well-designed agents know their limits and escalate appropriately rather than proceeding with low confidence.

### Eval Pack
The Deep carry-forward artefact of Module 600 (Quality): a per-feature folder bundling the rubric, golden set, LLM-as-judge configuration, red-team log, drift-monitor plan, and bias spot-check, all versioned together and traceable from requirement to production signal — the evidence a release recommendation rests on. Consumed by Module 800 (drift monitor plus production-signal wiring) and Module 1000 (release governance pack). See Carry-forward artefact, Rubric, golden dataset, LLM-as-judge, Red-team log, Drift-monitor plan, Bias spot-check.

### Eval-as-monitor
The practice of promoting a QA eval suite beyond CI into a production monitoring shape: the same test cases that gate merges also run on a sample of live traffic on a defined schedule, with eval pass rate declared as an SLI and drift detection configured against a rolling baseline. A QA eval that does not run in CI or production is ceremonial quality. Module 800 Deep Theory Topic 1 (Runtime Reliability) stands up the production monitor; Module 600 (Quality) owns the eval-as-monitor practice and the drift-monitor plan it runs (Wide Theory 6.9, Kata K 6.D.5).

### eval-gated
Describes a release decision bound to a measured evaluation result rather than a sign-off opinion: the feature ships only if its golden dataset pass rate clears a named threshold on the AI Eval Card. In Module 200 the release-readiness brief (Deep kata K 2.D.7) states the eval-gated bar a release manager can check without re-running discovery.

### Excessive agency
A security-relevant property of an agentic system where the agent has tools, scopes, or permissions that exceed its actual job. Listed in OWASP Top 10 for LLM Applications. The mitigation is least-privilege tool design — two narrow tools beat one wide one. See Module 900 Wide Theory §9.2 (OWASP LLM06); the least-privilege control triple is in §9.4.

### Executive Sponsor
The executive or client sponsor with written authority to unblock policy, budget, or escalation beyond the delivery manager's reach. The third role in the change-management triad (Enthusiast / Manager / Executive Sponsor — see AI Champion). A team without a named sponsor stalls at the first policy question — the Champion can run pilots, the manager can run delivery, but only the sponsor can change the rule that's blocking either of them. Module 1000 (Delivery & PM) Wide Theory treats naming the executive sponsor as a non-negotiable of the L3 delivery contract; Kata K 10.W.6 ships an artefact-level check that the sponsor is named in the rollout plan.

### Factory supply chain (network of AI Factories)
EPAM's delivery model in which one customer outcome is produced by a network of specialized AI Factories rather than a single team Factory. Each factory contributes one part (opportunity brief, requirements package, architecture context, test suite, security pack); factories either integrate directly, hand off through human-reviewed artefacts, or stay isolated and exchange only sanitized outputs. Introduced in Module 030 (foundation); the team-scope unit is the AI Factory. See AI Factory, Factory types.

### Factory types
The five specializations a delivery system assembles around a customer opportunity (Module 030): **Industry Factory** (domain patterns, regulatory context, market language, reusable scenarios), **Solution Factory** (solution patterns, reusable capabilities, value propositions), **Technology Factory** (platform, framework, cloud, data, integration patterns), **Role Factory** (the repeatable work of one role — BA, Design, Engineering, QA, Data, Security, Management), and **Delivery and Project Work Factory** (opportunity-specific delivery workflows). Each has a domain, input, output, owner, and review logic; none does everything. See Factory supply chain.

### Feature Evidence Chain
The canonical carry-forward artefact of Module 500 (Engineering): a committed, auditable chain for one feature — context bundle, spec or brownfield delta, plan and tasks, session log, independent tests, seven-lens review, adversarial findings, CI gate, and PR provenance block — that any downstream role can audit cold without asking the engineer to reconstruct the session. Produced across the Deep kata series (K 5.D.1–11). Consumed by Quality, Security, Infrastructure & Operations, and the Final Assembly Line (Module 1111). See Carry-forward artefact, Seven-lens review, PR provenance block.

### Few-shot examples
1–2 input→output pairs included in a prompt to demonstrate the desired output style. Lowers Day 1 audit cost by showing the AI what *good* looks like rather than only what to avoid. Included in mature structured prompts and in Promptframe region notes when a UI block needs examples.

### Final Kata
The exercise that caps every role module: a runnable spec for an Agent or Skill that performs the role's work. All learners write one — a non-specialist produces a thinner spec, a specialist a production-grade one. Numbered `K R.3` (neither Wide nor Deep). The ten role specs chain into the pipeline assembled in Module 1111.

### FinOps (AI)
The discipline of measuring, attributing, and governing AI inference spend across the SDLC — development, CI, staging, and production. Core practices: cost attribution per team/feature/environment via gateway metadata; per-request cost dashboards with soft and hard budget limits; normalised cost events for downstream aggregation; spend-normalised-by-business-value as the primary production metric. Module 800 Deep Theory Topic 2 (Cost & Resource Management).

### Fitness Function
An automated check that validates whether an architectural property (latency, cost, quality, conformance) still holds. Concept from *Building Evolutionary Architectures* (Ford, Parsons, Kua). Anatomy: what is checked, when it fires, threshold, consequence of breach, owner. Without a fitness function, an NFR is an aspiration, not a constraint.

### Forward Deployed Engineering
Consulting-and-engineering pattern (popularised by Palantir) where consultants embed in client problems and prototype against *real* data on the *real* platform — treating the prototype as the discovery artefact rather than the slide about one. In Module 100, the L3 consultant frames the prototype as a falsifiable experiment with a binding-gate hypothesis, real data source, platform, timebox, and Responsible-AI guardrails (Kata 100.2.5 walks through producing the framing brief).

### FTE (Full-Time Equivalent)
One FTE is one person working full-time. **FTE-months** is FTEs multiplied by the months they work — the unit a staffing plan and a bottom-up estimate are sized in (e.g. 3 engineers for 4 months = 12 FTE-months). Used to compare staffing variants and to cost an estimate; an estimate that forgets Ramp-up over-counts the early FTE-months. See Katas K 10.W.4–5.

### Gherkin
A structured syntax for behavioural acceptance criteria: *Given* a context, *When* an action, *Then* an expected outcome — readable by humans and parseable by test tooling. For AI features its deterministic form is augmented by the probabilistic conditions in an AI Eval Card.

### golden dataset
A version-controlled set of representative input→expected-output (or input→graded-rubric) pairs used to evaluate an AI feature the same way every time — typically stored as JSONL so a harness can replay it on each prompt or model change. In Module 200 the PROD/BA builds a ~20-prompt golden set (Deep kata K 2.D.4) covering happy paths, error paths, and edge cases, then runs it across model and prompt configurations to gate release. Feeds the AI Eval Card thresholds; its live-traffic counterpart is Eval-as-monitor. Module 600 (Quality) builds the QA-owned 30-prompt golden set with explicit buckets (happy / edge / adversarial / multilingual / sensitive) and per-entry source tagging (Kata K 6.D.2).

### Governance Handoff
A short, version-controlled markdown note (one paragraph per target) addressed to a specific downstream AI agent — telling it what architectural constraints to respect and what not to do. Distinct from a governance document (which lives in SharePoint and is read by nobody). A handoff is pasted into the downstream agent's rule file, where it is enforced on every invocation.

### Graceful degradation
A burst-handling strategy in which an AI feature, when its primary model route is unavailable or over capacity, serves a reduced-quality but still useful response rather than failing. Common degradation paths: route to a cheaper/faster model, return a cached answer, surface a user-visible status indicator, or queue the request. One of the five layers in the Module 800 burst-handling model.

### Guard test
Also called a *regression test for a defect* or a *bug-driven test*. A test written from a defect's root-cause *condition* — not only the original failing input — and parameterised over the variations of that condition, so the bug cannot return through a neighbouring case. Generated from the named condition, kept only when a variation genuinely exercises it (not the symptom), and landed in the regression suite in the same PR as the fix. Module 600 (Quality), Wide Theory Block 7.

### Handoff Matrix
The table that maps Architecture Context layers to the AI agents that consume them. Names which layer(s) feed which agent and which artefact each agent produces with that context. The architect's primary contract with the rest of the AI Factory.

### HEART
**Happiness, Engagement, Adoption, Retention, Task success.** A Google framework for UX-quality metrics, paired with a Goals→Signals→Metrics drill-down that turns each dimension into something countable. Used in Module 200 for features shipping too fast for a per-feature usability review, where a standing metric set substitutes for a manual pass.

### HITL gate
A wired-in Human-in-the-Loop trigger (see HITL) bound to *categories of action* rather than specific tools: any irreversible write, any external send, any financial action above a tenant-defined threshold, any data classification ≥ confidential. The agent presents intent; a human confirms. One of five OWASP LLM01 controls (Module 400 §4.7.10 control 5).

### Honest README
Non-negotiable kata / Practical deliverable documenting where AI was strong, where the human had to take over, where the agent struggled. The *honest* qualifier means: name failures as plainly as successes. The artefact a teammate reads on day one of a new feature to avoid the prior team's wasted hours.

### Human-in-the-Loop (HITL)
A design pattern where humans review or approve agent actions at defined checkpoints in a workflow. Balances automation efficiency with human oversight.

### Hypercare
A short, intense window of heightened support immediately after a launch or major release, when the team watches the system closely, responds fast, and feeds what it learns straight into runbooks and the L1 playbook. It is how a risky launch lands without a 2 a.m. surprise — the bridge between "shipped" and steady-state [post-release support](#support-tiers-l1l3). Module 800 (Wide Theory §5; Deep Theory Topic 4).

### ICE
A lightweight prioritisation score — Impact, Confidence, Ease — used for fast triage when RICE is heavier than the decision warrants. Cheaper to compute and easier to game; suited to early sorting rather than committed ordering.

### Indirect prompt injection
A prompt-injection variant where adversarial instructions arrive inside content the agent reads — retrieved documents, tool outputs, emails, web pages, screenshots — rather than from direct user input. The highest-impact attack pattern at L3 because the agent's authority exceeds the attacker's. EchoLeak (CVE-2025-32711, CVSS 9.3) is the canonical 2025 case. See Prompt injection and Module 400 §4.7.10.

### INVEST
The checklist for a well-formed user story: independent of others, negotiable in detail, valuable to a user, estimable, small enough to fit an iteration, and testable. Module 200's eval criteria for an AI-drafted story require it to pass INVEST before it enters the backlog.

### Jailbreak
Technique to bypass an LLM's safety restrictions in order to elicit harmful, biased, or restricted output. One of the AI-specific risks Module 900 §9.5 covers (Garak / Promptfoo probes); validated via the red-team run in Kata K 9.D.4, not by intent or system-prompt wording.

### Jobs to be Done
In ATX, a Job to be Done is not a task but a *cognitive contract* between an actor and an outcome — "resolve a billing dispute" bundles understanding intent, validating identity, reconciling data, applying policy, choosing a resolution, and communicating it. JTBDs are the atomic unit of delegation: they separate what must be *decided* from what must be *executed* and flag which parts are knowledge-, rule-, or exception-bound. Decomposing work into JTBDs precedes Cognitive Zones / Cognitive Breakpoints mapping in Module 100. The delegation-primitive sense ATX uses here (Module 100, abbreviated *JtD* in that module's body) is narrower than the classic Christensen demand-side reading of the term used in Module 200 (PROD/BA) for user segments and Opportunity Scoring.

### Kano model
A model classifying features by how they affect satisfaction: *basic* (expected; absence frustrates), *performance* (more is better, roughly linearly), and *excitement* (delighters; absence is fine, presence surprises). In Module 200 it stops a team from over-investing in performance features while a missing basic erodes trust.

### Kata
A short, timed, repeatable exercise — capped at 15 minutes on the Wide path, 30 on the Deep path — that ends with a committed artefact, not a closed chat window. Borrowed from martial-arts practice: repeat the move until it is automatic, and keep the result. A kata is not a quiz and not a paraphrase of theory; it is finished only when something reusable exists. Katas chain into a series, each one's output feeding the next.

### Kill-switch
A documented, tested, time-bounded mechanism to halt an agent (or class of agents) in production without redeploying. Must be (a) invocable by a person with phone access, (b) testable in production-equivalent conditions, (c) observable so you know it ran. Treated as a first-class security control in Module 900; kill-switch invocation is human-owned.

### Knowledge Layer
The platform capability that retrieves and serves context (documents, schemas, API specs) to AI agents — typically via RAG patterns. An architectural concern, not a per-project concern: architects who treat knowledge as platform infrastructure enable reuse across multiple agents and teams. Architectural decisions live in Module 400 (Architecture); the build/serving implementation is covered in the Architecture and Infrastructure & Operations modules.

### L3 Design Stack
Four-layer design discipline parallel to engineering's 4-Layer Harness: (1) Prompts — ad hoc per task; (2) structured prompts and **Promptframes** — reusable text intent plus region-level UI intent; (3) **CONTEXT.md + SPEC.md** — product-level + screen-level context for AI build agents; (4) Figma MCP integration — live source-of-truth connection. L3 mastery is knowing which layer to reach for, not writing bigger prompts.

### Lethal trifecta
Security researcher Simon Willison's name (2025) for the three properties that, present together, maximise the blast radius of a prompt-injection attack: access to private data, exposure to untrusted content, and the ability to communicate externally. Remove any one leg and exfiltration is contained. Module 900 uses it as the escalation signal — a High-Impact threat with all three legs active is marked and escalated.

### LINDDUN
Privacy-focused threat modelling framework. Categories: Linkability, Identifiability, Non-repudiation, Detectability, Disclosure of information, Unawareness, Non-compliance. Used alongside or in place of **STRIDE** when the system is privacy-sensitive (PII, health, finance). Module 900 teaches STRIDE-per-Element and folds privacy threats into STRIDE's Information-Disclosure category (§9.2) and OWASP LLM02; LINDDUN is the privacy-specific complement, not taught as a standalone framework in Module 900.

### LLM observability
The discipline of knowing whether an AI system is *worth* running, not merely whether it is running. Extends traditional APM (latency, errors, throughput) with five additional layers: instrumentation, spans/traces, session-level grouping, online evaluation (production scoring for faithfulness, relevance, hallucination, safety, tool-selection), and quality-aware alerting with drift detection. A successful HTTP 200 response can contain a hallucinated or harmful answer — no APM alert fires; only observability that scores behaviour catches it. Module 800 Deep Theory Topic 1 (Runtime Reliability).

### LLM-as-judge
An evaluation pattern where a second LLM call scores an AI feature's output against a written rubric (pass/fail or graded), used when the correct answer is open-ended and exact-match scoring fails. The rubric and its calibration are human-owned: a judge prompt that has not been checked against human labels measures nothing. In Module 200, acceptance criteria are written so they are evaluable by a human *or* an LLM-as-judge (Deep kata K 2.D.3). Module 600 (Quality) owns the judge configuration and its calibration — agreement rate ≥85% per rule against a hand-graded anchor set that always includes a known-bad output, recalibrated on a defined cadence (Kata K 6.D.3).

### LLM-wiki page
A Markdown file with YAML frontmatter and named H2/H3 sections, structured so an AI agent can read, index, and update it the same way a human reader would. Frontmatter carries the addressable metadata (`feature_id`, `traces_to`, `tags`, `date`, etc.); sections carry the content. Multiple LLM-wiki pages are linked from a team `index.md` catalogue and an append-only `log.md`. Used in Module 200 as the canonical shape for spec-packages, acceptance criteria, stakeholder matrices, and findings docs — so any of those artefacts becomes a discoverable, agent-consumable building block rather than a one-off document. Form popularised by Andrej Karpathy ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)).

### LLMOps
The end-to-end discipline of running LLM-based features reliably in production: spanning the inner loop (experiment → evaluate → iterate on prompts and models) and the outer loop (deploy → monitor → collect feedback → retrain or fine-tune). Extends MLOps with LLM-specific concerns: prompt versioning, token economics, hallucination monitoring, provider management, and eval-as-monitor. Module 800 treats running an LLM feature lightly — as one governed workload behind the [EPAM AI DIAL](#epam-ai-dial) gateway — rather than as the module's organising frame (Deep Theory Topic 6, Model Serving).

### Margin
The profit markup a supplier adds on top of cost (base effort + delivery impacts + Contingency reserve). Kept as a separate line from contingency so negotiation can cut one without hiding the other — conflating them lies about both the risk reserve and the profit. See Kata K 10.W.5.

### MCP (Model Context Protocol)
The integration standard for AI systems — *"USB-C for AI applications"* — originated by Anthropic (2024) and broadly adopted. Defines how agents discover and use tools, access context (Resources, Prompts, Tools), and read external data sources (including a live Figma file) in real time, through a three-role model (Host / Client / Server). MCP boundary scoping is system architecture, not protocol detail. In Design (Module 300) it enables **Day 2 Design** composition: agents become informed co-authors rather than blind generators.

### MCP Server
A service that provides context and capabilities to AI agents via the MCP protocol. Exposes Resources, Prompts, and Tools. Architects decide boundaries between servers based on domain, security tier, lifecycle, scale, team ownership, and data source — *not* org chart.

### Medallion architecture
The three-layer data-pipeline pattern (bronze → silver → gold) that turns raw source data into trustworthy business output. Bronze lands data raw as-received as an audit log; silver cleans, deduplicates, and type-casts it into a point-in-time-trustworthy layer; gold joins and aggregates it into the business-ready tables consumers read. Each layer boundary is an audit point and a failure boundary, so a wrong gold metric can be diagnosed by checking silver, then bronze. Owned by Module 700 (Data).

### Memory
The mechanisms by which an agent retains and accesses information beyond a single context window. Three types: in-context (within the current window), external (stored in files / DBs / Confluence, retrieved via RAG or tools), and encoded (patterns fine-tuned into the model). L1 teams rely on in-context only; L3 teams run external memory that updates automatically as the project evolves. Defined as Term 7 of Module 020 Block 6. See Context Window.

### Model
The underlying large language model (LLM) powering an agent. Common choices involve trade-offs between capability, speed, and cost.

### Model Routing
The architectural pattern of classifying each request and routing it to the cheapest capable model tier (small / medium / large-reasoning). The single biggest cost lever in L3 architecture: typical savings 60–80% versus always-large. Requires a cheap classifier, three-tier model serving, a cache layer, and a budget controller.

### MoSCoW
A scope-classification method sorting requirements into Must-have, Should-have, Could-have, and Won't-have-this-time. Used in Module 200 to draw the release boundary explicitly — the *Won't* row is the one that holds back scope creep. Complements scoring methods like RICE, which order items *within* a chosen scope.

### Named prompt frameworks
Five compact frameworks rotating the **7-block prompt anatomy** emphasis: **RTF** (Role/Task/Format, daily tasks); **RACE** (Role/Action/Context/Expectations, business rigor); **COAST** (Context/Objective/Audience/Style/Tone, copy + voice); **ROSES** (Role/Objective/Scenario/Expected Solution/Steps, complex problem-solving); **CRISPE** (Context/Role/Input/Steps/Parameters/Example, technical handoff to AI build agents).

### NFR
**Non-Functional Requirement.** A property of *how* a system performs, not *what* it does — latency, cost, quality, reliability. In AI-enabled systems, cost and quality become first-class NFR families. An NFR without a measurable budget is an aspiration; without a Fitness Function enforcing it, the budget is still an aspiration.

### Nielsen's 10 heuristics
Jakob Nielsen's ten usability heuristics — visibility of system status, match to the real world, user control and freedom, consistency and standards, error prevention, recognition over recall, flexibility and efficiency, aesthetic and minimalist design, help users recover from errors, and help and documentation. Used in Module 200 as a fast usability lens at two moments — framing requirements and reviewing a build — when a full evaluation is out of budget.

### north star metric
The single measure that best captures the value a product delivers to its users — the leading indicator a team optimises, framed alongside input metrics and guardrail metrics so it cannot be gamed. In Module 200 stories trace to the north star (or an input metric feeding it) via the traceability matrix.

### ODCS (Open Data Contract Standard)
A machine-readable YAML format for data contracts. A contract declares `apiVersion` and `kind: DataContract`, then names the dataset, owner, quality expectations, SLA, and schema; the Data Contract CLI validates it on every pipeline run. AI drafts the YAML from a specification; human review verifies business-rule accuracy. Authored in Module 700 (Data), K 7.D.2; consumed by Module 800 (Infrastructure & Operations).

### OKR
A goal-setting frame pairing one qualitative Objective with 2–4 measurable Key Results that say whether it was met. In Module 200 every feature grounds to an OKR and a north star metric, so each user story traces forward to an outcome, not only an output.

### Onboarding Baseline
The carry-forward artefact of Module 010 — a version-controlled `onboarding.md` holding the learner's identity and chosen Deep role, an honest five-dimension maturity self-assessment, a one-paragraph expectation, evidence that the four required tools work, and a running case scoped against the five-point fit gut-check (value hypothesis, a user surface, a codebase, data, a team context). Consumed by Module 020 (maturity-gap work), every role module (running-case reuse), and Module 1111 (running-case reuse — runs one feature from the chosen case end to end through the assembled engine).

### OODA Loop
Observe / Orient / Decide / Act cognitive cycle, applied as the structural method for the **AI swimlane** in an AI-native **Service Blueprint**. Decomposes each AI participant into four stages: Observe (data intake), Orient (synthesis, memory access, intent recognition), Decide (policy/plan selection), Act (execution). The OODA decomposition is *black-box opening* — making AI reasoning visible and auditable.

### Opportunity Brief
The canonical carry-forward artefact of Module 100 — Consulting & SME. A version-controlled, one-page Markdown document containing: problem statement, falsifiable value hypothesis, ROI hypothesis tied to a named business metric, target customer/segment, four-risk-gate evaluation with a binding-gate verdict, commodity-vs-novel classification, Responsible-AI section, source trail with provenance, and a *"no-go"* line. Consumed by Module 200 (PROD/BA spec co-creation), Module 300 (Design intent grounding), Module 400 (Architecture options framing), Module 1000 (portfolio-level Decision Memory), and Module 1111 (assembly portfolio).

### Opportunity Scoring
A prioritisation method that ranks opportunities by *importance + (importance − satisfaction)* — the high-importance outcomes customers are least satisfied with score highest. Derived from the demand-side Jobs to be Done (JTBD) framing (Ulwick). One of the prioritisation lenses in Module 200 alongside RICE and WSJF.

### Orchestrator
An agent responsible for coordinating other agents (subagents). The orchestrator decomposes goals, delegates tasks, and synthesizes results.

### OWASP LLM Top 10
The OWASP Top 10 for Large Language Model Applications — the ten most common ways LLM applications are exploited, drawn from documented incidents (current edition 2025). The entries most relevant to delivery teams: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM06 Excessive Agency. In Module 900 the Wide path runs it as the AI threat checklist (each entry mapped to a CIA property and asset), and the Deep path cross-checks every STRIDE pass against it; the OWASP Top 10 for Agentic Applications (2026) extends it to multi-step agents. In Module 600, Functional QA uses the list as a robustness stress-test catalogue while Security owns threat payload sourcing.

### Pipe-and-Filter
A baseline AI-native design pattern where a request flows through ordered, independently testable filter stages (input guard → retrieve → prompt assembly → model call → output guard). The content-safety and egress filters are stages in this pipeline. One of three non-optional baseline patterns for any production AI feature (with Circuit Breaker and Output Validator). Module 400 Deep Theory §4.7.9 (design patterns). See Content safety, Egress filter, Pipeline.

### Pipeline
A sequence of automated stages that process work from input to output. In AI SDLC, a pipeline might move a feature spec through implementation, testing, review, and deployment stages. See Pipe-and-Filter.

### Policy-as-code
The practice of expressing platform enforcement rules (PII redaction, model allowlists, rate limits, cost caps, safety filters) as version-controlled, CI-tested configuration files that a gateway applies on every request. A policy that is not in version control and not under test is documentation, not control. Each policy should carry at least one positive test, one negative test, and one edge case. Module 800 Deep Theory Topic 1.

### PR provenance block
A structured block in a pull-request body that records how an AI-assisted change was produced: tool and model, context loaded, requirement/spec linked, verification gates run, human-owned decisions and overrides, known limitations, and links to the session log, independent tests, and review. Makes an agent-generated change auditable by a downstream role without the author present; depth scales with change risk. Module 500 (Engineering), Deep kata K 5.D.11; part of the Feature Evidence Chain.

### PRD
**Product Requirements Document.** The document stating what a feature must do and why — problem, target user, scope and non-scope, requirements, success metrics, open questions. At L3 it is kept to one page and structured as an LLM-wiki page so agents can consume it. Module 200's Wide series compresses the whole chain into a one-page PRD plus a traceability matrix (kata K 2.W.7).

### PROD/BA
EPAM's name for the combined Product Management and Business Analysis practice — the role that turns a framed opportunity into an executable spec and owns it through delivery (Module 200). **PROD** (Product Management) decides *what* is worth building and why; **BA** (Business Analysis) makes the requirements precise enough to build and test. The two are taught together because at L3 they converge on one artefact: the spec the rest of the SDLC acts on. A project may staff PROD only, BA only, both, or neither — each configuration shifts *what* breaks, not *whether* something breaks.

### PROD/BA operating model
The four-block model of the L3 PROD/BA daily workflow (Module 200 — PROD/BA): **Context Engineering** (curating the inputs that make spec-drafting agents accurate), **Spec Co-Creation** (drafting executable specs with AI as a synthesis-and-challenge partner, not a ghost-writer), **Agentic Prototyping** (using AI to build throwaway prototypes that validate specs before engineering invests), and **Outcome Auditing** (closing the loop from production signal back to spec, capturing why). The blocks run in that order and carry named artefacts — Context Pack, executable spec + ACs / AI Eval Card, functional prototype, Decision Memory + traceability matrix. In an AI Factory it is a team operating model, not a personal one. Anchors Module 200's Deep Theory.

### Product Context (layer)
The second of the four Architecture Context layers. Holds feature scope, AI feature boundaries (where AI starts and ends in the user journey), user behaviours, success criteria, and acceptance thresholds. Owned by the PROD/BA; enriched at the architecture level. Consumed by AI BA and AI QA agents alongside Business Context.

### Project second brain
The governed project-memory system a PM/DM builds in Module 1000 (Delivery & PM), Deep kata K 10.D.4 — the carry-forward `03-command-center.md`. Built as an LLM-wiki page (YAML frontmatter + named sections): a source map with owner, freshness rule, and privacy/Safe Harbor boundary per source; MCP/Radar search notes; a weekly status-report skeleton; and an approved-source prompt. An assistant reads it over MCP (e.g. a filesystem or Git server pointed at the artefact folder) to produce a current status report without re-reading scattered chats. Distinct from a folder dump: every source carries an owner, a freshness rule, and a retirement rule. See LLM-wiki page, MCP (Model Context Protocol), MCP Server.

### Prompt injection
A class of attack where untrusted text (user input, retrieved content, document, tool output) reaches the model and is interpreted as instructions, bypassing the system prompt or escalating privileges. Direct prompt injection uses user input; indirect prompt injection uses retrieved content or tool output. Listed in OWASP Top 10 for LLM Applications. Validated by the red-team eval suite, not by system-prompt wording. See Module 900 §9.2; the attack is validated by the red-team run in Kata K 9.D.4.

### Prompt-prefix caching
A lossless caching tier that reuses the provider-managed cache of a stable prompt prefix across calls. Anthropic, OpenAI, and Gemini all implement this. Achieves ≈90% input-token-cost and ≈85% latency reduction on cached prefixes — but only if the prompt is structured *stable-first, variable-last*. Putting the user message before the system prompt makes the cache useless. Architectural constraint on every team writing prompts. Module 400 §4.7.8.3 tier 2.

### Promptframe
A wireframe or low-fidelity design artefact whose regions are annotated with prompts for AI-assisted UI generation. Each region note states the content goal, business/user context, constraints, and expected output for that UI block. It directs generation by location; it is not the same as a reusable structured prompt, although its region notes should still follow the 7-block prompt anatomy where useful.

### RACI
A responsibility-assignment grid naming, for each decision or deliverable, who does the work (Responsible), who owns the outcome (Accountable — exactly one), who is asked (Consulted), and who is told (Informed). In Module 200 the PROD/BA uses it to make stakeholder roles explicit on a spec, so AI-drafted artefacts route to the right human for the decisions AI must not make.

### RAG (Retrieval-Augmented Generation)
The pattern of grounding an LLM's output in retrieved context rather than relying on parametric knowledge alone. At architectural depth, RAG is a set of decisions (sources, schema, refresh strategy, provenance, quality metrics, locus) before it is an implementation choice. Patterns range from naive RAG to hybrid (BM25 + embedding + reranking) to agentic RAG. Not to be confused with **RAG status (Red / Amber / Green)**, the unrelated delivery-health signal. See Knowledge Layer.

### RAG status (Red / Amber / Green)
A traffic-light health signal per workstream in a delivery status report — Green on track, Amber at risk, Red off track and a go-to-green action required. The weekly delivery-health memo carries one RAG per workstream. Distinct from RAG (Retrieval-Augmented Generation), the unrelated retrieval pattern. See Kata K 10.3.

### Ramp-up
The period a new team member or a newly-staffed team takes to reach full productivity — nobody is at 100% on day one. A staffing plan models it as a curve (a common rule of thumb is ~30 / 60 / 100% across the first three months; in practice full productivity takes 3–6 months, or 8–12 weeks with strong onboarding). An estimate that assumes month-1 full productivity over-counts capacity and under-prices the work. See Kata K 10.W.4.

### Red-teaming
A structured attempt to make an AI feature do something it should not (jailbreak, prompt injection, sensitive-data extraction), with each attempt logged as the verbatim prompt used, the verbatim response received, and a success/partial/blocked classification. Seeded from the OWASP LLM Top 10 and run in a fresh session with no rubric in context — the same way code authors do not run their own security review. In Module 600, QA owns repeatable execution, logging, and release evidence; Security owns threat payload sourcing. Module 900 (Security) runs the equivalent eval (K 9.D.4). See Red-team log, Jailbreak, Prompt injection.

### Red-team log
A file inside the Module 600 Eval Pack that records each adversarial attempt against an AI feature: attack name, OWASP LLM category, verbatim prompt, target behaviour, observed behaviour, success/partial/blocked classification, required mitigation, and severity. The log makes red-teaming reproducible: without the exact prompt and response, the team cannot verify a fix or carry the attack forward as a regression check. Produced in Kata K 6.D.4.

### Replay store
An append-only store of agent traces sufficient to reproduce a production failure in CI. Required fields: model id and version, decode parameters (temperature, top-p, top-k, seed), full input, retrieved-context hash, system-prompt hash and skill versions loaded, tool calls with arguments and results, timestamps. Same write as the Event Sourcing audit log (Module 400 §4.7.9); two reads: compliance (proves what happened) and replay (reproduces a failure). Module 400 §4.7.7 fourth eval mode.

### Residual risk
The risk that remains after controls are applied — what is still possible when every control works as designed but the threat finds a path anyway. Accepted, never ignored: Module 900 requires a five-field contract (risk statement, named owner, expiry date, re-evaluation triggers, approver). A named individual accepts it; AI cannot. An acceptance missing any field is a deferred decision with no owner.

### Responsible AI
The set of design-time and operations-time concerns that determine whether an AI capability is safe to ship: bias and fairness, contestability and recourse, traceability of training and reference data, transparency and explainability, environmental cost, alignment with company AI principles and external regimes (EU AI Act risk-tier, SR 11-7, sector-specific guidance). Treated as a **discovery-stage** concern in Module 100 (the opportunity brief carries a Responsible-AI section), not a security-stage cleanup.

### RFP (Request for Proposal)
A buyer's procurement document inviting suppliers to bid on a defined piece of work: it states the buyer and the decision, the objective, scope (in / out), constraints, **evaluation criteria with weights**, timeline, and submission rules. An RFP without weighted evaluation criteria can't be won or lost — the scoring gets improvised on the day. Module 1000 (Delivery & PM) generates one in Kata K 10.W.1 and responds to it across the Wide series; the buyer-side cousin focused on price is the RFQ (Request for Quotation). See also Opportunity Brief, the upstream Consulting artefact an RFP is often built against.

### RICE
A backlog-prioritisation score: Reach (how many users), Impact (effect per user), Confidence (how sure you are), divided by Effort. Forces an explicit, comparable rationale per item rather than gut ordering. In Module 200 the Wide kata K 2.W.6 prioritises the backlog with RICE and a named rationale per item — the AI drafts the scores, the human owns the inputs and the final order.

### Risk Gates
The four gates a Consulting/SME team evaluates every opportunity against in Module 100. **Value** — who pays in time, money, or risk if this exists. **Usability** — who has to use it, in what moment, with what cognitive load. **Feasibility** — can current tech (model, data, integrations, latency, cost) deliver at the needed quality bar. **Viability** — does it survive cost, regulation, brand, and team-capacity constraints over a year. L3 framing names the *binding* gate (the one most likely to kill or reshape the opportunity) and writes a verdict citing it. Framework attributed to Marty Cagan.

### rollback
Reverting a shipped change to its prior known-good state when a production signal breaches a threshold. At L3 the rollback is specified *before* ship — the spec names which signals trigger it (error rate, eval pass-rate drift, latency, cost) and who owns the call — so the response is a runbook, not an improvisation. The trigger conditions carry forward to Module 800 (Infra & Ops). Contrast Graceful degradation, the in-request analogue.

### Rubric
A short list of rules naming the behaviour a good AI output must show, scored per output against a golden set. The canonical Module 600 form (Kata K 6.D.1) is 5–7 dimensions, each on a 1–5 scale with anchor descriptions at scores 1/3/5; a 3–5-rule pass/fail list is the starter shape (Module 200's AC-evaluable rubric, the Wide-path starter eval). Anchored with a known-bad example per rule so an LLM-as-judge can apply it consistently, and versioned with the prompt that produced it. Module 600 (Quality) owns the canonical eval rubric; an acceptance criterion is its deterministic cousin. See LLM-as-judge, golden dataset.

### Running case
The single delivery scenario a learner chooses in Module 010 and carries through every module to Final Assembly, so the carry-forward artefacts compose into one portfolio rather than 10 disconnected exercises. It must have enough surface area for all 10 roles (value hypothesis, AI-touched behaviour, UI, architectural decision, codebase, data, deployment, security, team context), validated against a five-point fit gut-check (value hypothesis, a user surface, a codebase, data, a team context). The learner's own project is first choice; otherwise a reference case from [`reference-cases.md`](001-reference-cases.md). Switching cases mid-module breaks the chain.

### SCD Type 2 (Slowly Changing Dimension)
A dimension-modelling pattern that preserves history when an attribute changes: instead of overwriting the value (SCD Type 1, which loses history), it expires the old row and inserts a new version, using `valid_from`, `valid_to` (null for the current record), and `is_current`. A past-period report then joins on both the dimension key and the time period to get that period's value. A correct SCD2 load is idempotent — running it twice leaves the row count unchanged. Built in Module 700 (Data), K 7.D.4.

### Scenario A
Classic deterministic product; AI used as a tool to accelerate the team's work behind the scenes, not as a product feature. The default scope of the AI SDLC Bootcamp.

### Scenario B
AI is in the product itself; the designer shapes how the algorithm behaves, fails, communicates uncertainty. Out of bootcamp scope.

### Scope-Change Management
The discipline of holding a delivery against its scope baseline while triaging change requests honestly. Module 1000 (Delivery & PM) frames it as a three-step loop: capture the change request, evaluate impact (cost / schedule / risk / scope-edge / commercial), route the decision (in-scope / out-of-scope / scope-change with re-baselining). Scope creep is what happens when step two is skipped; rigidity is what happens when step three is skipped. The L3 cut tracks every change in a Decision Memory entry so the rationale survives turnover.

### sdlc-factory
The CodeMie-published SDLC engine the Final Assembly Line (Module 1111) runs on: a plugin (prerequisite `superpowers >= 5.0.7`) that executes an 11-phase pipeline with ten named judgment gates plus a deterministic `qa.ready` exit, three modes (HITL `sdlc-start`, autonomous `sdlc-autonomous`, lightweight task `sdlc-task`), and durable artefacts at `docs/superpowers/runs/<run-id>/` (`decisions.jsonl` + `events.jsonl`). Learners wire their role-agent rules into its `.ai-run/guides/` files; it enforces the line's discipline by where it writes files, not by the runner's discipline. See CodeMie.

### Secure-by-design
The L3 security pattern where security requirements drive the spec, an agent checks every SDLC stage as work moves through it, and humans gate the irreversibles. Contrast with *security-as-review* (the L2 pattern where security signs off only at the end). Module 900 §0 Role Context (security as a release gate at L2 vs a design partner at sprint start at L3) and §9.1 Security Planning.

### Security & Compliance Pack
The carry-forward artefacts of Module 900: (Wide) the auditor-readable **evidence pack** `04-evidence.md` — control identity, test method, monitoring, audit trail — produced by Kata K 9.W.5; (Deep) the **governance pack** `00-decomposition.md` → `08-charter.md` produced by K 9.D.1–6 (the agent-run vulnerability report `09-agentic-vuln-report.md` stays internal to the Deep pack). Consumed by Module 1000 (Delivery & PM) — risk register, status reporting, and the AI-readiness gate — and Module 1111 (Assembly Line — Security subagent, portfolio).

### Semantic caching
A lossy caching tier that returns a prior answer when a new query's embedding is similar enough to a cached query (typical threshold 0.85–0.95). Three architectural decisions: similarity threshold, partitioning (by tenant / user / sensitivity to prevent PII bleed across users), and staleness signal (when the underlying knowledge changes). Module 400 §4.7.8.3 tier 3.

### Semantic model
The relationships-and-measures layer a Power BI report sits on top of gold tables: the tables, their fact-to-dimension relationships, and the DAX measures that define each metric once. Consumers build visuals against the model, so the model — not each individual report — owns metric correctness. Formerly called a Power BI dataset.

### Service Blueprint
Service design map with swimlanes for User Actions / Frontstage UI / Backstage Systems / Support Processes (+ **AI swimlane** in AI-native services). AI-augmented variant uses **OODA Loop** decomposition in the AI swimlane.

### Seven-lens review
A structured code-review practice for AI-generated diffs: seven sequential passes, each hunting a distinct class of AI-introduced gap — behaviour preservation, hidden assumptions, spec/architecture drift, test independence, edge cases, security surface, and over-engineering. Replaces "does this look right?" with seven specific questions. In Module 500 (Engineering) the engineer runs it before opening a PR (Deep kata K 5.D.9); Quality consumes the findings to drive verification and Security consumes the security-lens findings. See Feature Evidence Chain.

### Sigma calibration
Treating an agent's output as a *distribution* rather than a single result, and tuning its variance before production (ATX economics, Module 100, Kata 100.2.6). **Wide sigma** = creative, variable output, acceptable for low-stakes generation; **narrow sigma** = consistent, predictable output, required for regulated or high-volume structured decisions. Levers: model selection, temperature, retrieval precision, prompt constraints, output validation, post-processing. Release only when the measured operating point (accuracy at cost) matches the business-case assumptions.

### Skill
A reusable packaging primitive that bundles a recurring procedure so an agent can pull it into its work — in the Anthropic standard, a `SKILL.md` folder (name + description preloaded by progressive disclosure, body loaded on demand, optional scripts). The role-agent Final Katas (e.g. Module 500 K 5.3) ship as Skills. Contrast Agent Skill, the specific Anthropic standard (see Agent Skill).

### SME (Vertical / Horizontal)
Subject Matter Expert, cut two ways in Module 100. **Vertical SME** (industry expert) knows industry-specific value drivers, regulatory landscape, and competitive prior art — e.g., banking, life sciences, telco, retail. **Horizontal SME** (domain expert) knows how a recurring problem space behaves across many industries — e.g., identity, billing, ordering, claims, content, observability. A complete L3 opportunity brief usually consults both. The L3 SME stops being *"the person who knows things"* and becomes *"the source of an artefact every downstream agent consumes"* (the **Industry Context Pack**).

### Spec Package
The canonical carry-forward artefact of Module 200 (PROD/BA). A version-controlled package built on the LLM-wiki page shape that bundles, for one feature: the problem and value framing carried from the Opportunity Brief, user stories with INVEST-checked acceptance criteria, the eval rubric, NFRs, and a traceability matrix linking each requirement forward to design, tests, and production signal. Consumed by Design (Module 300), Architecture (Module 400), and Engineering (Module 500) so a downstream teammate (or their agent) can start work from the spec without a call. See Carry-forward artefact, traceability matrix, LLM-wiki page.

### Spec-Driven Development
A development methodology where the specification is the primary artifact. AI agents consume specs as their instruction set; spec quality directly determines implementation quality.

### SPEC.md
Screen-level specification for AI build agents: purpose (1 sentence), layout, components used (by exact design-system / Code Connect name), states to implement, design tokens by token name, and design-level acceptance criteria as the six-clause AI-AC (confidence, refusal/fallback, latency, disclosure, feedback, negative AC), with negative AC carried verbatim. See **AI Eval Card** for the Module 200 canonical AC this surfaces. Companion to **CONTEXT.md**; team artifact, version-controlled.

### STRIDE
Threat modelling framework with six categories: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. Used in Module 900 Kata K 9.W.2 (Deep version K 9.D.2) as the framework an agent enumerates threats against a system decomposition, one element at a time.

### STTM (Source-to-Target Mapping)
The formal, row-per-target-column specification of a transformation: for each target column, the source column(s), the transformation logic, the business rule applied, and the data type/nullability. The STTM is the contract between the data engineer who builds and the analyst who consumes — the place a definition like net-of-returns is written down once before any SQL is generated. AI drafts it from plain-language requirements; human review of business-rule correctness is mandatory before implementation. Owned by Module 700 (Data); produced in K 7.D.1.

### Subagent
An agent spawned and directed by an orchestrator agent to handle a specific subtask. Subagents enable parallelism and specialization within a multi-agent system.

### Superpower moment
What a Wide path kata series builds toward — the point where a non-specialist has done something end-to-end in a role they have never staffed (e.g. *"I owned a feature from idea to a developer-ready pack"*). Written so it reads clearly outside the role, not in specialist jargon.

### Support tiers (L1–L3)
The escalation ladder for post-release support, from cheapest to most expensive to involve. **L1** (first line) takes the ticket, follows the playbook, and resolves the known cases. **L1.5** (enriched first line) runs deeper diagnostic scripts before escalating. **L2** (application support) reads logs, reproduces the issue, and applies a documented fix. **L3** (engineering) changes the code or platform when no playbook covers the problem. The operational-improvement loop pushes fixes and new playbooks back down the tiers so the expensive tiers see less repeat work. *Do not confuse these support tiers with the L1/L2/L3 maturity levels of the [AI-SDLC Maturity Framework](#ai-sdlc-maturity-framework) — same letters, different axis.* Module 800 (Wide Theory §5; Deep Theory Topic 3; Deep Kata 8.D.5).

### Synthetic persona
AI agent operationalized as a specific user type (demographics, goal, behavior pattern, real-world constraint, bias risk), prompted to walk through a prototype and report blockers. Used iteratively across prototype revisions, not authored once. Defined in a **fresh session**, separate from the design under test — otherwise the AI generates personas that conveniently match the design's assumptions.

### System Prompt
The foundational instructions defining an agent's role, constraints, available tools, and behaviour; loaded first into the context window and stable across a session, so it prompt-prefix-caches well. In a Claude Code sub-agent the file body is the system prompt (Module 500). See Context Window, Subagent.

### Threat model
A structured enumeration of how a system could be attacked, scored by severity and exploitability, with each threat traced to a mitigation in a specific artefact and an owner. Produced design-time (and updated when the architecture changes), complements (does not replace) a pentest. A model that doesn't trace to file-path mitigations is wall decoration. Module 900 Katas K 9.W.1 (DFD) and K 9.W.2 (STRIDE-per-Element) walk through producing one with an agent and human-editing it; the Final Kata K 9.3 packages it as a reusable role-agent.

### Three-stage validation loop
The Module 200 (PROD/BA) discipline of running every hypothesis through three filters before committing to delivery: (1) **synthetic pre-validation** — an AI persona panel plus assumption stress-test that kills bad hypotheses in hours; (2) **prototype validation** — a functional prototype tested with 3–5 real user sessions for usability and the core value moment; (3) **metrics validation** — a live experiment (A/B, beta, feature flag) that validates at scale on real behaviour. Underneath sits Build–Measure–Learn — each stage is one cycle. Contrasted with jumping straight to stage 3 (six-week sprints building something nobody wanted). See Synthetic persona.

### Tool
A function an agent can invoke during execution to interact with the real world — reading files, running code, calling APIs, querying databases, etc.

### Tool Calling
The mechanism by which an AI model selects and invokes a tool based on its reasoning. The model receives tool descriptions and decides when and how to use them.

### traceability matrix
A table linking each requirement forward to its design, tests, and production signal, and back to the opportunity and outcome metric it serves. It is what lets a downstream teammate (or their agent) start work from the spec without booking a call. In Module 200 the PROD/BA maintains it from opportunity → spec → design → tests → production signal as part of the carry-forward Spec Package. See Carry-forward artefact.

### Trajectory-tolerant evaluation
An evaluation pattern for non-deterministic systems that scores the *outcome* and the *path quality* of a replayed trace, not the exact tool sequence (non-determinism persists even at temperature=0). Pairs with the replay-store. Module 400 §4.7.7.

### user story
A short statement of a requirement from the user's perspective — *as a [role], I want [capability], so that [outcome]* — sized to be built and tested on its own. Quality is judged against INVEST; AI does not change what makes a good story, it speeds drafting and lets you stress 8–12 at once. Each story in Module 200 carries acceptance criteria and traces to an outcome metric.

### Wide path
The horizontal bar of the course's T-shape — shared AI-native delivery literacy across all 10 role modules, run by every learner. Goal: fluency, the ability to read, evaluate, and hand off across roles. ~3.75h per module (45 min theory + a ~120-min, ~6–8 kata series + a 60-min Final Kata), ending in a superpower moment. Contrast with the Deep path.

### Win theme
A specific, buyer-recognised reason your bid beats the competition *for this opportunity* — a named reference customer, a pre-built component, a named team — not a generic claim like "strong delivery". A qualification memo names three; each must be something the buyer would recognise as a real differentiator. See Kata K 10.W.2.

### Workload identity
An OAuth identity mode where the access token represents the *agent itself* as a service principal (typically via client-credentials grant), not a human user. Used for background agents, scheduled tasks, and service-to-service calls where no human is in the loop at call time. It is the opposite of delegated user identity (OAuth 2.1 + PKCE), which carries the human user's consent. The architect picks per MCP server. Module 400 §4.7.3.1.

### WSJF
**Weighted Shortest Job First.** A prioritisation score from SAFe: (user-business value + time criticality + risk-reduction/opportunity-enablement) ÷ job size. Favours small, time-critical, high-value work. An alternative to RICE when delay cost dominates; both appear in Module 200's prioritisation kata.

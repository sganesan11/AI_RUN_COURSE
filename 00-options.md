# 00-options.md

## Architectural Options Analysis — Meridian Retail Group Inventory-Bridge Read Model

### The Core Architectural Decision
*How should the digital storefront (AWS EKS frontend) serve real-time omnichannel inventory and stock availability queries while bridging the 15–30 minute batch-sync latency of the legacy SAP ECC ERP backend across 1,400 stores and 22 regional stacks?*

---

### Option 1: The Event-Driven Read Model (Kafka & CQRS Materialised Views)
* **Core Idea in 3 Bullets:**
  * Ingest SAP inventory change events and store-level picking signals into an asynchronous event broker (Kafka).
  * Materialise local store inventory read models into a low-latency distributed cache (Redis) deployed in AWS EKS clusters.
  * The frontend product detail page (PDP) queries the Redis read model directly, bypassing synchronous SAP database calls.
* **What it Optimises For:** Ultra-low latency read performance (<100ms response time), high read scalability during peak retail traffic, and decoupling frontends from legacy SAP database locking.
* **What it Sacrifices:** Eventual consistency (inventory state lags event bus propagation), increased operational complexity, and infrastructure cost.
* **Meridian Constraint Pressuring This Hardest:** *Junior Internal Team & Operational Complexity* — Operating a Kafka-based event mesh across distributed regional clusters exceeds the baseline operational capability of an internal team transitioning from monolithic legacy stacks.

---

### Option 2: The Direct Synchronous API Bridge (Optimised SAP Gateway & Edge Caching)
* **Core Idea in 3 Bullets:**
  * Build a dedicated API gateway middleware layer that sits in front of legacy SAP ECC instances across regional deployments.
  * Implement aggressive edge caching (CDN and short-TTL Redis cache) for store inventory queries to absorb repetitive traffic.
  * Fall back to direct synchronous SAP RFC/OData calls only when cache TTL expires or store stock is explicitly toggled.
* **What it Optimises For:** Simplicity of data flow (single source of truth without dual-write complexity), immediate visibility into core SAP state when cache is fresh, and minimal new infrastructure components.
* **What it Sacrifices:** Peak throughput scalability (vulnerable to SAP backend connection exhaustion during flash sales) and p95 latency spikes during heavy ERP load.
* **Meridian Constraint Pressuring This Hardest:** *SAP Sync Latency & Database Concurrency* — Direct synchronous queries risk overwhelming legacy SAP ECC instances that already suffer from 15–30 minute batch sync delays and high lock contention.

---

### Option 3: The Boringly Pragmatic Hybrid Fallback (Managed Store-Level Read Replica with Polling) — *The "Boring Option"*
* **Core Idea in 3 Bullets:**
  * Maintain a lightweight relational read replica (PostgreSQL on AWS RDS) per region that polls SAP inventory batch tables every 5 minutes.
  * Layer the AI Availability Assistant directly on top of this read replica using standard SQL queries and simple heuristics.
  * When stock confidence is low or polling age exceeds threshold, automatically fall back to static messaging ("Check with store").
* **What it Optimises For:** Maximum maintainability for a junior internal engineering team, predictable operational costs, zero exotic event brokers, and full alignment with existing AWS relational skillsets.
* **What it Sacrifices:** Real-time stock precision (inherits 5-minute polling lag plus SAP 15-minute batch lag) and sub-second inventory accuracy during rapid-sellout events.
* **Meridian Constraint Pressuring This Hardest:** *7% Phantom Stock Cancellation Rate* — A 5-minute polling delay combined with SAP batch lag may still allow edge-case phantom stock orders if high-demand items sell out rapidly between poll cycles.

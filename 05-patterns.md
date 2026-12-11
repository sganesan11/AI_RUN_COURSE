# 05-patterns.md

## Placed Pattern Catalog — Meridian Omnichannel Commerce (Phase 1)

| Pattern Name | Where on L2 Diagram (Container / Relationship) | Meridian Constraint Addressed | Trade-off / Cost Incurred |
|---|---|---|---|
| **1. Strangler Fig** | Between `Storefront Web App / Mobile App` and regional legacy CRM/SAP storefronts | **22 Regional Stacks Consolidation & Zero-Downtime Cutover:** Must replace legacy regional monoliths incrementally without disrupting active 1,400 store operations. | Increased routing complexity at the API Gateway level during the multi-month transition period; maintaining dual runtimes. |
| **2. Transactional Outbox** | Between `Cart Service`, `Checkout Service`, and `Order Event Bus (Kafka)` | **ADR 002 & Dual-Write Prevention:** Must guarantee atomic event publishing without distributed transaction (2PC) failures across regional PostgreSQL databases and Kafka. | Slight event publishing latency (sweeper interval); requires dedicated outbox table maintenance and cleanup workers. |
| **3. Bulkhead Pattern** | Between `Apollo GraphQL Gateway BFF` and downstream microservices (`Catalog`, `Cart`, `Checkout`, `Availability`) | **Regional Fault Isolation & Resilience:** A sudden surge or outage in the third-party payment gateway or SAP sync must not cascade and bring down the entire storefront or AI availability assistant. | Added configuration tuning overhead for thread-pools and connection limits per service integration boundary. |
| **4. Circuit Breaker** | Between `Cart Service / Availability Service` and `SAP ECC ERP` | **SAP Sync Latency & Connection Protection:** Legacy SAP ECC nodes suffer from 15-30 minute batch latency and lock contention; downstream services must fail fast when SAP is unresponsive. | Temporary degradation of fallback inventory features during active circuit trips; requires careful threshold tuning. |
| **5. Backend for Frontend (BFF)** | Between `Storefront Web App` / `Storefront Mobile App` and microservice layer | **Multi-Channel Responsive Experience:** Web and mobile clients have different payload requirements and latency tolerances; decouples client rendering from backend domain services. | Adds an intermediary gateway layer that must be maintained and versioned alongside client applications. |
| **6. Command Query Responsibility Segregation (CQRS)** | Between `AI Availability Assistant Service`, `Redis Inventory Read Cache`, and `SAP ECC ERP` | **Sub-Second Read Latency vs. Batch Write Reality:** Product detail page availability checks must complete in $< 500\text{ ms}$ while SAP inventory updates are batched every 15-30 minutes. | Introduces eventual consistency where inventory read models lag behind raw SAP master records by up to several minutes. |

---

### Rejected Patterns & Rationale
* **Event Sourcing:** Rejected because the internal engineering team lacks the operational maturity for event-store state reconstruction, and standard relational state with an outbox satisfies Meridian's auditability requirements with significantly lower complexity.
* **Service Mesh (Istio/Linkerd):** Rejected for Phase 1 as it violates the junior team operability constraint, imposing an overly complex infrastructure control plane before basic microservice boundaries are stabilised.

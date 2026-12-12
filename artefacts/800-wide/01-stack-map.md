
# Stack Map: cart-api

## Service Brief
- **Service Name:** `cart-api` (checkout service)
- **Scale:** ~3,000,000 AI calls/month
- **Architecture:** Containers running on Kubernetes behind a load balancer, backed by Postgres and Redis, calling an LLM via the EPAM DIAL gateway for the "summarise my cart" step.

---

## Architecture Diagram (Mermaid)

```mermaid
graph TD
    Client["User / Client Request"] -->|HTTPS| LB["Load Balancer [ops]"]
    LB -->|Routing| K8s["Kubernetes Cluster / Pods [ops]"]
    
    subgraph cart-api [cart-api Application Runtime]
        K8s --> App["cart-api Application Code [mine/Product]"]
    end
    
    App -->|SQL Read/Write| DB["Postgres Database [ops]"]
    App -->|Read/Write Caching| Cache["Redis Cache [ops]"]
    App -->|API Call (Summarise)| Gateway["Company AI Gateway / EPAM DIAL [ops]"]
    
    subgraph Observability [Observability Stack]
        K8s -.->|Logs / Metrics / Traces| Obs["Monitoring & Logging [ops]"]
        App -.->|Application Telemetry| Obs
    end
```

---

## Component Ownership Legend

| Component | Owner | Rationale |
|---|---|---|
| **Load Balancer** | `[ops]` | Infrastructure routing, TLS termination, and ingress traffic management. |
| **Kubernetes Cluster** | `[ops]` | Node provisioning, scaling, container orchestration, and cluster health. |
| **cart-api Application Code** | `[mine/Product]` | Business logic, checkout rules, and cart summarization workflow. |
| **Postgres Database** | `[ops]` | Database hosting, backups, high availability, storage scaling, and patching. |
| **Redis Cache** | `[ops]` | In-memory cache infrastructure hosting and cluster maintenance. |
| **Company AI Gateway (EPAM DIAL)** | `[ops]` | Gateway routing, model proxying, rate-limiting, and credentials management. |
| **Observability Stack** | `[ops]` | Log aggregation, metric collection, and tracing infrastructure. |

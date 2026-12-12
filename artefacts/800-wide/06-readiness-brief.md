# 06-readiness-brief.md — Cloud Operations & Support Pack Readiness Brief (`cart-api`)

## 1. Executive Summary & Verdict
- **Service:** `cart-api` (Meridian Omnichannel Platform)
- **Readiness Status:** **Not Ready (Blocked by unverified kill-switch & monitoring instrumentation)**
- **Primary Blocker:** Lack of a verified automated kill-switch for runaway AI inference loops and incomplete distributed tracing instrumentation.

---

## 2. The Six Readiness Questions Answered

| Readiness Question | Service Status / Answer | Source Artefact / Evidence |
|---|---|---|
| **1. How it deploys and rolls back** | Deployed via secure GitHub Actions CI/CD pipeline using OIDC and SHA-pinned actions. Rolls back instantly via `kubectl rollout undo deployment/cart-api`. | `02-deploy-manifest.md`, `03-ci-workflow.md` |
| **2. Who gets paged** | Tier 2 Cloud Ops / SRE On-Call (PagerDuty primary rotation for `meridian-prod` alerts). | `04-incident-runbook.md` |
| **3. What's monitored** | HTTP latency (`/healthz`, `/readyz`), container CPU/Memory utilization, and container exit status (`OOMKilled`). Distributed tracing: **UNKNOWN — owner needed (Observability Team)**. | `02-deploy-manifest.md`, `04-incident-runbook.md` |
| **4. Per-month cost and the cap** | **$16,500 / month total** ($1,500 flat cloud rent + $15,000 variable AI meter). Soft alert at $12,000; **Hard DIAL gateway cap at $15,000**. | `05-cost-estimate.md` |
| **5. The kill-switch** | **UNKNOWN — owner needed (AI Platform Team)**. Automated gateway rate-limiting is configured via DIAL cost caps, but an instant manual kill-switch for AI features without service restart is currently missing. | `05-cost-estimate.md` |
| **6. Support tier ownership for top two ticket types** | • *Ticket Type 1 (OOM Crash / Memory Exhaustion):* Handled by L2 SRE following `04-incident-runbook.md`.<br>• *Ticket Type 2 (AI Gateway Latency / Timeout):* Handled by L3 Software Engineering following AI Client Integration Runbook. | `04-incident-runbook.md` |

---

## 3. L1–L3 Support Handover Matrix

| Incident / Ticket Type | Initial Receiving Tier | Resolving Tier | Runbook / Playbook Reference |
|---|---|---|---|
| **Container OOMKilled / CrashLoop** | L1 Service Desk / NOC | **L2 Cloud Ops / SRE** | `04-incident-runbook.md` (Rollout Undo & Memory Limit Adjustments) |
| **AI Gateway Timeout / Token Spike** | L1 Service Desk / NOC | **L3 Software Engineering** | AI Gateway Integration Playbook & DIAL Token Telemetry Dashboard |

---

## 4. Maturity Gap & Verdict
- **Maturity Gap:** While infrastructure configuration, CI/CD supply-chain controls, and cost metering are fully established, operational maturity is blocked by the absence of a tested application-level AI kill-switch and incomplete tracing.
- **Final Verdict:** **Hold Release.** The service is not yet safe to operate at scale until the AI kill-switch is verified and the tracing owner is assigned.

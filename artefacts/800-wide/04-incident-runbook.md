# 04-incident-runbook.md — Incident Diagnosis & Runbook (`cart-api` OOMKilled Incident)

## 1. Incident Diagnosis & Ranked Hypotheses

### Symptom Analysis
- **Incident Summary:** Half of `cart-api` pods are in `CrashLoopBackOff` with `OOMKilled` status.
- **Trigger Window:** Began 20 minutes post-deployment of a new version introducing an AI summarisation step.
- **Blast Radius:** Error rate rising; surviving pods experiencing high latency due to load absorption.

### Ranked Hypotheses
1. **Hypothesis 1: Memory Limit Exhaustion (OOM) due to AI Summarisation Payload (Rank 1 - Highest Probability)**
   - *Evidence:* Direct match with `OOMKilled` status and timing (20 minutes post-deploy). AI summarisation steps load large text payloads and model tokenizer buffers into memory, exceeding container memory limits.
   - *Cheapest Diagnostic Step:* Run `kubectl describe pod <crashing-pod> -n meridian-prod` and check `Last State: OOMKilled` along with container resource limits (`resources.limits.memory`).
2. **Hypothesis 2: Memory Leak in the New Summarisation Client Library (Rank 2 - Medium Probability)**
   - *Evidence:* Uncontrolled memory growth over time during summarisation requests without proper garbage collection or stream closure.
   - *Cheapest Diagnostic Step:* Inspect container metrics (`container_memory_working_set_bytes`) over the last 30 minutes in Prometheus/Grafana to observe whether memory climbs linearly until termination.
3. **Hypothesis 3: External Gateway Timeout Causing Connection Queue Buildup (Rank 3 - Low Probability)**
   - *Evidence:* Hanging outbound requests to the AI model gateway holding socket connections and thread pools until memory exhaustion.
   - *Cheapest Diagnostic Step:* Check application error logs for socket timeout exceptions immediately preceding the container crash.

---

## 2. Immediate Mitigation & Durable Fix
- **Immediate Mitigation (Rollback):** Execute a one-step rollback to the previous stable image tag via the CI/CD pipeline or `kubectl rollout undo deployment/cart-api -n meridian-prod`.
- **Durable Fix:** Increase container memory limits (`resources.limits.memory`) to accommodate AI summarisation buffers (e.g., from `512Mi` to `2Gi`) and stream large payloads in chunks rather than buffering entirely in-memory.

---

## 3. Reusable Runbook Entry

| Runbook Field | Operational Details |
|---|---|
| **Detection Signal** | Prometheus alert `KubePodCrashLoopBackOff` or `ContainerOOMKilled` firing for `meridian-prod/cart-api`. |
| **Diagnosis Steps** | 1. Run `kubectl get pods -n meridian-prod -l app=cart-api`<br>2. Run `kubectl describe pod <pod-name> -n meridian-prod` to confirm `OOMKilled`.<br>3. Check Grafana dashboard for memory spikes immediately following recent deployments. |
| **Fix (Durable)** | 1. Increase container memory limit in deployment manifest (`resources.limits.memory`).<br>2. Optimize payload processing in the AI summarisation client code. |
| **Rollback** | Execute `kubectl rollout undo deployment/cart-api -n meridian-prod` to revert the breaking deployment instantly. |
| **Owning Support Tier** | **Tier 2 (L2 Cloud Ops / SRE)** for rollback and immediate mitigation; **Tier 3 (L3 Software Engineering)** for durable code fixes and memory profiling. |

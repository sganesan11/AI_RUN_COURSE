# Deployment Manifest & Production Audit: cart-api

## Service Shape
- **Service Name:** `cart-api`
- **Replicas:** 3
- **Memory:** ~512Mi per replica
- **Port:** 8080
- **Health Check Endpoint:** `/healthz`
- **Environment / Secrets Required:** `DATABASE_URL`, `DIAL_API_KEY`

---

## 1. Generated Kubernetes Deployment Manifest (First Draft)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cart-api
  labels:
    app: cart-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: cart-api
  template:
    metadata:
      labels:
        app: cart-api
    spec:
      containers:
      - name: cart-api
        image: company-registry.io/cart-api:latest
        ports:
        - containerPort: 8080
        env:
        - name: DATABASE_URL
          value: "postgres://user:password@postgres-db:5432/cart"
        - name: DIAL_API_KEY
          value: "sk-dial-secret-key-12345"
```

---

## 2. Fresh-Session Production Audit Table

| Missing Production Control | Why It Matters | One-Line Fix / Addition |
|---|---|---|
| **1. Resource Limits & Requests** | Without CPU/memory requests and limits, a runaway pod can starve other services or cause the node to crash (OOM killed). | Add `resources: { requests: { memory: "256Mi", cpu: "250m" }, limits: { memory: "512Mi", cpu: "500m" } }` to container spec. |
| **2. Liveness & Readiness Probes** | Without health probes (`/healthz`), Kubernetes cannot detect if a pod is deadlocked or traffic is hitting an unready pod. | Add `livenessProbe` and `readinessProbe` blocks hitting HTTP path `/healthz` on port 8080. |
| **3. Secrets Management (Plaintext Env)** | Storing DB credentials and API keys in plaintext environment variables exposes secrets to anyone who can describe the pod. | Move credentials out of inline `env` and reference them securely via Kubernetes `Secret` objects using `valueFrom`. |
| **4. Rolling Update Strategy** | Without a defined strategy (`RollingUpdate`), updates can cause downtime or deploy too aggressively. | Add `strategy: { type: RollingUpdate, rollingUpdate: { maxSurge: 1, maxUnavailable: 0 } }` under `spec`. |
| **5. Image Tag Pinning (`:latest`)** | Using `:latest` tag prevents deterministic rollbacks and makes it impossible to know which exact code version is deployed. | Pin the container image to a specific immutable tag or SHA hash (e.g., `company-registry.io/cart-api:v1.2.0`). |

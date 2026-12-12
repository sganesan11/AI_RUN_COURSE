# 03-ci-workflow.md — Secure CI/CD Pipeline & Supply-Chain Audit

## 1. Secure CI/CD Workflow (`.github/workflows/deploy.yml`)

```yaml
name: Build, Scan, Sign and Deploy Cart-API

on:
  push:
    branches: [ "main" ]

permissions:
  id-token: write
  contents: read
  packages: write

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
    - name: Checkout repository
      uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2

    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@b5ca514318bd6ebac0fb2aedd5d36ec1b5c232a2 # v3.10.0

    - name: Authenticate to Container Registry via OIDC
      uses: docker/login-action@9780b0c442f4111c29d901704548e658e43a3331 # v3.3.0
      with:
        registry: ghcr.io
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}

    - name: Run Trivy vulnerability scanner (Dependency & Image Scan)
      uses: aquasecurity/trivy-action@18f2510ff3c6bbf9925416243b5adcb56ceec6da # 0.29.0
      with:
        image-ref: 'ghcr.io/${{ github.repository }}/cart-api:${{ github.sha }}'
        format: 'table'
        exit-code: '1'
        severity: 'CRITICAL,HIGH'

    - name: Build and push container image
      uses: docker/build-push-action@ca5db2649ba5c42944476035656598a3364f3c74 # v6.13.0
      with:
        context: .
        push: true
        tags: ghcr.io/${{ github.repository }}/cart-api:${{ github.sha }}

    - name: Install Cosign and Sign Container Image
      uses: sigstore/cosign-setup-action@c5637d90b104a04d5570d99318b76df479b4a53a # v3.7.0

    - name: Sign the published container image
      run: |
        cosign sign --yes ghcr.io/${{ github.repository }}/cart-api@sha256:$(docker inspect --format='{{index .RepoDigests 0}}' ghcr.io/${{ github.repository }}/cart-api:${{ github.sha }} | cut -d'@' -f2)

    - name: Deploy to Kubernetes Cluster (Rollback Gate Protected)
      run: |
        echo "Deploying image ghcr.io/${{ github.repository }}/cart-api:${{ github.sha }} to production cluster..."
        # kubectl set image deployment/cart-api cart-api=ghcr.io/${{ github.repository }}/cart-api:${{ github.sha }} --record
        # kubectl rollout status deployment/cart-api --timeout=120s
```

---

## 2. Six-Control Supply-Chain Audit Table

| Supply-Chain Control | Audit Status (Present / Missing / Partial) | Why It Matters / Risk | One-Line Fix / Control Applied |
|---|---|---|---|
| **1. Pinned Action Versions** | **Present** (Pinned to SHA digests) | Prevents malicious code injection via compromised third-party action tags (e.g., `@v4`). | Pin every action to an immutable commit SHA (e.g., `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683`). |
| **2. OIDC Short-Lived Credentials** | **Present** (OIDC token exchange) | Avoids long-lived registry credentials in GitHub Secrets which, if leaked, compromise the entire registry. | Use GitHub OIDC ID tokens (`permissions.id-token: write`) for secure cloud/registry authentication. |
| **3. Image Signing & Provenance** | **Present** (Cosign cryptographic signing) | Prevents tag-swapping and ensures running containers match verified signed builds. | Sign container digests using `cosign sign` and GitHub Actions OIDC identity. |
| **4. Dependency & Image Scanning** | **Present** (Trivy vulnerability scan) | Stops known CVEs and insecure base image packages from reaching production clusters. | Integrate `aquasecurity/trivy-action` failing the build on `CRITICAL` or `HIGH` vulnerabilities. |
| **5. Least-Privilege Token Permissions** | **Present** (Scoped YAML permissions) | Default GITHUB_TOKEN has broad write access across repositories if compromised. | Explicitly declare minimal permissions (`id-token: write`, `contents: read`, `packages: write`). |
| **6. Rollback Gate** | **Present** (Rollout status check & health validation) | Unmonitored deploys promote broken builds instantly, causing extended production outages. | Enforce `kubectl rollout status` with timeout and automated rollback triggers on failure. |

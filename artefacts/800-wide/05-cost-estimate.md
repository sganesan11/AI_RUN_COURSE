# 05-cost-estimate.md — Monthly Cloud & AI Cost Estimation & Gateway Cap

## 1. Line-by-Line Cost Arithmetic

| Cost Component | Pricing Specification | Monthly Volume / Units | Calculation Formula | Monthly Cost (USD) |
|---|---|---|---|---|
| **Cloud Rent (Compute & Infra)** | 3 pods + 1 Postgres + 1 Redis + 1 LB | Flat monthly allocation | Flat Rate | **$1,500.00** |
| **AI Input Tokens** | $2.50 per 1 Million tokens | 3,000,000 calls × 1,200 tokens = 3,600,000,000 tokens | $\frac{3,600,000,000}{1,000,000} \times \$2.50$ | **$9,000.00** |
| **AI Output Tokens** | $10.00 per 1 Million tokens | 3,000,000 calls × 200 tokens = 600,000,000 tokens | $\frac{600,000,000}{1,000,000} \times \$10.00$ | **$6,000.00** |
| **Total Monthly Operating Cost** | — | — | $\$1,500 + \$9,000 + \$6,000$ | **$16,500.00 / month** |

---

## 2. Cost Attribution & Split (Rent vs. Meter)
- **Sticky Cloud Rent (Infrastructure):** **$1,500 / month** (9.1% of total) — Flat baseline cost covering compute pods, database, caching, and load balancing. Owned by Platform & Infrastructure.
- **AI Meter (Variable Traffic-Scaled Spend):** **$15,000 / month** (90.9% of total) — Scales directly with inference volume and user interaction frequency. Owned by **Omnichannel Feature Team / P&L (Sarah Chen's Product Unit)**.

---

## 3. Ship / Mitigation Recommendation & DIAL Gateway Cap
- **Threshold & Recommendation:** **Ship with Mitigation & Hard Gateway Cap.** At $16,500/month, the AI meter dominates operating costs. Without strict request throttling and caching (e.g., Redis cart response memoization), volume spikes risk runaway expenditure.
- **DIAL Gateway Cost Controls:**
  - **Soft Alert Threshold:** **$12,000 / month** (Triggers automated Slack notification to Engineering Lead and Product Owner).
  - **Hard Gateway Cost Cap:** **$15,000 / month** (Triggers automatic request refusal / fallback to static templates at the AI gateway level to prevent runaway billing loops).

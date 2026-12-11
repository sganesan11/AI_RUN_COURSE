# 06-spec.md

## Screen-Level Design Specifications & AI-AC Mapping

### Component 1: Confidence-Graded Availability Badge (`Badge.Availability`)
* **Component:** `Badge.Availability`
* **Variants:** 
  * `Green` (>90% confidence / High certainty)
  * `Amber` (70–90% confidence / Moderate sync risk)
  * `Red` (<70% confidence / Stale sync or unverified)
* **Color Tokens:** 
  * Green: `--color-success-bg (#E6F4EA)`, `--color-success-text (#137333)`
  * Amber: `--color-warning-bg (#FEF7E0)`, `--color-warning-text (#B06000)`
  * Red: `--color-error-bg (#FCE8E6)`, `--color-error-text (#C5221F)`
* **Typography:** `--font-caption-medium` (12px / Inter / Medium)
* **Placement:** Immediately below the price and add-to-cart CTA on the Product Detail Page (PDP).
* **Linked AI-AC:** AI-AC1 (Confidence), AI-AC3 (Latency), AI-AC4 (Disclosure), AI-AC6 (Negative AC).
* **Visual Gate:** Must never render a Green variant when stock data is missing or sync latency exceeds 60 minutes.

---

### Component 2: Sync Timestamp & Disclosure Tooltip (`Text.StalenessTimestamp`)
* **Component:** `Text.StalenessTimestamp`
* **Variants:** 
  * `Live` ("Synced 18 mins ago via SAP")
  * `StaleWarning` ("Stock status unverified — please call store to confirm")
* **Color Tokens:** `--color-text-secondary (#5F6368)`
* **Typography:** `--font-small-regular` (11px / Inter / Regular)
* **Placement:** Directly adjacent to the availability badge or inside the expanded store selector dropdown.
* **Linked AI-AC:** AI-AC2 (Refusal / Fallback), AI-AC4 (Disclosure).
* **Visual Gate:** Must display clear fallback text whenever the 60-minute sync threshold is breached.

---

### Component 3: Discrepancy Feedback Widget (`Widget.AccuracyFeedback`)
* **Component:** `Widget.AccuracyFeedback`
* **Variants:** 
  * `InlinePrompt` ("Was this accurate? [Yes] [No]")
  * `SubmittedState` ("Thank you for helping improve inventory accuracy!")
* **Color Tokens:** `--color-surface-container (#F8F9FA)`, `--color-primary (#1A73E8)`
* **Typography:** `--font-body-small` (13px / Inter / Regular)
* **Placement:** Bottom of the store availability accordion drawer.
* **Linked AI-AC:** AI-AC5 (Feedback).
* **Visual Gate:** Must transition smoothly to the `SubmittedState` upon user tap without reloading the page.

---

## Definition of Handoff Done (Checklist)
- [x] All 3 AI Acceptance Criteria refined into detailed design specs.
- [x] Component names, variants, color tokens, and typography explicitly defined.
- [x] Placement and visual gates documented for each component.
- [x] Negative AC and fallback states explicitly covered.
- [x] Context (`06-context.md`) and Specification (`06-spec.md`) successfully created and linked.

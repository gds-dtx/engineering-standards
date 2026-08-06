---
layout: default
title: Classification Rubric
permalink: /classification-rubric/
---

# Classification Rubric

This page documents **how** conformance levels (MUST / SHOULD / COULD) are assigned to each standard. The rubric makes classification decisions transparent, repeatable, and challengeable.

## Scoring Matrix

Each standard is assessed against five factors. Each factor receives a score of 0, 1, or 2 and is multiplied by its weight.

| Factor | Weight | 0 | 1 | 2 |
|--------|:------:|---|---|---|
| **Legal/regulatory obligation** | 3 | No legal basis | Implied by regulation or statutory guidance | Directly mandated by UK legislation or statutory instrument |
| **Source tier** | 2 | No established source | Tier 2 (established industry practice: DORA, framework docs, PEPs) | Tier 1 (authoritative: government bodies, legislation, international standards) |
| **Security/safety impact** | 2 | Low (developer experience, code quality) | Medium (operational risk, data quality) | High (confidentiality breach, safety risk, service outage) |
| **Source convergence** | 1 | Single source cites this requirement | Two independent sources agree | Three or more authoritative sources mandate it |
| **Enforceability** | 1 | Manual only (ways-of-working) | Partially automatable (peer review + periodic audit) | Fully automatable (CI/CD) |

**Maximum possible score: 18**

## Score-to-Conformance Mapping

| Total Score | Conformance Level | Meaning |
|:-----------:|:-----------------:|---------|
| 12–18 | **MUST** | Mandatory. Non-compliance is a blocker at service assessment. |
| 7–11 | **SHOULD** | Expected norm. Teams must justify non-compliance with an ADR. |
| 0–6 | **COULD** | Recommended. Adoption is encouraged but not required. |

## Override Rules

Two situations override the scoring formula:

1. **Legal mandate override:** If Factor 1 (Legal/regulatory obligation) scores **2**, the standard is always **MUST** regardless of total score. UK legislation is non-negotiable.

2. **Security floor override:** If Factor 3 (Security/safety impact) scores **2** AND Factor 2 (Source tier) scores **≥ 1**, the minimum conformance is **SHOULD**. Security-critical items backed by authoritative sources cannot be COULD.

## Source Tiers

The tier system is defined in the [methodology](/methodology/) page:

- **Tier 1 — Authoritative (score 2):** Government bodies, legislation, international standards bodies (NCSC, OWASP, W3C, NIST, ISO, UK legislation)
- **Tier 2 — Established (score 1):** Industry research, official framework documentation (DORA, Google SRE, Django docs, Spring Framework, Python PEPs)
- **No established source (score 0):** Internal standards or team conventions with no external backing

## How to Read a Derivation

Each standard includes a **Derivation** section showing how its conformance level was determined:

| Factor | Score | Justification |
|--------|:-----:|---------------|
| Legal/regulatory obligation | 2 | Public Sector Bodies Accessibility Regulations 2018 |
| Source tier | 2 | Tier 1 primary — UK legislation |
| Security/safety impact | 2 | Excludes 1 in 5 UK citizens from public services |
| Source convergence | 2 | W3C WCAG + UK legislation + GDS Service Standard |
| Enforceability | 1 | Partially automatable (axe-core CI + manual AT testing) |

**Total: 16/18 → MUST** *(legal mandate override also applies)*

## Challenging a Classification

If you believe a standard's conformance level is incorrect:

1. Check the Derivation section — does any factor score seem wrong?
2. Raise an issue referencing the specific factor and your evidence
3. The governance team will re-score and update if warranted
4. Changes to conformance levels require updating both the standard and `docs/_data/derivations.yaml`

## Relationship to Compliance Assessment

The classification rubric determines **what level of compliance is expected**. The [compliance assessment framework](/compliance-assessment/) determines **how teams demonstrate and measure their compliance** against each standard.

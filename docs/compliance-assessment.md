---
layout: default
title: Compliance Assessment Framework
permalink: /compliance-assessment/
---

# Compliance Assessment Framework

This framework provides a structured way for teams to assess, measure, and demonstrate compliance with the UK Government Engineering Standards.

## Maturity Levels

Each standard is scored on a 4-level maturity scale:

| Level | Name | Definition | Evidence |
|:-----:|------|------------|----------|
| 0 | **Not addressed** | No evidence of compliance. The standard has not been considered. | None |
| 1 | **Aware** | The team acknowledges the standard. Partial or ad-hoc compliance exists. No systematic process. | Team discussion, backlog item, or intent to comply documented |
| 2 | **Implemented** | Systematic compliance demonstrated. Evidence exists. | Automated checks passing, documented process, or artefacts present |
| 3 | **Embedded** | Compliance is continuously verified, monitored, and improved. Team handles exceptions formally. | Trend data, continuous monitoring, exception process with ADRs |

## Expectations by Conformance Level

Not all standards require the same maturity level:

| Standard Conformance | Minimum at Service Assessment | Below Minimum |
|:--------------------:|:-----------------------------:|---------------|
| **MUST** | Level 2 (Implemented) | Blocker — requires documented exemption (ADR) |
| **SHOULD** | Level 1 (Aware) | Requires justification in assessment |
| **COULD** | Any level | No action required |

## Scoring

### Per-Standard Score

Each standard receives a score from 0 to 3. The score represents the team's current maturity against that specific standard.

### Per-Category Score

For each category (SEC, ENG, ARC, OPS, DAT, ACC, EMG), calculate:

```
Category score = (sum of standard scores) / (number of standards × 3) × 100%
```

### Overall Compliance Score

The overall score applies weighting by conformance level:

```
Overall = Σ (score × weight) / Σ (max_score × weight) × 100%

Where weight = 3 for MUST, 2 for SHOULD, 1 for COULD
```

## Assessment Workflow

### 1. Generate baseline

Run the automated compliance checker against your repository:

```bash
python scripts/check_compliance.py --repo-path . --output assessment
```

This generates a `team-assessment.yaml` file pre-populated with:
- Automated checks that pass → Level 2
- Automated checks that fail → Level 0
- Manual-review items → "requires input"

### 2. Complete manual assessment

Fill in the remaining items with evidence:

```yaml
standards:
  - id: ENG-004
    level: 2
    evidence: "README, ADRs in docs/adr/, runbook in docs/runbook.md"
    assessor: "jane.smith"
    date: "2026-08-01"
```

### 3. Version control the assessment

Commit `team-assessment.yaml` to your repository. This creates an audit trail of compliance over time.

### 4. Review at service assessment

Service assessment reviewers reference the team-assessment file alongside the service. They verify that evidence links are valid and levels are accurately self-reported.

## Exemptions

If a team cannot meet a MUST standard, they must:

1. Document the reason in an Architecture Decision Record (ADR)
2. Record the exemption in their `team-assessment.yaml` with `exempt: true` and a reference to the ADR
3. Define a timeline for remediation (if applicable)
4. Get sign-off from the appropriate governance body

```yaml
standards:
  - id: SEC-007
    level: 0
    exempt: true
    exemption_adr: "docs/adr/0012-pen-test-waiver.md"
    exemption_reason: "Internal-only service with no citizen data; risk accepted by SIRO"
    review_date: "2027-02-01"
```

## Assessment Template

Copy `docs/templates/team-assessment.yaml` into your repository as a starting point. See the [template documentation](templates/README.md) for field definitions.

## Frequency

| Trigger | Action |
|---------|--------|
| New service entering beta | Full initial assessment |
| Quarterly review | Re-assess standards that scored Level 0 or 1 |
| After significant architecture change | Re-assess affected categories |
| Annual governance review | Full re-assessment |

## Relationship to Classification Rubric

The [classification rubric](/classification-rubric/) determines **what conformance level a standard has** (MUST/SHOULD/COULD). This compliance assessment framework determines **how teams demonstrate they meet those standards**. The two work together: the rubric sets the bar, the assessment measures whether you clear it.

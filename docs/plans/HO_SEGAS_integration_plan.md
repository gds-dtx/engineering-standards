# Integration Plan: Home Office SEGAS into Engineering Standards

**Branch:** `Eng_HO_Segas_Integrate`  
**Source:** https://engineering.homeoffice.gov.uk/  
**Target repo:** `gds-dtx/engineering-standards`  
**Date:** 2026-08-05  
**Companion document:** [Comparison: DTx vs HO SEGAS](HO_SEGAS_comparison.md)

---

## 1. Executive Summary

The Home Office (HO) engineering site publishes **Principles**, **Standards (SEGAS-xxxxx)**, and **Patterns** — a mature, publicly-licensed body of engineering guidance aimed at HO DDaT teams but broadly applicable across UK Gov. This plan proposes integrating relevant SEGAS elements as a new **trusted source** and selectively enriching our existing standards (or creating new ones) where the HO material fills gaps or strengthens traceability.

The approach is **additive** — we reference HO SEGAS as evidence, not fork their content wholesale.

The most significant integration opportunity is in **CI/CD and deployment** — where HO's patterns (IaC, immutable artefacts, deployment strategy, commit signing) complete our pipeline coverage from 4/6 stages to 6/6.

---

## 2. What the HO Engineering Site Contains

| Layer | Count | Description |
|-------|-------|-------------|
| **Principles** | ~12 | Behavioural guidelines (e.g. "Deploy little and often", "Keep it simple", "Proportionate security") |
| **Standards (SEGAS)** | 19 | Mandatory/expected practices with requirement language (e.g. SEGAS-00005 IaC, SEGAS-00013 Developer Testing, SEGAS-00010 Encryption) |
| **Patterns** | 12 | Recommended implementation approaches (e.g. Monitoring-as-Code, OpenTelemetry, Shift Left, Code Reviews) |

Key characteristics:
- Uses "MUST" language in standards (aligns with RFC 2119 approach)
- Organised by guilds (Security, AI, Software Design, etc.)
- GitHub-based review process with engineering leadership approval
- Published under Open Government Licence v3.0

---

## 3. Mapping HO SEGAS → Existing Standards

### 3.1 Direct Overlaps (strengthen source traceability)

| HO SEGAS | Our Standard | Action |
|----------|-------------|--------|
| SEGAS-00005 Infrastructure as Code | ENG standards (partial) | Add as Tier 1 source to relevant standards |
| SEGAS-00013 Developer Testing | ENG-003 CI & Automated Testing | Add as Tier 1 corroborating source |
| SEGAS-00006 Managing Secrets | SEC-003 No secrets in source code | Add as Tier 1 source |
| SEGAS-00010 Encrypting data | SEC-001 HTTPS everywhere | Add as Tier 1 source (broader scope) |
| SEGAS-00008 Accessibility | ACC-001 WCAG 2.2 AA | Add as Tier 1 source |
| SEGAS-00018 Collect DORA metrics | OPS-002, OPS-005 | Add as Tier 1 source |
| SEGAS-00011 Infrastructure monitoring | OPS-001 Monitor & alert | Add as Tier 1 source |
| SEGAS-00015 Designing an API | ARC-003 RESTful APIs | Add as Tier 1 source |
| SEGAS-00016 Documenting an API | ARC-003 (partial) | Add as Tier 1 source |

### 3.2 Gap Standards (new standards to create)

| HO SEGAS | Gap in our repo | Proposed new standard |
|----------|----------------|----------------------|
| SEGAS-00005 Infrastructure as Code | No IaC standard | **ENG-011**: Infrastructure as Code |
| SEGAS-00009 Signing code commits | No commit signing standard | **ENG-010**: Signed commits on protected branches |
| SEGAS-00010 Encrypting data at rest | SEC-001 only covers transport | **SEC-010**: Encryption at rest for sensitive data |
| SEGAS-00015/16 API Design + Docs | ARC-003 is high-level | **ARC-007**: API documented with OpenAPI spec |
| HO Pattern: Observability by OpenTelemetry | No OTel standard | **OPS-008**: OpenTelemetry as observability standard |
| HO Pattern: Monitoring-as-Code | No MaC standard | **OPS-009**: Monitoring configuration as code |
| HO Pattern: Immutable artefacts | No build artefact standard | **ENG-009**: Immutable build artefacts |
| HO Pattern: Selecting deployment strategy | OPS-002 mentions frequency, not strategy | **OPS-010**: Documented deployment strategy |
| HO Pattern: Threat modelling | No threat modelling standard | **SEC-011**: Threat modelling for new services |

### 3.3 Principles → Enrichment of existing "Rationale" sections

HO principles don't map to new standards but can strengthen rationale and "What good looks like" sections:

| HO Principle | Enriches |
|-------------|----------|
| Automate to eliminate manual steps | ENG-003, OPS-002 |
| Deploy little and often | OPS-002 |
| Monitor and measure proactively | OPS-001, OPS-005 |
| Proportionate security | SEC standards (useful nuance) |
| Keep it simple | ARC-002 (12-factor) |
| End to end product ownership | OPS-003, OPS-007 |
| Design from evidence | ENG-004 (ADRs) |

---

## 4. Implementation Plan

### Phase 1: Source Registration (Week 1)

1. **Add `engineering.homeoffice.gov.uk` to `scripts/trusted_sources.yaml`**  
   - Tier: **Tier 1** (it's a UK Government department's official engineering body)
   - Rationale: Published by HO DDaT Engineering Profession, Open Government Licence, assessor-grade authority

2. **Create source entry in the sources graph**  
   - Add "ho-segas" as a new source node in the D3 graph data
   - Connect to all standards it will support

### Phase 2: CI/CD & Deployment Pipeline Standards (Weeks 1-2)

This is the highest-value integration area. Currently our pipeline coverage has gaps at the BUILD and DEPLOY stages. New standards fill these:

```
COMMIT          BUILD           TEST            DEPLOY          OBSERVE         RESPOND
─────────────── ─────────────── ─────────────── ─────────────── ─────────────── ───────────────
ENG-002         ENG-003         ENG-003         NEW: OPS-010    OPS-001         OPS-003
Version ctrl    CI pipeline     Auto tests      Deploy strategy Monitor/alert   Incidents

NEW: ENG-010    NEW: ENG-009    SEC-002         OPS-002         OPS-006         OPS-004
Signed commits  Immut. artefact Dep scanning    Weekly+ deploys Struct logging  DR tested

SEC-003         NEW: ENG-011    SEC-006                         NEW: OPS-008    OPS-007
No secrets      IaC             Container scan                  OpenTelemetry   On-call

                                                                NEW: OPS-009
                                                                MaC
```

**Priority order for CI/CD standards:**

1. **ENG-011** (Infrastructure as Code) — MUST — foundational; enables reproducible environments
2. **OPS-010** (Deployment strategy) — MUST — teams document their chosen approach (blue/green, canary, rolling)
3. **ENG-009** (Immutable artefacts) — SHOULD — what's tested is what's deployed
4. **ENG-010** (Signed commits) — SHOULD — supply chain integrity, audit trail

**For each new CI/CD standard, include:**
- GitHub Actions example workflow snippet
- GitLab CI equivalent
- Links to cloud-provider specifics (AWS CodePipeline, Azure DevOps, GCP Cloud Build)
- How it integrates with existing standards (cross-references)

### Phase 3: Strengthen Existing Standards (Weeks 2-3)

For each overlap identified in §3.1:
1. Add a row to the `## Source traceability` table citing the SEGAS URL
2. Review "What good looks like" against HO's requirements — add any HO-specific guidance that strengthens ours
3. Cross-reference the HO principle that underpins the standard (in Rationale)

Specific updates for CI/CD-adjacent existing standards:
- **ENG-003** (CI): Add HO's TDD recommendation and "Red, Green, Refactor" to "What good looks like"
- **OPS-002** (Deployment frequency): Add HO's "Deploy little and often" principle as rationale; reference OPS-010 for how
- **SEC-002** (Dependency scanning): Add SEGAS-00007 as source; adopt their broader "managing security of dependencies" framing in rationale

### Phase 4: Security & Observability Standards (Weeks 3-4)

1. **SEC-010** (Encryption at rest) — MUST — cites SEGAS-00010 + NCSC
2. **SEC-011** (Threat modelling) — SHOULD — cites HO threat modelling pattern + NCSC guidance
3. **OPS-008** (OpenTelemetry) — SHOULD — vendor-neutral observability, cites HO OTel pattern
4. **OPS-009** (Monitoring-as-Code) — SHOULD — dashboards/alerts in VCS, cites HO MaC pattern

### Phase 5: Remaining Standards (Week 4)

1. **ARC-007** (API documentation with OpenAPI) — SHOULD — cites SEGAS-00015/16
2. Review whether **ENG-008** (Low-code governance) is applicable to DTx context — park if not

### Phase 6: Patterns Integration Decision

Consider whether to introduce a `patterns/` directory alongside `standards/`:
- HO separates "standards" (MUST) from "patterns" (recommended approaches)
- Our repo currently only has standards with "COULD" for softer guidance
- **Decision point**: Either:
  - (A) Keep everything as standards with COULD conformance for pattern-equivalent content
  - (B) Introduce a `patterns/` concept to the repo (bigger structural change)
  
**Recommendation:** Option A for now — patterns become SHOULD/COULD-level standards. This avoids structural churn and keeps the consumption model simple.

### Phase 7: Index & Documentation Updates (Week 4-5)

1. Update `standards-index.yaml` with all new standards
2. Update module `standards-index.yaml` files
3. Rebuild the sources graph (`/rebuild-graph`)
4. Update `docs/sources-graph.md` with new HO SEGAS linkages
5. Publish comparison page to docs site (from `HO_SEGAS_comparison.md`)
6. Run `/preflight` to validate

---

## 5. CI/CD Tooling & Deployment Mechanisms Update

Beyond the standards themselves, the integration should update enforcement automation:

### 5.1 New CI checks to implement

| Standard | Automated check | Implementation |
|----------|----------------|----------------|
| ENG-010 (Signed commits) | Verify commit signatures on PRs | GitHub branch protection rule + custom action |
| ENG-011 (IaC) | Check for Terraform/k8s/Helm files in infra repos | Pattern-match in compliance checker |
| ENG-009 (Immutable artefacts) | Verify container images are tagged with SHA, not `:latest` | Regex check on deployment manifests |
| OPS-009 (MaC) | Check monitoring config exists alongside app code | File-existence check (e.g. `monitoring/`, `dashboards/`) |
| OPS-010 (Deployment strategy) | Check for deployment strategy documentation | File-existence check (e.g. `docs/deployment-strategy.md` or ADR) |

### 5.2 Compliance checker updates

The existing `rules.json` in `modules/core/` needs new rules for:
- Terraform file presence (`.tf` files or `terragrunt.hcl`)
- Helm chart or kustomize presence for k8s deployments
- Container image tag format validation
- Commit signature verification status
- OpenAPI spec file presence (`openapi.yaml` or `openapi.json`)

### 5.3 GitHub Actions workflow templates

Create reusable workflow templates (in `docs/` or a new `templates/` directory):
- `ci-with-signing.yml` — CI that verifies signed commits
- `build-immutable.yml` — Build step that produces SHA-tagged artefacts
- `deploy-strategy.yml` — Parameterised deployment (blue/green, canary, rolling)
- `iac-validate.yml` — Terraform plan + security scan (tfsec/checkov)

---

## 6. Governance Considerations

| Concern | Mitigation |
|---------|-----------|
| HO content changes independently | Pin URLs to specific versions/dates; review quarterly |
| Licence compatibility | HO site is OGL v3.0 — compatible with our repo licence |
| Duplication vs. reference | We reference and cite, not copy — our standards remain self-contained |
| HO-specific vs. cross-gov | Only integrate elements that are genuinely cross-government applicable |
| Maintenance burden | Each integrated source gets a `last_reviewed` date; stale = 6 months |
| CI check false positives | New automated checks run in advisory mode for 1 sprint before blocking |

---

## 7. Success Criteria

- [ ] `engineering.homeoffice.gov.uk` registered as Tier 1 trusted source
- [ ] 9 existing standards enriched with HO SEGAS traceability
- [ ] 9 new standards created (4 CI/CD, 2 Security, 2 Observability, 1 Architecture)
- [ ] CI/CD pipeline coverage: 6/6 stages have at least one standard
- [ ] Sources graph updated and rendering correctly
- [ ] All new standards pass `/preflight` validation
- [ ] No conformance level inflation (HO MUST ≠ automatic MUST in our context)
- [ ] Comparison page published to docs site
- [ ] 5 new CI automated checks implemented (advisory mode)
- [ ] GitHub Actions templates created for new CI/CD standards

---

## 8. Risks & Open Questions

1. **Should we integrate HO principles as a separate "principles" layer?** Currently our repo is standards-only. Principles could live as a separate module or as rationale enrichment (recommendation: rationale enrichment for now).

2. **SEGAS numbering vs our numbering:** We use category-prefixed IDs (ENG-001), HO uses SEGAS-00001. No conflict, but the source traceability table should clearly reference SEGAS codes.

3. **Depth of content:** HO standards have 4-6 mandatory requirements each. Our format uses a single "Standard" statement + "What good looks like". Consider whether our format needs expanding — or whether the detail belongs in linked guidance pages.

4. **Low-code governance (ENG-008):** Relevance depends on whether DTx teams use low-code platforms. Park if not applicable.

5. **IaC tooling prescriptiveness:** HO specifically mandates Terraform. Should we be tool-agnostic (any IaC tool) or prescriptive (Terraform preferred)? Recommendation: tool-agnostic standard with Terraform examples, since cloud platform choice varies across gov.

6. **Deployment strategy enforcement:** Hard to validate automatically beyond "documentation exists". The quality of the strategy (appropriate to the service's risk profile) requires periodic audit — automated check is presence-only.

7. **Commit signing adoption curve:** Mandating signed commits requires GPG/SSH key setup for all developers. Start as SHOULD with a path to MUST after tooling support is confirmed.

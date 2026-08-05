# Integration Plan: Home Office SEGAS into Engineering Standards

**Branch:** `Eng_HO_Segas_Integrate`  
**Source:** https://engineering.homeoffice.gov.uk/  
**Target repo:** `gds-dtx/Engineering_standards`  
**Date:** 2026-08-05

---

## 1. Executive Summary

The Home Office (HO) engineering site publishes **Principles**, **Standards (SEGAS-xxxxx)**, and **Patterns** — a mature, publicly-licensed body of engineering guidance aimed at HO DDaT teams but broadly applicable across UK Gov. This plan proposes integrating relevant SEGAS elements as a new **trusted source** and selectively enriching our existing standards (or creating new ones) where the HO material fills gaps or strengthens traceability.

The approach is **additive** — we reference HO SEGAS as evidence, not fork their content wholesale.

---

## 2. What the HO Engineering Site Contains

| Layer | Count | Description |
|-------|-------|-------------|
| **Principles** | ~12 | Behavioural guidelines (e.g. "Deploy little and often", "Keep it simple", "Proportionate security") |
| **Standards (SEGAS)** | ~20 | Mandatory/expected practices with requirement language (e.g. SEGAS-00005 IaC, SEGAS-00013 Developer Testing, SEGAS-00010 Encryption) |
| **Patterns** | ~12 | Recommended implementation approaches (e.g. Monitoring-as-Code, OpenTelemetry, Shift Left, Code Reviews) |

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
| SEGAS-00012 Low code workflow naming | No low-code guidance | **ENG-008**: Low-code/no-code governance |
| SEGAS-00015/16 API Design + Documentation (depth) | ARC-003 is high-level | **ARC-007**: API documentation standard (OpenAPI spec required) |
| HO Pattern: Observability by OpenTelemetry | OPS-006 mentions structured logging but not OTel | **OPS-008**: OpenTelemetry as observability standard |
| HO Pattern: Monitoring-as-Code | No MaC standard | **OPS-009**: Monitoring configuration as code |
| HO Pattern: Immutable artefacts | No build artefact standard | **ENG-009**: Immutable build artefacts |
| HO Pattern: Selecting deployment strategy | OPS-002 mentions frequency, not strategy | **OPS-010**: Documented deployment strategy |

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

### Phase 2: Strengthen Existing Standards (Weeks 1-2)

For each overlap identified in §3.1:
1. Add a row to the `## Source traceability` table citing the SEGAS URL
2. Review "What good looks like" against HO's requirements — add any HO-specific guidance that strengthens ours
3. Cross-reference the HO principle that underpins the standard (in Rationale)

### Phase 3: New Standards (Weeks 2-4)

Create the 6 new standards identified in §3.2, following the established format:
- Frontmatter (id, title, conformance, category, source, tags)
- Standard statement
- Rationale
- What good looks like / What bad looks like
- Enforcement table
- Quick reference (with examples)
- Source traceability (citing both HO SEGAS and any other Tier 1/2 sources)

Priority order:
1. **OPS-008** (OpenTelemetry) — high demand, clear HO pattern to draw from
2. **ARC-007** (API documentation) — strong HO content (SEGAS-00015/16)
3. **ENG-009** (Immutable artefacts) — clear CI/CD value
4. **OPS-009** (Monitoring-as-Code) — complements OPS-001
5. **OPS-010** (Deployment strategy) — complements OPS-002
6. **ENG-008** (Low-code governance) — niche but fills a gap

### Phase 4: Patterns Integration (Week 3-4)

Consider whether to introduce a `patterns/` directory alongside `standards/`:
- HO separates "standards" (MUST) from "patterns" (recommended approaches)
- Our repo currently only has standards with "COULD" for softer guidance
- **Decision point**: Either:
  - (A) Keep everything as standards with COULD conformance for pattern-equivalent content
  - (B) Introduce a `patterns/` concept to the repo (bigger structural change)
  
**Recommendation:** Option A for now — patterns become COULD-level standards. This avoids structural churn and keeps the consumption model simple.

### Phase 5: Index & Documentation Updates (Week 4)

1. Update `standards-index.yaml` with all new standards
2. Update module `standards-index.yaml` files
3. Rebuild the sources graph (`/rebuild-graph`)
4. Update `docs/sources-graph.md` with new HO SEGAS linkages
5. Run `/preflight` to validate

---

## 5. Governance Considerations

| Concern | Mitigation |
|---------|-----------|
| HO content changes independently | Pin URLs to specific versions/dates; review quarterly |
| Licence compatibility | HO site is OGL v3.0 — compatible with our repo licence |
| Duplication vs. reference | We reference and cite, not copy — our standards remain self-contained |
| HO-specific vs. cross-gov | Only integrate elements that are genuinely cross-government applicable |
| Maintenance burden | Each integrated source gets a `last_reviewed` date; stale = 6 months |

---

## 6. Success Criteria

- [ ] `engineering.homeoffice.gov.uk` registered as Tier 1 trusted source
- [ ] 9 existing standards enriched with HO SEGAS traceability
- [ ] 4+ new standards created from gap analysis
- [ ] Sources graph updated and rendering correctly
- [ ] All new standards pass `/preflight` validation
- [ ] No conformance level inflation (HO MUST ≠ automatic MUST in our context)

---

## 7. Risks & Open Questions

1. **Should we integrate HO principles as a separate "principles" layer?** Currently our repo is standards-only. Principles could live as a separate module or as rationale enrichment (recommendation: rationale enrichment for now).

2. **SEGAS numbering vs our numbering:** We use category-prefixed IDs (ENG-001), HO uses SEGAS-00001. No conflict, but the source traceability table should clearly reference SEGAS codes.

3. **Depth of content:** HO standards have 4-6 mandatory requirements each. Our format uses a single "Standard" statement + "What good looks like". Consider whether our format needs expanding — or whether the detail belongs in linked guidance pages.

4. **Low-code governance (ENG-008):** Relevance depends on whether DTx teams use low-code platforms. Park if not applicable.

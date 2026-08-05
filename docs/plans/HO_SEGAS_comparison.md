# Standards Comparison: DTx Engineering Standards vs Home Office SEGAS

**Date:** 2026-08-05  
**Branch:** `Eng_HO_Segas_Integrate`

---

## 1. At a Glance

| Dimension | DTx Engineering Standards | Home Office SEGAS |
|-----------|--------------------------|-------------------|
| **Structure** | Standards only (MUST/SHOULD/COULD) | Principles + Standards + Patterns (3-tier) |
| **Count** | 37 standards across 7 categories | ~12 principles, 19 standards, 12 patterns |
| **Numbering** | Category-prefix (ENG-001, SEC-003) | Sequential (SEGAS-00001–00020) |
| **Conformance model** | RFC 2119 (MUST/SHOULD/COULD) | MUST language in standards; principles and patterns are advisory |
| **Enforcement** | Automated, peer-review, periodic-audit, ways-of-working | Guild-based review; no enforcement taxonomy |
| **Source traceability** | Required — Tier 1/2 sources per standard | Not formalised — standards are self-standing |
| **Scope** | Cross-government (any UK Gov engineering team) | Home Office DDaT (published openly) |
| **Licence** | MIT | Open Government Licence v3.0 |
| **Tech stack coverage** | Core + language-specific modules (Python, Java, TypeScript) | Stack-agnostic (mentions Terraform, k8s in examples) |
| **Governance** | PR-based, automated validation, CI checks | GitHub PR-based, engineering leadership approval |
| **Tooling** | VS Code extension, MCP server, CI validation, scaffolding scripts | Static site (Eleventy/Nunjucks) |

---

## 2. Coverage by Domain

### 2.1 Engineering Practices

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| Open source by default | ENG-001 ✅ | — | HO has open-source licensing (SEGAS-00004) but no "default to open" standard |
| Version control | ENG-002 ✅ | — | HO assumes VCS but doesn't standardise it |
| CI and automated testing | ENG-003 ✅ | SEGAS-00013 ✅ | Strong overlap — HO adds TDD recommendation |
| Documentation (README, ADRs, runbooks) | ENG-004 ✅ | SEGAS-00003 ✅ | HO covers "minimal documentation set" |
| Technical debt tracked | ENG-005 ✅ | — | Gap in HO |
| Pair/mob programming | ENG-006 ✅ | — | Gap in HO |
| Code review turnaround (24h) | ENG-007 ✅ | Pattern: Code reviews | HO has a pattern but no SLA |
| Open source licensing | — | SEGAS-00004 ✅ | We cover "open source by default" (ENG-001) but not licensing specifics |
| Signing code commits | — | SEGAS-00009 ✅ | Gap in DTx |
| Low-code workflow naming | — | SEGAS-00012 ✅ | Gap in DTx |
| Writing standards/principles (meta) | — | SEGAS-00001, 00002 | Meta standards — not directly applicable |

### 2.2 Security

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| HTTPS everywhere | SEC-001 ✅ | — | Covered implicitly in HO encryption standard |
| Dependency vulnerability scanning | SEC-002 ✅ | SEGAS-00007 ✅ | Good overlap — HO is broader ("managing security of dependencies") |
| No secrets in source code | SEC-003 ✅ | SEGAS-00006 ✅ | Direct overlap |
| Input validation & output encoding | SEC-004 ✅ | — | Gap in HO |
| Authentication (OAuth2/OIDC) | SEC-005 ✅ | — | Gap in HO |
| Container image scanning | SEC-006 ✅ | — | Gap in HO |
| Annual penetration testing | SEC-007 ✅ | — | Gap in HO |
| API rate limiting | SEC-008 ✅ | — | Gap in HO |
| CORS configuration | SEC-009 ✅ | — | Gap in HO |
| Encrypting data at rest and in transit | — | SEGAS-00010 ✅ | DTx has SEC-001 (transport only); HO covers at-rest too |
| Threat modelling | — | Pattern ✅ | Gap in DTx |

### 2.3 Architecture

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| Cloud-first architecture | ARC-001 ✅ | — | Gap in HO |
| Twelve-factor app design | ARC-002 ✅ | — | Gap in HO |
| APIs: RESTful, versioned | ARC-003 ✅ | SEGAS-00015 ✅ | Overlap — HO goes deeper on API lifecycle |
| Architecture Decision Records | ARC-004 ✅ | — | Gap in HO |
| Resilience patterns | ARC-005 ✅ | — | Gap in HO |
| No single points of failure | ARC-006 ✅ | — | Gap in HO |
| API documentation | — | SEGAS-00016 ✅ | DTx has this implicitly in ARC-003 |

### 2.4 Operations / SRE

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| Monitor and alert on service health | OPS-001 ✅ | SEGAS-00011 ✅ | Direct overlap |
| Deployment frequency (weekly min) | OPS-002 ✅ | — | HO has "Deploy little and often" principle but no metric target |
| Incident management & post-mortems | OPS-003 ✅ | — | Gap in HO |
| Disaster recovery plan tested | OPS-004 ✅ | — | Gap in HO |
| Change failure rate (DORA) | OPS-005 ✅ | SEGAS-00018 ✅ | Overlap — HO frames it as "collect DORA metrics" broadly |
| Structured logging with correlation IDs | OPS-006 ✅ | — | HO has "Securing application logging" pattern (different angle) |
| Support model & on-call defined | OPS-007 ✅ | — | Gap in HO |
| Service reliability | — | SEGAS-00014 ✅ | DTx covers via ARC-005/006 but no dedicated reliability standard |
| Infrastructure as Code | — | SEGAS-00005 ✅ | DTx mentions IaC in context but no dedicated standard |
| OpenTelemetry | — | Pattern ✅ | Gap in DTx |
| Monitoring-as-Code | — | Pattern ✅ | Gap in DTx |
| Selecting deployment strategy | — | Pattern ✅ | Gap in DTx |
| Immutable artefacts | — | Pattern ✅ | Gap in DTx |

### 2.5 Data Governance

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| Data classified and labelled | DAT-001 ✅ | — | Gap in HO |
| Personal data retention policy | DAT-002 ✅ | — | Gap in HO |
| Backups tested with restore drill | DAT-003 ✅ | — | Gap in HO |
| Open data published | DAT-004 ✅ | — | Gap in HO |
| Audit trail for data changes | DAT-005 ✅ | — | Gap in HO |

### 2.6 Accessibility

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| WCAG 2.2 AA compliance | ACC-001 ✅ | SEGAS-00008 ✅ | Direct overlap |
| Progressive enhancement | ACC-002 ✅ | — | Gap in HO |
| Content written in plain English | ACC-003 ✅ | — | Gap in HO (their "Write effective documentation" pattern is adjacent) |

### 2.7 AI / Emerging Technology

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| AI code reviewed as any contribution | EMG-001 ✅ | — | Gap in HO |
| AI transparency statement | EMG-002 ✅ | — | Gap in HO |
| AI outputs validated | EMG-003 ✅ | — | Gap in HO |
| AI training data bias & IP checked | EMG-004 ✅ | — | Gap in HO |
| Use AI (general guidance) | — | SEGAS-00020 ✅ | HO has broad "Use AI" standard; DTx has 4 specific standards |

### 2.8 CI/CD & Deployment (detailed)

| Topic | DTx | HO SEGAS | Notes |
|-------|-----|----------|-------|
| CI pipeline on every PR | ENG-003 ✅ | SEGAS-00013 ✅ | Both mandate this |
| Infrastructure as Code (Terraform/k8s) | — | SEGAS-00005 ✅ | Gap in DTx — critical for deployment |
| Immutable artefacts | — | Pattern ✅ | Gap in DTx |
| Deployment strategy selection | — | Pattern ✅ | Gap in DTx (blue/green, canary, rolling) |
| DORA metrics (inc. deployment frequency) | OPS-002, OPS-005 ✅ | SEGAS-00018 ✅ | Overlap |
| Signing commits (supply chain) | — | SEGAS-00009 ✅ | Gap in DTx |
| Dependency security in pipeline | SEC-002 ✅ | SEGAS-00007 ✅ | Overlap |
| Container scanning in pipeline | SEC-006 ✅ | — | Gap in HO |

---

## 3. Thematic Gap Summary

### 3.1 Gaps in HO that DTx covers (30 standards)

| Theme | Count | Key gaps |
|-------|-------|----------|
| Security depth (OWASP-layer) | 7 | Input validation, auth, container scanning, pen testing, rate limiting, CORS, HTTPS |
| Data governance | 5 | Classification, GDPR retention, backups, open data, audit trails |
| Architecture | 5 | Cloud-first, 12-factor, ADRs, resilience patterns, redundancy |
| AI / Emerging tech | 4 | Review, transparency, validation, bias — all absent from HO |
| Operational maturity | 3 | Incident management, DR testing, support model |
| Engineering culture | 3 | Open-source-default, tech debt, pairing |
| Accessibility depth | 3 | Progressive enhancement, plain English, WCAG detail |

### 3.2 Gaps in DTx that HO covers (8 items)

| Theme | Count | Key gaps |
|-------|-------|----------|
| CI/CD & Deployment | 4 | IaC, immutable artefacts, deployment strategy, commit signing |
| Observability tooling | 2 | OpenTelemetry, Monitoring-as-Code |
| Security practice | 1 | Threat modelling |
| Other | 1 | Encryption at rest (we only mandate transport) |

---

## 4. What the Integrated Version Produces

### 4.1 Combined Coverage Matrix

Post-integration, the unified standards set delivers:

| Category | Current DTx | + From HO | Integrated total |
|----------|------------|-----------|-----------------|
| ENG (Engineering) | 7 | +2 (commit signing, IaC) | 9 |
| SEC (Security) | 9 | +2 (encryption at rest, threat modelling) | 11 |
| ARC (Architecture) | 6 | +1 (API documentation depth) | 7 |
| OPS (Operations) | 7 | +4 (OpenTelemetry, MaC, deployment strategy, service reliability) | 11 |
| DAT (Data) | 5 | 0 | 5 |
| ACC (Accessibility) | 3 | 0 | 3 |
| EMG (Emerging Tech) | 4 | 0 | 4 |
| **Total** | **41** | **+9** | **~46** |

*Note: Some HO items may merge into existing standards as enrichments rather than new entries, so final count is approximate.*

### 4.2 What the integration achieves

1. **Complete CI/CD pipeline coverage** — From commit (signing) → build (IaC, immutable artefacts) → test (existing) → deploy (strategy selection) → observe (OpenTelemetry, MaC) → respond (existing incident management). No stage left unstandardised.

2. **Defence-in-depth security** — Adds threat modelling (preventive) and encryption-at-rest (protective) to our existing detection and response standards. Full NCSC Secure by Design alignment.

3. **Observability as a first-class concern** — Moves from "monitor and alert" (outcome) to prescribing *how* (OpenTelemetry, MaC, structured logging). Teams get actionable implementation guidance.

4. **Cross-government credibility** — Citing HO SEGAS as a Tier 1 source demonstrates alignment across departments. Standards become harder to dismiss as "one team's opinion."

5. **Dual source traceability** — Every integrated standard traces to both central-gov sources (GDS, NCSC) and departmental-gov sources (HO SEGAS). Stronger evidence base for service assessments.

### 4.3 The integrated standard lifecycle (CI/CD focus)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    INTEGRATED DELIVERY PIPELINE STANDARDS                     │
├──────────┬──────────┬──────────┬──────────┬──────────┬──────────────────────┤
│  COMMIT  │  BUILD   │  TEST    │  DEPLOY  │ OBSERVE  │  RESPOND             │
├──────────┼──────────┼──────────┼──────────┼──────────┼──────────────────────┤
│ ENG-002  │ ENG-003  │ ENG-003  │ NEW:     │ OPS-001  │ OPS-003              │
│ Version  │ CI on    │ Auto     │ OPS-010  │ Monitor  │ Incident mgmt        │
│ control  │ every PR │ tests    │ Deploy   │ & alert  │                      │
│          │          │          │ strategy │          │                      │
│ NEW:     │ NEW:     │ SEC-002  │          │ OPS-006  │ OPS-004              │
│ ENG-010  │ ENG-009  │ Dep      │ OPS-002  │ Logging  │ DR tested            │
│ Signed   │ Immut.   │ scanning │ Weekly+  │          │                      │
│ commits  │ artefact │          │ deploys  │ NEW:     │ OPS-007              │
│          │          │ SEC-006  │          │ OPS-008  │ On-call              │
│ SEC-003  │ NEW:     │ Container│          │ OTel     │                      │
│ No       │ ENG-011  │ scanning │          │          │ OPS-005              │
│ secrets  │ IaC      │          │          │ NEW:     │ Change failure rate   │
│          │          │          │          │ OPS-009  │                      │
│          │          │          │          │ MaC      │                      │
└──────────┴──────────┴──────────┴──────────┴──────────┴──────────────────────┘
```

### 4.4 New standards introduced by integration

| New ID | Title | Source from HO | Conformance | Rationale |
|--------|-------|---------------|-------------|-----------|
| **ENG-009** | Immutable build artefacts | Pattern: Immutable artefacts | SHOULD | Prevents drift between tested and deployed code |
| **ENG-010** | Signed commits on protected branches | SEGAS-00009 | SHOULD | Supply-chain integrity, auditability |
| **ENG-011** | Infrastructure as Code | SEGAS-00005 | MUST | Reproducibility, auditability, DR capability |
| **SEC-010** | Encryption at rest for sensitive data | SEGAS-00010 | MUST | Data protection beyond transport layer |
| **SEC-011** | Threat modelling for new services | Pattern: Threat modelling | SHOULD | Proactive risk identification before build |
| **OPS-008** | OpenTelemetry as observability standard | Pattern: Observability by OTel | SHOULD | Vendor-neutral, correlated traces/metrics/logs |
| **OPS-009** | Monitoring configuration as code | Pattern: Monitoring-as-Code | SHOULD | Dashboards/alerts versioned alongside app code |
| **OPS-010** | Documented deployment strategy | Pattern: Selecting deployment strategy | MUST | Teams choose and document blue/green, canary, or rolling |
| **ARC-007** | API documented with OpenAPI spec | SEGAS-00016 | SHOULD | Machine-readable contracts, auto-generated docs |

---

## 5. Principles Layer Comparison

HO publishes principles as a separate tier. DTx embeds equivalent concepts in standard rationale sections:

| HO Principle | Where it lives in DTx |
|---|---|
| Automate to eliminate manual steps | ENG-003 rationale, ENG-011 (IaC) |
| Be collaborative | ENG-006 (pairing), ENG-007 (review SLA) |
| Continuously maintain and evolve | ENG-005 (tech debt) |
| Deploy little and often | OPS-002 (weekly minimum) |
| Design for success | ARC-005 (resilience), ARC-006 (no SPOF) |
| Design from evidence | ARC-004 (ADRs) |
| End to end product ownership | OPS-003, OPS-007 |
| Keep it simple | ARC-002 (12-factor) |
| Monitor and measure proactively | OPS-001, OPS-005, OPS-008 |
| Proportionate security | SEC standards preamble |

**Post-integration recommendation:** These principles don't become separate standards but are explicitly cited in the `## Rationale` section of relevant standards, strengthening the "why" without adding a new structural layer.

---

## 6. Summary Scorecard

| Metric | DTx alone | HO alone | Integrated |
|--------|-----------|----------|------------|
| Total standards/guidance items | 37 | 43 (principles+standards+patterns) | ~46 standards |
| CI/CD pipeline stages covered | 4/6 | 5/6 | **6/6** |
| OWASP Top 10 coverage | Strong | Weak | Strong |
| Data governance | Strong | None | Strong |
| Observability depth | Outcome-focused | Implementation-focused | **Both** |
| AI governance | 4 specific standards | 1 general standard | 4 specific + evidence from HO |
| Deployment mechanisms covered | CI + frequency target | IaC + artefacts + strategy | **Full lifecycle** |
| Source traceability | Formalised (Tier 1/2) | None | Formalised with HO as Tier 1 |
| Enforcement model | 4-type taxonomy | None | 4-type taxonomy |
| Tooling (validation, scaffolding) | VS Code ext, MCP, CI | Static site only | VS Code ext, MCP, CI |

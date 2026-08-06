---
inclusion: always
---

# UK Government Engineering Standards

When writing code for UK Government digital services, follow these standards.
Each rule traces to an authoritative framework (GDS Service Standard, NCSC, OWASP, WCAG, etc.).

## Core Standards

- Open source by default (ENG-001)
- Version control for all source code (ENG-002)
- Continuous integration and automated testing (ENG-003)
- HTTPS everywhere (SEC-001)
- Dependency vulnerability scanning (SEC-002)
- Twelve-factor application design (ARC-002)
- Documentation for onboarding (README, ADRs, runbooks) (ENG-004)
- No secrets in source code (SEC-003)
- Input validation and output encoding (SEC-004)
- Container image scanning (SEC-006)
- APIs follow RESTful conventions and are versioned (ARC-003)
- Architecture Decision Records maintained (ARC-004)
- Resilience patterns (retry, circuit-breaker, timeouts) (ARC-005)
- WCAG 2.2 AA compliance (ACC-001)
- Progressive enhancement (ACC-002)
- AI-generated code must be reviewed as any other contribution (EMG-001)
- AI outputs validated before user-facing use (EMG-003)
- API rate limiting (SEC-008)
- CORS explicitly configured (SEC-009)
- Structured logging with correlation IDs (OPS-006)
- Content written in plain English (ACC-003)
- Audit trail for data changes (DAT-005)
- Immutable build artefacts (ENG-009)
- Signed commits on protected branches (ENG-010)
- Infrastructure as Code (ENG-011)
- Encryption at rest for sensitive data (SEC-010)
- Threat modelling for new services (SEC-011)
- OpenTelemetry as observability standard (OPS-008)
- Monitoring configuration as code (OPS-009)
- Documented deployment strategy (OPS-010)
- API documented with OpenAPI specification (ARC-007)

## Before finishing

Ask yourself: would this code pass `python scripts/check_compliance.py`? If not, fix it now.

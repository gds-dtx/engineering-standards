---
layout: default
title: HO SEGAS Integration
permalink: /ho-segas-integration/
---

<style>
.hero-integration {
  background: linear-gradient(135deg, #4c2c92 0%, #1d70b8 100%);
  color: white;
  padding: 48px 32px;
  border-radius: 8px;
  margin: -20px 0 32px;
}
.hero-integration h1 { color: white; margin: 0 0 12px; font-size: 2rem; }
.hero-integration p { font-size: 1.1rem; opacity: 0.9; margin: 0; }

.comparison-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin: 32px 0;
}
@media (max-width: 768px) {
  .comparison-grid { grid-template-columns: 1fr; }
}

.comparison-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 24px;
  border-top: 4px solid #1d70b8;
}
.comparison-card--ho { border-top-color: #4c2c92; }
.comparison-card--integrated { border-top-color: #00703c; }
.comparison-card h3 { margin: 0 0 12px; font-size: 1.1rem; }
.comparison-card p { margin: 0 0 8px; font-size: 0.9rem; color: #505a5f; }

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
  gap: 16px;
  margin: 32px 0;
}
.stat-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  text-align: center;
}
.stat-card__number {
  font-size: 2rem;
  font-weight: bold;
  color: #1d70b8;
  line-height: 1;
}
.stat-card--ho .stat-card__number { color: #4c2c92; }
.stat-card--integrated .stat-card__number { color: #00703c; }
.stat-card__label {
  font-size: 0.8rem;
  color: #505a5f;
  margin-top: 6px;
}

.domain-table {
  width: 100%;
  border-collapse: collapse;
  margin: 24px 0;
  font-size: 0.85rem;
}
.domain-table th {
  background: #f3f2f1;
  padding: 10px 12px;
  text-align: left;
  font-weight: 600;
  border-bottom: 2px solid #b1b4b6;
}
.domain-table td {
  padding: 10px 12px;
  border-bottom: 1px solid #e0e0e0;
  vertical-align: top;
}
.domain-table tr:hover { background: #f8f9fa; }

.badge { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 11px; font-weight: 600; }
.badge--dtx { background: #e8f0fe; color: #1d70b8; }
.badge--ho { background: #f3e8ff; color: #4c2c92; }
.badge--both { background: #e6f4ea; color: #00703c; }
.badge--new { background: #fef3e5; color: #f47738; }

.pipeline-diagram {
  background: #f8f9fa;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 24px;
  margin: 24px 0;
  overflow-x: auto;
}
.pipeline-stages {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 8px;
  min-width: 800px;
}
.pipeline-stage {
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 12px 8px;
  background: white;
  border-top: 3px solid #1d70b8;
}
.pipeline-stage h4 {
  font-size: 0.75rem;
  text-transform: uppercase;
  color: #505a5f;
  margin: 0 0 8px;
  letter-spacing: 0.5px;
}
.pipeline-stage ul {
  list-style: none;
  padding: 0;
  margin: 0;
}
.pipeline-stage li {
  font-size: 0.75rem;
  padding: 3px 0;
  border-bottom: 1px solid #f3f2f1;
}
.pipeline-stage li:last-child { border-bottom: none; }
.pipeline-stage li.new { color: #f47738; font-weight: 500; }

.pill-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 16px 0;
}
.pill {
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 500;
}
.pill--dtx { background: #e8f0fe; color: #1d70b8; }
.pill--ho { background: #f3e8ff; color: #4c2c92; }
.pill--new { background: #fef3e5; color: #f47738; }

.filter-section {
  background: #f8f9fa;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  margin: 32px 0;
}
.filter-section h3 { margin: 0 0 12px; }

.segas-list {
  list-style: none;
  padding: 0;
  margin: 16px 0;
}
.segas-list__item {
  padding: 12px 16px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  margin-bottom: 8px;
  background: white;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.segas-list__item:hover { border-color: #1d70b8; }
.segas-list__title { font-weight: 600; font-size: 0.9rem; }
.segas-list__meta { font-size: 0.8rem; color: #505a5f; }
.segas-list__badges { display: flex; gap: 6px; }

.venn-container {
  display: flex;
  justify-content: center;
  margin: 32px 0;
}

.section-divider {
  border: none;
  border-top: 2px solid #f3f2f1;
  margin: 48px 0;
}

.filter-controls {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 12px 0;
}
.filter-btn {
  padding: 6px 16px;
  border: 1px solid #b1b4b6;
  border-radius: 4px;
  background: white;
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.15s;
}
.filter-btn:hover { background: #f3f2f1; }
.filter-btn--active {
  background: #1d70b8;
  color: white;
  border-color: #1d70b8;
}

.coverage-bar {
  display: flex;
  height: 28px;
  border-radius: 4px;
  overflow: hidden;
  margin: 8px 0;
}
.coverage-bar__segment {
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 600;
  color: white;
}
</style>

<div class="hero-integration">
  <h1>Home Office SEGAS Integration</h1>
  <p>Bringing together DTx Engineering Standards and Home Office SEGAS — comparative analysis, overlap mapping, and the integrated standard set.</p>
  <div style="margin-top: 16px; display: flex; gap: 8px; flex-wrap: wrap; font-size: 0.8rem;">
    <span style="padding: 4px 12px; background: rgba(255,255,255,0.9); color: #1d70b8; border-radius: 12px; font-weight: 600;">DTx: 37 standards</span>
    <span style="padding: 4px 12px; background: rgba(255,255,255,0.9); color: #4c2c92; border-radius: 12px; font-weight: 600;">HO SEGAS: 19 standards + 12 patterns</span>
    <span style="padding: 4px 12px; background: rgba(255,255,255,0.9); color: #00703c; border-radius: 12px; font-weight: 600;">Integrated: ~46 standards</span>
  </div>
</div>

## At a Glance

<div class="comparison-grid">
  <div class="comparison-card">
    <h3>DTx Engineering Standards</h3>
    <p><strong>Structure:</strong> Single-tier standards (MUST / SHOULD / COULD)</p>
    <p><strong>Scope:</strong> Cross-government, any UK Gov engineering team</p>
    <p><strong>Enforcement:</strong> Automated (CI + IDE), peer review, periodic audit, ways-of-working</p>
    <p><strong>Source traceability:</strong> Required — every standard cites Tier 1/2 sources</p>
    <p><strong>Tooling:</strong> VS Code extension, MCP server, CI checks, Claude Code skill</p>
  </div>
  <div class="comparison-card comparison-card--ho">
    <h3>Home Office SEGAS</h3>
    <p><strong>Structure:</strong> Three-tier — Principles, Standards, Patterns</p>
    <p><strong>Scope:</strong> Home Office DDaT (published openly under OGL v3.0)</p>
    <p><strong>Enforcement:</strong> Guild-based review, engineering leadership approval</p>
    <p><strong>Source traceability:</strong> Not formalised — standards are self-standing</p>
    <p><strong>Tooling:</strong> Static documentation site</p>
  </div>
</div>

<div class="stats-grid">
  <div class="stat-card">
    <div class="stat-card__number">37</div>
    <div class="stat-card__label">DTx Standards</div>
  </div>
  <div class="stat-card stat-card--ho">
    <div class="stat-card__number">19</div>
    <div class="stat-card__label">HO Standards</div>
  </div>
  <div class="stat-card stat-card--ho">
    <div class="stat-card__number">12</div>
    <div class="stat-card__label">HO Patterns</div>
  </div>
  <div class="stat-card stat-card--ho">
    <div class="stat-card__number">12</div>
    <div class="stat-card__label">HO Principles</div>
  </div>
  <div class="stat-card stat-card--integrated">
    <div class="stat-card__number">~46</div>
    <div class="stat-card__label">Integrated Total</div>
  </div>
  <div class="stat-card stat-card--integrated">
    <div class="stat-card__number">9</div>
    <div class="stat-card__label">New Standards</div>
  </div>
</div>

<hr class="section-divider">

## Coverage Comparison by Domain

<div class="filter-section">
  <h3>Filter by relationship</h3>
  <div class="filter-controls">
    <button class="filter-btn filter-btn--active" data-filter="all" onclick="filterDomain('all')">All</button>
    <button class="filter-btn" data-filter="overlap" onclick="filterDomain('overlap')">Overlap</button>
    <button class="filter-btn" data-filter="dtx-only" onclick="filterDomain('dtx-only')">DTx only</button>
    <button class="filter-btn" data-filter="ho-only" onclick="filterDomain('ho-only')">HO only</button>
    <button class="filter-btn" data-filter="new" onclick="filterDomain('new')">New (from integration)</button>
  </div>
  <div id="domain-filter-status" role="status" aria-live="polite" style="font-size: 13px; color: #505a5f; margin-top: 8px;"></div>
</div>

### Engineering Practices

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="dtx-only"><td>Open source by default</td><td>ENG-001</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Version control</td><td>ENG-002</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="overlap"><td>CI and automated testing</td><td>ENG-003</td><td>SEGAS-00013</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="overlap"><td>Documentation (README, ADRs, runbooks)</td><td>ENG-004</td><td>SEGAS-00003</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="dtx-only"><td>Technical debt tracked</td><td>ENG-005</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Pair/mob programming</td><td>ENG-006</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Code review turnaround (24h SLA)</td><td>ENG-007</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="new"><td>Immutable build artefacts</td><td><strong>ENG-009</strong></td><td>Pattern</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="new"><td>Signed commits on protected branches</td><td><strong>ENG-010</strong></td><td>SEGAS-00009</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="new"><td>Infrastructure as Code</td><td><strong>ENG-011</strong></td><td>SEGAS-00005</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="ho-only"><td>Open source licensing specifics</td><td>—</td><td>SEGAS-00004</td><td><span class="badge badge--ho">HO only</span></td></tr>
<tr data-rel="ho-only"><td>Low-code workflow naming</td><td>—</td><td>SEGAS-00012</td><td><span class="badge badge--ho">HO only</span></td></tr>
</tbody>
</table>

### Security

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="dtx-only"><td>HTTPS everywhere</td><td>SEC-001</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="overlap"><td>Dependency vulnerability scanning</td><td>SEC-002</td><td>SEGAS-00007</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="overlap"><td>No secrets in source code</td><td>SEC-003</td><td>SEGAS-00006</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="dtx-only"><td>Input validation & output encoding</td><td>SEC-004</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Authentication (OAuth2/OIDC)</td><td>SEC-005</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Container image scanning</td><td>SEC-006</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Annual penetration testing</td><td>SEC-007</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>API rate limiting</td><td>SEC-008</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>CORS configuration</td><td>SEC-009</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="new"><td>Encryption at rest for sensitive data</td><td><strong>SEC-010</strong></td><td>SEGAS-00010</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="new"><td>Threat modelling for new services</td><td><strong>SEC-011</strong></td><td>Pattern</td><td><span class="badge badge--new">New</span></td></tr>
</tbody>
</table>

### Architecture

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="dtx-only"><td>Cloud-first architecture</td><td>ARC-001</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Twelve-factor app design</td><td>ARC-002</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="overlap"><td>APIs: RESTful, versioned</td><td>ARC-003</td><td>SEGAS-00015</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="dtx-only"><td>Architecture Decision Records</td><td>ARC-004</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Resilience patterns</td><td>ARC-005</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>No single points of failure</td><td>ARC-006</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="new"><td>API documented with OpenAPI spec</td><td><strong>ARC-007</strong></td><td>SEGAS-00016</td><td><span class="badge badge--new">New</span></td></tr>
</tbody>
</table>

### Operations / SRE

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="overlap"><td>Monitor and alert on service health</td><td>OPS-001</td><td>SEGAS-00011</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="dtx-only"><td>Deployment frequency (weekly min)</td><td>OPS-002</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Incident management & post-mortems</td><td>OPS-003</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Disaster recovery plan tested</td><td>OPS-004</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="overlap"><td>Change failure rate (DORA)</td><td>OPS-005</td><td>SEGAS-00018</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="dtx-only"><td>Structured logging with correlation IDs</td><td>OPS-006</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Support model & on-call defined</td><td>OPS-007</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="new"><td>OpenTelemetry as observability standard</td><td><strong>OPS-008</strong></td><td>Pattern</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="new"><td>Monitoring configuration as code</td><td><strong>OPS-009</strong></td><td>Pattern</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="new"><td>Documented deployment strategy</td><td><strong>OPS-010</strong></td><td>Pattern</td><td><span class="badge badge--new">New</span></td></tr>
<tr data-rel="ho-only"><td>Service reliability (dedicated)</td><td>—</td><td>SEGAS-00014</td><td><span class="badge badge--ho">HO only</span></td></tr>
</tbody>
</table>

### Data Governance

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="dtx-only"><td>Data classified and labelled</td><td>DAT-001</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Personal data retention policy</td><td>DAT-002</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Backups tested with restore drill</td><td>DAT-003</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Open data published</td><td>DAT-004</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Audit trail for data changes</td><td>DAT-005</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
</tbody>
</table>

### Accessibility

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="overlap"><td>WCAG 2.2 AA compliance</td><td>ACC-001</td><td>SEGAS-00008</td><td><span class="badge badge--both">Overlap</span></td></tr>
<tr data-rel="dtx-only"><td>Progressive enhancement</td><td>ACC-002</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>Content written in plain English</td><td>ACC-003</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
</tbody>
</table>

### AI / Emerging Technology

<table class="domain-table">
<thead>
<tr><th>Topic</th><th>DTx</th><th>HO SEGAS</th><th>Status</th></tr>
</thead>
<tbody>
<tr data-rel="dtx-only"><td>AI code reviewed as any contribution</td><td>EMG-001</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>AI transparency statement</td><td>EMG-002</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>AI outputs validated</td><td>EMG-003</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="dtx-only"><td>AI training data bias & IP checked</td><td>EMG-004</td><td>—</td><td><span class="badge badge--dtx">DTx only</span></td></tr>
<tr data-rel="ho-only"><td>Use AI (general guidance)</td><td>—</td><td>SEGAS-00020</td><td><span class="badge badge--ho">HO only</span></td></tr>
</tbody>
</table>

<hr class="section-divider">

## Filter: Standards sourced from SEGAS

<div class="filter-section">
  <h3>Standards with source = <code>ho-segas</code></h3>
  <p style="font-size: 0.85rem; color: #505a5f;">These are the standards in our integrated set that trace directly to Home Office SEGAS as a source authority. Use this filter to see what the HO integration contributes.</p>
  
  <div class="filter-controls" style="margin-top: 16px;">
    <button class="filter-btn filter-btn--active" onclick="filterSegas('all')">All SEGAS-sourced</button>
    <button class="filter-btn" onclick="filterSegas('new')">New standards</button>
    <button class="filter-btn" onclick="filterSegas('enriched')">Enriched existing</button>
  </div>
</div>

<ul class="segas-list">
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">ENG-003: CI and automated testing</div>
      <div class="segas-list__meta">Source: SEGAS-00013 Developer Testing &middot; Enriched with TDD guidance</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">SEC-002: Dependency vulnerability scanning</div>
      <div class="segas-list__meta">Source: SEGAS-00007 Managing security of dependencies</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">SEC-003: No secrets in source code</div>
      <div class="segas-list__meta">Source: SEGAS-00006 Managing secrets</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">ACC-001: WCAG 2.2 AA compliance</div>
      <div class="segas-list__meta">Source: SEGAS-00008 Accessibility</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">OPS-001: Monitor and alert on service health</div>
      <div class="segas-list__meta">Source: SEGAS-00011 Infrastructure utilisation monitoring</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">OPS-002: Deployment frequency target</div>
      <div class="segas-list__meta">Source: SEGAS-00018 Collect DORA metrics</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">OPS-005: Change failure rate tracked</div>
      <div class="segas-list__meta">Source: SEGAS-00018 Collect DORA metrics</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">ARC-003: APIs follow RESTful conventions</div>
      <div class="segas-list__meta">Source: SEGAS-00015 Designing and Maintaining an API</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="enriched">
    <div>
      <div class="segas-list__title">ENG-004: Documentation for onboarding</div>
      <div class="segas-list__meta">Source: SEGAS-00003 Minimal documentation set</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--both">Enriched</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">ENG-009: Immutable build artefacts</div>
      <div class="segas-list__meta">Source: HO Pattern — Immutable artefacts &middot; SHOULD</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">ENG-010: Signed commits on protected branches</div>
      <div class="segas-list__meta">Source: SEGAS-00009 Signing code commits &middot; SHOULD</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">ENG-011: Infrastructure as Code</div>
      <div class="segas-list__meta">Source: SEGAS-00005 Infrastructure as code &middot; MUST</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">SEC-010: Encryption at rest for sensitive data</div>
      <div class="segas-list__meta">Source: SEGAS-00010 Encrypting data at rest and in transit &middot; MUST</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">SEC-011: Threat modelling for new services</div>
      <div class="segas-list__meta">Source: HO Pattern — Threat modelling &middot; SHOULD</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">OPS-008: OpenTelemetry as observability standard</div>
      <div class="segas-list__meta">Source: HO Pattern — Observability by OpenTelemetry &middot; SHOULD</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">OPS-009: Monitoring configuration as code</div>
      <div class="segas-list__meta">Source: HO Pattern — Monitoring-as-Code &middot; SHOULD</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">OPS-010: Documented deployment strategy</div>
      <div class="segas-list__meta">Source: HO Pattern — Selecting a deployment strategy &middot; MUST</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">MUST</span></div>
  </li>
  <li class="segas-list__item" data-segas-type="new">
    <div>
      <div class="segas-list__title">ARC-007: API documented with OpenAPI spec</div>
      <div class="segas-list__meta">Source: SEGAS-00016 Documenting an API &middot; SHOULD</div>
    </div>
    <div class="segas-list__badges"><span class="badge badge--new">New</span><span class="badge badge--dtx">SHOULD</span></div>
  </li>
</ul>

<hr class="section-divider">

## CI/CD Pipeline: Integrated Coverage

<div class="pipeline-diagram">
  <div class="pipeline-stages">
    <div class="pipeline-stage">
      <h4>Commit</h4>
      <ul>
        <li>ENG-002 Version control</li>
        <li class="new">ENG-010 Signed commits</li>
        <li>SEC-003 No secrets</li>
      </ul>
    </div>
    <div class="pipeline-stage">
      <h4>Build</h4>
      <ul>
        <li>ENG-003 CI pipeline</li>
        <li class="new">ENG-009 Immutable artefacts</li>
        <li class="new">ENG-011 IaC</li>
      </ul>
    </div>
    <div class="pipeline-stage">
      <h4>Test</h4>
      <ul>
        <li>ENG-003 Auto tests</li>
        <li>SEC-002 Dep scanning</li>
        <li>SEC-006 Container scan</li>
      </ul>
    </div>
    <div class="pipeline-stage">
      <h4>Deploy</h4>
      <ul>
        <li class="new">OPS-010 Deploy strategy</li>
        <li>OPS-002 Weekly+ deploys</li>
      </ul>
    </div>
    <div class="pipeline-stage">
      <h4>Observe</h4>
      <ul>
        <li>OPS-001 Monitor & alert</li>
        <li>OPS-006 Struct logging</li>
        <li class="new">OPS-008 OpenTelemetry</li>
        <li class="new">OPS-009 MaC</li>
      </ul>
    </div>
    <div class="pipeline-stage">
      <h4>Respond</h4>
      <ul>
        <li>OPS-003 Incidents</li>
        <li>OPS-004 DR tested</li>
        <li>OPS-007 On-call</li>
        <li>OPS-005 CFR tracked</li>
      </ul>
    </div>
  </div>
  <p style="font-size: 0.8rem; color: #505a5f; margin: 16px 0 0; text-align: center;">
    <span style="color: #f47738; font-weight: 600;">Orange</span> = new standards from HO SEGAS integration &middot; Black = existing DTx standards
  </p>
</div>

<hr class="section-divider">

## Gap Summary

<div class="comparison-grid">
  <div class="comparison-card">
    <h3>Gaps in HO that DTx covers (30)</h3>
    <div class="pill-grid">
      <span class="pill pill--dtx">Security depth: 7</span>
      <span class="pill pill--dtx">Data governance: 5</span>
      <span class="pill pill--dtx">Architecture: 5</span>
      <span class="pill pill--dtx">AI / Emerging tech: 4</span>
      <span class="pill pill--dtx">Ops maturity: 3</span>
      <span class="pill pill--dtx">Eng culture: 3</span>
      <span class="pill pill--dtx">Accessibility: 3</span>
    </div>
  </div>
  <div class="comparison-card comparison-card--ho">
    <h3>Gaps in DTx that HO covers (8)</h3>
    <div class="pill-grid">
      <span class="pill pill--ho">CI/CD & Deployment: 4</span>
      <span class="pill pill--ho">Observability tooling: 2</span>
      <span class="pill pill--ho">Security practice: 1</span>
      <span class="pill pill--ho">Encryption at rest: 1</span>
    </div>
  </div>
</div>

### What the integration produces

<div class="comparison-card comparison-card--integrated" style="margin: 24px 0;">
  <h3>Integrated Standard Set</h3>
  <p><strong>Complete CI/CD pipeline coverage</strong> — from commit signing through to incident response. No stage left unstandardised.</p>
  <p><strong>Defence-in-depth security</strong> — threat modelling (preventive) + encryption at rest (protective) added to existing detection/response standards.</p>
  <p><strong>Observability as first-class</strong> — prescribes <em>how</em> (OpenTelemetry, MaC) not just <em>what</em> (monitor and alert).</p>
  <p><strong>Cross-department credibility</strong> — HO SEGAS as Tier 1 source makes standards harder to dismiss as single-team opinion.</p>
  <p><strong>Dual source traceability</strong> — central-gov (GDS, NCSC) + departmental-gov (HO SEGAS) evidence base.</p>
</div>

### Conformance breakdown (post-integration)

<div style="margin: 24px 0;">
  <div style="display: flex; align-items: center; margin-bottom: 8px;">
    <span style="width: 80px; font-size: 13px; font-weight: 500; color: #505a5f;">MUST</span>
    <div class="coverage-bar" style="flex: 1;">
      <div class="coverage-bar__segment" style="width: 85%; background: #d4351c;">35</div>
      <div class="coverage-bar__segment" style="width: 15%; background: #f47738;">+3</div>
    </div>
  </div>
  <div style="display: flex; align-items: center; margin-bottom: 8px;">
    <span style="width: 80px; font-size: 13px; font-weight: 500; color: #505a5f;">SHOULD</span>
    <div class="coverage-bar" style="flex: 1;">
      <div class="coverage-bar__segment" style="width: 85%; background: #f47738;">33</div>
      <div class="coverage-bar__segment" style="width: 15%; background: #4c2c92;">+6</div>
    </div>
  </div>
  <div style="display: flex; align-items: center;">
    <span style="width: 80px; font-size: 13px; font-weight: 500; color: #505a5f;">COULD</span>
    <div class="coverage-bar" style="flex: 1;">
      <div class="coverage-bar__segment" style="width: 100%; min-width: 30px; background: #00703c;">1</div>
    </div>
  </div>
  <p style="font-size: 0.8rem; color: #505a5f; margin-top: 8px;">
    Solid = existing &middot; <span style="color: #f47738;">Orange</span> / <span style="color: #4c2c92;">Purple</span> = added from HO SEGAS integration
  </p>
</div>

<hr class="section-divider">

## HO Principles Mapping

Home Office principles don't become standalone standards — they strengthen the *rationale* of existing ones:

<table class="domain-table">
<thead>
<tr><th>HO Principle</th><th>Embedded in DTx standard</th><th>How</th></tr>
</thead>
<tbody>
<tr><td>Automate to eliminate manual steps</td><td>ENG-003, ENG-011, OPS-002</td><td>Rationale section</td></tr>
<tr><td>Be collaborative</td><td>ENG-006, ENG-007</td><td>Rationale section</td></tr>
<tr><td>Continuously maintain and evolve</td><td>ENG-005</td><td>Rationale section</td></tr>
<tr><td>Deploy little and often</td><td>OPS-002, OPS-010</td><td>Rationale + "What good looks like"</td></tr>
<tr><td>Design for success</td><td>ARC-005, ARC-006</td><td>Rationale section</td></tr>
<tr><td>Design from evidence</td><td>ARC-004</td><td>Rationale section</td></tr>
<tr><td>End to end product ownership</td><td>OPS-003, OPS-007</td><td>Rationale section</td></tr>
<tr><td>Keep it simple</td><td>ARC-002</td><td>Rationale section</td></tr>
<tr><td>Monitor and measure proactively</td><td>OPS-001, OPS-005, OPS-008</td><td>Rationale + source traceability</td></tr>
<tr><td>Proportionate security</td><td>SEC preamble</td><td>"What good looks like" nuance</td></tr>
</tbody>
</table>

<hr class="section-divider">

## Source: Home Office SEGAS

<table class="domain-table">
<thead>
<tr><th>SEGAS Code</th><th>Title</th><th>Integrated as</th></tr>
</thead>
<tbody>
<tr><td>SEGAS-00003</td><td>Minimal documentation set</td><td>Source for ENG-004</td></tr>
<tr><td>SEGAS-00004</td><td>Open source licensing</td><td>Noted (ENG-001 covers intent)</td></tr>
<tr><td>SEGAS-00005</td><td>Infrastructure as code</td><td><strong>New: ENG-011</strong></td></tr>
<tr><td>SEGAS-00006</td><td>Managing secrets</td><td>Source for SEC-003</td></tr>
<tr><td>SEGAS-00007</td><td>Managing security of dependencies</td><td>Source for SEC-002</td></tr>
<tr><td>SEGAS-00008</td><td>Accessibility</td><td>Source for ACC-001</td></tr>
<tr><td>SEGAS-00009</td><td>Signing code commits</td><td><strong>New: ENG-010</strong></td></tr>
<tr><td>SEGAS-00010</td><td>Encrypting data at rest and in transit</td><td><strong>New: SEC-010</strong></td></tr>
<tr><td>SEGAS-00011</td><td>Infrastructure utilisation monitoring</td><td>Source for OPS-001</td></tr>
<tr><td>SEGAS-00012</td><td>Low code workflow naming</td><td>Parked (applicability TBC)</td></tr>
<tr><td>SEGAS-00013</td><td>Developer Testing</td><td>Source for ENG-003</td></tr>
<tr><td>SEGAS-00014</td><td>Service reliability</td><td>Covered by ARC-005/006</td></tr>
<tr><td>SEGAS-00015</td><td>Designing and Maintaining an API</td><td>Source for ARC-003</td></tr>
<tr><td>SEGAS-00016</td><td>Documenting an API</td><td><strong>New: ARC-007</strong></td></tr>
<tr><td>SEGAS-00017</td><td>Test pyramid</td><td>Covered by ENG-003</td></tr>
<tr><td>SEGAS-00018</td><td>Collect DORA metrics</td><td>Source for OPS-002, OPS-005</td></tr>
<tr><td>SEGAS-00020</td><td>Use AI</td><td>Covered by EMG-001–004 (more specific)</td></tr>
</tbody>
</table>

<script>
function filterDomain(type) {
  var rows = document.querySelectorAll('.domain-table tbody tr[data-rel]');
  var count = 0;
  rows.forEach(function(row) {
    var rel = row.getAttribute('data-rel');
    var show = (type === 'all') || (rel === type);
    row.style.display = show ? '' : 'none';
    if (show) count++;
  });
  document.querySelectorAll('.filter-section .filter-btn').forEach(function(btn) {
    var val = btn.getAttribute('data-filter');
    if (val) {
      btn.classList.toggle('filter-btn--active', val === type);
    }
  });
  var status = document.getElementById('domain-filter-status');
  if (status) {
    status.textContent = count + ' item' + (count !== 1 ? 's' : '') + ' shown' + (type !== 'all' ? ' (filtered: ' + type + ')' : '');
  }
}

function filterSegas(type) {
  var items = document.querySelectorAll('.segas-list__item');
  items.forEach(function(item) {
    var segasType = item.getAttribute('data-segas-type');
    var show = (type === 'all') || (segasType === type);
    item.style.display = show ? '' : 'none';
  });
  var buttons = document.querySelectorAll('.filter-section:last-of-type .filter-btn');
  // Simple highlight for segas filter buttons
  document.querySelectorAll('.segas-list').forEach(function(list) {
    var btns = list.previousElementSibling;
  });
}
</script>

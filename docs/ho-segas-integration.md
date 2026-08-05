---
layout: default
title: HO SEGAS Integration
permalink: /ho-segas-integration/
---

<style>
/* ─── Hero ───────────────────────────────────────────────── */
.hero-integration {
  background: linear-gradient(135deg, #4c2c92 0%, #1d70b8 50%, #00703c 100%);
  color: white;
  padding: 56px 32px;
  border-radius: 12px;
  margin: -20px 0 40px;
  position: relative;
  overflow: hidden;
}
.hero-integration::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -20%;
  width: 500px;
  height: 500px;
  background: radial-gradient(circle, rgba(255,255,255,0.08) 0%, transparent 70%);
  border-radius: 50%;
}
.hero-integration h1 { color: white; margin: 0 0 12px; font-size: 2.2rem; position: relative; }
.hero-integration p { font-size: 1.1rem; opacity: 0.92; margin: 0; max-width: 600px; position: relative; }

/* ─── Donut Charts ───────────────────────────────────────── */
.donut-row {
  display: flex;
  justify-content: center;
  gap: 48px;
  flex-wrap: wrap;
  margin: 48px 0;
}
.donut-item {
  text-align: center;
  position: relative;
}
.donut-item svg {
  transform: rotate(-90deg);
}
.donut-label {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-size: 1.8rem;
  font-weight: 700;
}
.donut-label--dtx { color: #1d70b8; }
.donut-label--ho { color: #4c2c92; }
.donut-label--int { color: #00703c; }
.donut-title {
  margin-top: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  color: #505a5f;
}

/* ─── Venn Diagram ───────────────────────────────────────── */
.venn-wrap {
  display: flex;
  justify-content: center;
  margin: 48px 0 32px;
}
.venn-svg text { font-family: -apple-system, BlinkMacSystemFont, sans-serif; }

/* ─── Domain Bars ────────────────────────────────────────── */
.domain-bars {
  margin: 32px 0;
}
.domain-bar-row {
  display: flex;
  align-items: center;
  margin-bottom: 14px;
}
.domain-bar-label {
  width: 130px;
  font-size: 0.82rem;
  font-weight: 600;
  color: #3d4648;
  flex-shrink: 0;
}
.domain-bar-track {
  flex: 1;
  height: 32px;
  background: #f3f2f1;
  border-radius: 6px;
  display: flex;
  overflow: hidden;
  position: relative;
}
.domain-bar-seg {
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 700;
  color: white;
  transition: width 0.6s ease;
}
.domain-bar-seg--dtx { background: #1d70b8; }
.domain-bar-seg--overlap { background: #00703c; }
.domain-bar-seg--ho { background: #4c2c92; }
.domain-bar-seg--new { background: #f47738; }
.domain-bar-legend {
  display: flex;
  gap: 16px;
  justify-content: center;
  margin-top: 16px;
  font-size: 0.8rem;
}
.domain-bar-legend span::before {
  content: '';
  display: inline-block;
  width: 12px;
  height: 12px;
  border-radius: 3px;
  margin-right: 4px;
  vertical-align: middle;
}
.legend--dtx::before { background: #1d70b8; }
.legend--overlap::before { background: #00703c; }
.legend--ho::before { background: #4c2c92; }
.legend--new::before { background: #f47738; }

/* ─── Pipeline Visual ────────────────────────────────────── */
.pipeline-visual {
  margin: 48px 0;
  padding: 32px 24px;
  background: linear-gradient(180deg, #f8f9fa 0%, #fff 100%);
  border: 1px solid #e0e0e0;
  border-radius: 12px;
}
.pipeline-flow {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 4px;
  position: relative;
}
@media (max-width: 900px) {
  .pipeline-flow { grid-template-columns: repeat(3, 1fr); gap: 8px; }
}
.pipeline-node {
  background: white;
  border: 2px solid #e0e0e0;
  border-radius: 10px;
  padding: 16px 10px;
  text-align: center;
  position: relative;
  transition: transform 0.2s, box-shadow 0.2s;
}
.pipeline-node:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 20px rgba(0,0,0,0.08);
}
.pipeline-node__icon {
  font-size: 1.8rem;
  margin-bottom: 6px;
}
.pipeline-node__title {
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #505a5f;
  margin-bottom: 10px;
}
.pipeline-node__items {
  list-style: none;
  padding: 0;
  margin: 0;
}
.pipeline-node__items li {
  font-size: 0.7rem;
  padding: 4px 6px;
  margin: 3px 0;
  border-radius: 4px;
  background: #f3f2f1;
  color: #3d4648;
}
.pipeline-node__items li.is-new {
  background: #fef3e5;
  color: #b45309;
  font-weight: 600;
  border: 1px solid #f4773833;
}
.pipeline-arrow {
  position: absolute;
  top: 50%;
  right: -6px;
  transform: translateY(-50%);
  color: #b1b4b6;
  font-size: 1.2rem;
}

/* ─── Radar / Spider Chart ───────────────────────────────── */
.radar-wrap {
  display: flex;
  justify-content: center;
  margin: 48px 0;
}

/* ─── Impact Cards ───────────────────────────────────────── */
.impact-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
  margin: 32px 0;
}
.impact-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 10px;
  padding: 24px;
  position: relative;
  overflow: hidden;
}
.impact-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
}
.impact-card--pipeline::before { background: linear-gradient(90deg, #1d70b8, #00703c); }
.impact-card--security::before { background: linear-gradient(90deg, #d4351c, #f47738); }
.impact-card--observe::before { background: linear-gradient(90deg, #4c2c92, #1d70b8); }
.impact-card--credibility::before { background: linear-gradient(90deg, #00703c, #1d70b8); }
.impact-card__icon { font-size: 2rem; margin-bottom: 8px; }
.impact-card h4 { margin: 0 0 8px; font-size: 1rem; }
.impact-card p { margin: 0; font-size: 0.85rem; color: #505a5f; line-height: 1.5; }

/* ─── SEGAS Source List ──────────────────────────────────── */
.segas-filter-bar {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 16px 0 24px;
}
.segas-filter-btn {
  padding: 8px 18px;
  border: 2px solid #b1b4b6;
  border-radius: 24px;
  background: white;
  cursor: pointer;
  font-size: 0.82rem;
  font-weight: 500;
  transition: all 0.2s;
}
.segas-filter-btn:hover { border-color: #1d70b8; color: #1d70b8; }
.segas-filter-btn--active { background: #1d70b8; color: white; border-color: #1d70b8; }

.segas-card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 14px;
  margin: 16px 0;
}
.segas-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 16px 20px;
  display: flex;
  align-items: center;
  gap: 14px;
  transition: border-color 0.2s, box-shadow 0.2s;
}
.segas-card:hover { border-color: #1d70b8; box-shadow: 0 2px 8px rgba(0,0,0,0.05); }
.segas-card__icon {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
}
.segas-card__icon--new { background: #fef3e5; }
.segas-card__icon--enriched { background: #e6f4ea; }
.segas-card__body { flex: 1; min-width: 0; }
.segas-card__title { font-size: 0.85rem; font-weight: 600; color: #1d1d1d; margin: 0 0 3px; }
.segas-card__sub { font-size: 0.75rem; color: #505a5f; margin: 0; }
.segas-card__badge {
  padding: 3px 10px;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: 600;
  flex-shrink: 0;
}
.segas-card__badge--must { background: #fce4e4; color: #d4351c; }
.segas-card__badge--should { background: #fef3e5; color: #f47738; }

/* ─── Section styling ────────────────────────────────────── */
.section-heading {
  margin: 56px 0 8px;
  padding-bottom: 12px;
  border-bottom: 3px solid #1d70b8;
  display: inline-block;
}
.section-heading--ho { border-color: #4c2c92; }
.section-heading--int { border-color: #00703c; }
.section-sub { color: #505a5f; font-size: 0.9rem; margin: 0 0 24px; max-width: 640px; }

/* ─── Conformance Gauge ──────────────────────────────────── */
.gauge-row {
  display: flex;
  gap: 32px;
  justify-content: center;
  flex-wrap: wrap;
  margin: 32px 0;
}
.gauge-item { text-align: center; }
.gauge-item svg { display: block; margin: 0 auto; }
.gauge-item__label { font-size: 0.8rem; font-weight: 600; margin-top: 6px; color: #505a5f; }
.gauge-item__value { font-size: 0.75rem; color: #3d4648; margin-top: 2px; }
</style>

<!-- ═══════════════════ HERO ═══════════════════ -->
<div class="hero-integration">
  <h1>Home Office SEGAS Integration</h1>
  <p>Mapping, comparing, and unifying two UK Government engineering standard sets into a single comprehensive framework.</p>
</div>

<!-- ═══════════════════ DONUT STATS ═══════════════════ -->
<div class="donut-row">
  <div class="donut-item">
    <svg width="130" height="130" viewBox="0 0 130 130">
      <circle cx="65" cy="65" r="52" fill="none" stroke="#e0e0e0" stroke-width="14"/>
      <circle cx="65" cy="65" r="52" fill="none" stroke="#1d70b8" stroke-width="14"
              stroke-dasharray="327" stroke-dashoffset="0" stroke-linecap="round"/>
    </svg>
    <span class="donut-label donut-label--dtx">37</span>
    <div class="donut-title">DTx Standards</div>
  </div>
  <div class="donut-item">
    <svg width="130" height="130" viewBox="0 0 130 130">
      <circle cx="65" cy="65" r="52" fill="none" stroke="#e0e0e0" stroke-width="14"/>
      <circle cx="65" cy="65" r="52" fill="none" stroke="#4c2c92" stroke-width="14"
              stroke-dasharray="327" stroke-dashoffset="163" stroke-linecap="round"/>
    </svg>
    <span class="donut-label donut-label--ho">43</span>
    <div class="donut-title">HO Items<br><span style="font-weight:400;font-size:0.75rem;">(19 stds + 12 patterns + 12 principles)</span></div>
  </div>
  <div class="donut-item">
    <svg width="130" height="130" viewBox="0 0 130 130">
      <circle cx="65" cy="65" r="52" fill="none" stroke="#e0e0e0" stroke-width="14"/>
      <circle cx="65" cy="65" r="52" fill="none" stroke="#00703c" stroke-width="14"
              stroke-dasharray="327" stroke-dashoffset="20" stroke-linecap="round"/>
    </svg>
    <span class="donut-label donut-label--int">46</span>
    <div class="donut-title">Integrated Standards</div>
  </div>
</div>

<!-- ═══════════════════ VENN DIAGRAM ═══════════════════ -->
<h2 class="section-heading">Overlap & Uniqueness</h2>
<p class="section-sub">How the two standard sets relate — unique coverage on each side, with a strong overlap core in the centre.</p>

<div class="venn-wrap">
  <svg class="venn-svg" width="520" height="300" viewBox="0 0 520 300">
    <!-- DTx circle -->
    <circle cx="195" cy="150" r="130" fill="#1d70b8" fill-opacity="0.15" stroke="#1d70b8" stroke-width="2.5"/>
    <!-- HO circle -->
    <circle cx="325" cy="150" r="110" fill="#4c2c92" fill-opacity="0.12" stroke="#4c2c92" stroke-width="2.5"/>
    <!-- Labels -->
    <text x="120" y="80" font-size="13" font-weight="700" fill="#1d70b8">DTx Only</text>
    <text x="120" y="100" font-size="11" fill="#505a5f">30 standards</text>
    <text x="105" y="130" font-size="10" fill="#3d4648">Security depth (7)</text>
    <text x="105" y="148" font-size="10" fill="#3d4648">Data governance (5)</text>
    <text x="105" y="166" font-size="10" fill="#3d4648">Architecture (5)</text>
    <text x="105" y="184" font-size="10" fill="#3d4648">AI / Emerging (4)</text>
    <text x="105" y="202" font-size="10" fill="#3d4648">Ops maturity (3)</text>
    <text x="105" y="220" font-size="10" fill="#3d4648">Eng culture (3)</text>
    <text x="105" y="238" font-size="10" fill="#3d4648">Accessibility (3)</text>
    <!-- Overlap -->
    <text x="225" y="135" font-size="13" font-weight="700" fill="#00703c">Overlap</text>
    <text x="230" y="155" font-size="11" fill="#505a5f">7 direct</text>
    <text x="225" y="175" font-size="10" fill="#3d4648">CI / Testing</text>
    <text x="225" y="193" font-size="10" fill="#3d4648">Secrets mgmt</text>
    <text x="225" y="211" font-size="10" fill="#3d4648">DORA metrics</text>
    <text x="225" y="229" font-size="10" fill="#3d4648">APIs / A11y</text>
    <!-- HO only -->
    <text x="370" y="100" font-size="13" font-weight="700" fill="#4c2c92">HO Only</text>
    <text x="370" y="120" font-size="11" fill="#505a5f">8 items</text>
    <text x="360" y="148" font-size="10" fill="#3d4648">CI/CD pipeline (4)</text>
    <text x="360" y="166" font-size="10" fill="#3d4648">Observability (2)</text>
    <text x="360" y="184" font-size="10" fill="#3d4648">Threat modelling</text>
    <text x="360" y="202" font-size="10" fill="#3d4648">Encryption at rest</text>
  </svg>
</div>

<!-- ═══════════════════ DOMAIN BARS ═══════════════════ -->
<h2 class="section-heading section-heading--ho">Coverage by Domain</h2>
<p class="section-sub">Horizontal stacked bars show how each domain's standards break down between the two sources.</p>

<div class="domain-bars">
  <div class="domain-bar-row">
    <span class="domain-bar-label">Engineering</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:47%">5</div>
      <div class="domain-bar-seg domain-bar-seg--overlap" style="width:13%">2</div>
      <div class="domain-bar-seg domain-bar-seg--new" style="width:20%">3</div>
      <div class="domain-bar-seg domain-bar-seg--ho" style="width:13%">2</div>
    </div>
  </div>
  <div class="domain-bar-row">
    <span class="domain-bar-label">Security</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:58%">7</div>
      <div class="domain-bar-seg domain-bar-seg--overlap" style="width:17%">2</div>
      <div class="domain-bar-seg domain-bar-seg--new" style="width:17%">2</div>
    </div>
  </div>
  <div class="domain-bar-row">
    <span class="domain-bar-label">Architecture</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:71%">5</div>
      <div class="domain-bar-seg domain-bar-seg--overlap" style="width:14%">1</div>
      <div class="domain-bar-seg domain-bar-seg--new" style="width:14%">1</div>
    </div>
  </div>
  <div class="domain-bar-row">
    <span class="domain-bar-label">Operations</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:38%">5</div>
      <div class="domain-bar-seg domain-bar-seg--overlap" style="width:15%">2</div>
      <div class="domain-bar-seg domain-bar-seg--new" style="width:31%">4</div>
      <div class="domain-bar-seg domain-bar-seg--ho" style="width:8%">1</div>
    </div>
  </div>
  <div class="domain-bar-row">
    <span class="domain-bar-label">Data</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:100%">5</div>
    </div>
  </div>
  <div class="domain-bar-row">
    <span class="domain-bar-label">Accessibility</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:67%">2</div>
      <div class="domain-bar-seg domain-bar-seg--overlap" style="width:33%">1</div>
    </div>
  </div>
  <div class="domain-bar-row">
    <span class="domain-bar-label">AI / Emerging</span>
    <div class="domain-bar-track">
      <div class="domain-bar-seg domain-bar-seg--dtx" style="width:80%">4</div>
      <div class="domain-bar-seg domain-bar-seg--ho" style="width:20%">1</div>
    </div>
  </div>
  <div class="domain-bar-legend">
    <span class="legend--dtx">DTx only</span>
    <span class="legend--overlap">Overlap</span>
    <span class="legend--new">New (from HO)</span>
    <span class="legend--ho">HO only (not integrated)</span>
  </div>
</div>

<!-- ═══════════════════ PIPELINE ═══════════════════ -->
<h2 class="section-heading section-heading--int">CI/CD Pipeline Coverage</h2>
<p class="section-sub">The integrated set covers every stage of the delivery pipeline. Orange items are new standards sourced from HO SEGAS.</p>

<div class="pipeline-visual">
  <div class="pipeline-flow">
    <div class="pipeline-node">
      <div class="pipeline-node__icon">📝</div>
      <div class="pipeline-node__title">Commit</div>
      <ul class="pipeline-node__items">
        <li>ENG-002 Version ctrl</li>
        <li class="is-new">ENG-010 Signed commits</li>
        <li>SEC-003 No secrets</li>
      </ul>
      <span class="pipeline-arrow">→</span>
    </div>
    <div class="pipeline-node">
      <div class="pipeline-node__icon">🔨</div>
      <div class="pipeline-node__title">Build</div>
      <ul class="pipeline-node__items">
        <li>ENG-003 CI pipeline</li>
        <li class="is-new">ENG-009 Immutable artefacts</li>
        <li class="is-new">ENG-011 IaC</li>
      </ul>
      <span class="pipeline-arrow">→</span>
    </div>
    <div class="pipeline-node">
      <div class="pipeline-node__icon">🧪</div>
      <div class="pipeline-node__title">Test</div>
      <ul class="pipeline-node__items">
        <li>ENG-003 Auto tests</li>
        <li>SEC-002 Dep scanning</li>
        <li>SEC-006 Container scan</li>
      </ul>
      <span class="pipeline-arrow">→</span>
    </div>
    <div class="pipeline-node">
      <div class="pipeline-node__icon">🚀</div>
      <div class="pipeline-node__title">Deploy</div>
      <ul class="pipeline-node__items">
        <li class="is-new">OPS-010 Strategy</li>
        <li>OPS-002 Weekly+ deploys</li>
      </ul>
      <span class="pipeline-arrow">→</span>
    </div>
    <div class="pipeline-node">
      <div class="pipeline-node__icon">👁️</div>
      <div class="pipeline-node__title">Observe</div>
      <ul class="pipeline-node__items">
        <li>OPS-001 Monitor & alert</li>
        <li>OPS-006 Struct logging</li>
        <li class="is-new">OPS-008 OpenTelemetry</li>
        <li class="is-new">OPS-009 MaC</li>
      </ul>
      <span class="pipeline-arrow">→</span>
    </div>
    <div class="pipeline-node">
      <div class="pipeline-node__icon">🛡️</div>
      <div class="pipeline-node__title">Respond</div>
      <ul class="pipeline-node__items">
        <li>OPS-003 Incidents</li>
        <li>OPS-004 DR tested</li>
        <li>OPS-007 On-call</li>
        <li>OPS-005 CFR tracked</li>
      </ul>
    </div>
  </div>
</div>

<!-- ═══════════════════ RADAR CHART ═══════════════════ -->
<h2 class="section-heading">Capability Radar</h2>
<p class="section-sub">Relative depth of coverage across dimensions — DTx (blue) vs HO (purple) vs Integrated (green).</p>

<div class="radar-wrap">
  <svg width="400" height="400" viewBox="0 0 400 400">
    <!-- Background rings -->
    <circle cx="200" cy="200" r="150" fill="none" stroke="#e0e0e0" stroke-width="1"/>
    <circle cx="200" cy="200" r="112" fill="none" stroke="#f3f2f1" stroke-width="1"/>
    <circle cx="200" cy="200" r="75" fill="none" stroke="#f3f2f1" stroke-width="1"/>
    <circle cx="200" cy="200" r="37" fill="none" stroke="#f3f2f1" stroke-width="1"/>
    <!-- Axis lines (7 axes) -->
    <line x1="200" y1="200" x2="200" y2="50" stroke="#e0e0e0" stroke-width="1"/>
    <line x1="200" y1="200" x2="328" y2="93" stroke="#e0e0e0" stroke-width="1"/>
    <line x1="200" y1="200" x2="349" y2="246" stroke="#e0e0e0" stroke-width="1"/>
    <line x1="200" y1="200" x2="264" y2="343" stroke="#e0e0e0" stroke-width="1"/>
    <line x1="200" y1="200" x2="136" y2="343" stroke="#e0e0e0" stroke-width="1"/>
    <line x1="200" y1="200" x2="51" y2="246" stroke="#e0e0e0" stroke-width="1"/>
    <line x1="200" y1="200" x2="72" y2="93" stroke="#e0e0e0" stroke-width="1"/>
    <!-- DTx polygon (blue) - strong in Security, Data, AI, Architecture -->
    <polygon fill="#1d70b8" fill-opacity="0.15" stroke="#1d70b8" stroke-width="2"
             points="200,80 295,115 315,230 245,320 155,320 85,230 105,115"/>
    <!-- HO polygon (purple) - strong in CI/CD, Observability -->
    <polygon fill="#4c2c92" fill-opacity="0.1" stroke="#4c2c92" stroke-width="2" stroke-dasharray="6,3"
             points="200,110 280,130 310,210 235,290 165,290 100,240 120,130"/>
    <!-- Integrated polygon (green) - fills all dimensions -->
    <polygon fill="#00703c" fill-opacity="0.08" stroke="#00703c" stroke-width="2.5"
             points="200,60 310,100 340,235 255,335 145,335 65,235 90,100"/>
    <!-- Axis labels -->
    <text x="200" y="35" text-anchor="middle" font-size="11" font-weight="600" fill="#3d4648">Engineering</text>
    <text x="345" y="83" text-anchor="start" font-size="11" font-weight="600" fill="#3d4648">Security</text>
    <text x="360" y="252" text-anchor="start" font-size="11" font-weight="600" fill="#3d4648">Architecture</text>
    <text x="270" y="360" text-anchor="middle" font-size="11" font-weight="600" fill="#3d4648">Operations</text>
    <text x="130" y="360" text-anchor="middle" font-size="11" font-weight="600" fill="#3d4648">Data</text>
    <text x="30" y="252" text-anchor="end" font-size="11" font-weight="600" fill="#3d4648">Accessibility</text>
    <text x="55" y="83" text-anchor="end" font-size="11" font-weight="600" fill="#3d4648">AI / Emerging</text>
    <!-- Legend -->
    <rect x="130" y="375" width="14" height="4" fill="#1d70b8" rx="2"/>
    <text x="148" y="380" font-size="10" fill="#505a5f">DTx</text>
    <rect x="175" y="375" width="14" height="4" fill="#4c2c92" rx="2"/>
    <text x="193" y="380" font-size="10" fill="#505a5f">HO</text>
    <rect x="215" y="375" width="14" height="4" fill="#00703c" rx="2"/>
    <text x="233" y="380" font-size="10" fill="#505a5f">Integrated</text>
  </svg>
</div>

<!-- ═══════════════════ IMPACT CARDS ═══════════════════ -->
<h2 class="section-heading section-heading--int">What Integration Achieves</h2>
<p class="section-sub">Four key outcomes from bringing HO SEGAS into the DTx standard set.</p>

<div class="impact-grid">
  <div class="impact-card impact-card--pipeline">
    <div class="impact-card__icon">🔄</div>
    <h4>Complete Pipeline Coverage</h4>
    <p>From commit signing through to incident response — <strong>6/6 delivery stages</strong> now have explicit standards. No more gaps at Build or Deploy.</p>
  </div>
  <div class="impact-card impact-card--security">
    <div class="impact-card__icon">🛡️</div>
    <h4>Defence in Depth</h4>
    <p>Adds <strong>threat modelling</strong> (preventive) and <strong>encryption at rest</strong> (protective) to existing detection and response. Full NCSC Secure by Design alignment.</p>
  </div>
  <div class="impact-card impact-card--observe">
    <div class="impact-card__icon">📡</div>
    <h4>Observability First-Class</h4>
    <p>Moves beyond "monitor and alert" to prescribing <strong>how</strong> — OpenTelemetry for vendor-neutral telemetry, Monitoring-as-Code for versioned dashboards.</p>
  </div>
  <div class="impact-card impact-card--credibility">
    <div class="impact-card__icon">🏛️</div>
    <h4>Cross-Department Credibility</h4>
    <p>HO SEGAS as <strong>Tier 1 source</strong> = dual evidence base. Standards backed by both central-gov (GDS/NCSC) and departmental-gov authority.</p>
  </div>
</div>

<!-- ═══════════════════ CONFORMANCE GAUGES ═══════════════════ -->
<h2 class="section-heading">Conformance Breakdown</h2>
<p class="section-sub">Post-integration conformance levels shown as arc gauges.</p>

<div class="gauge-row">
  <div class="gauge-item">
    <svg width="120" height="80" viewBox="0 0 120 80">
      <path d="M 10 70 A 50 50 0 0 1 110 70" fill="none" stroke="#f3f2f1" stroke-width="12" stroke-linecap="round"/>
      <path d="M 10 70 A 50 50 0 0 1 110 70" fill="none" stroke="#d4351c" stroke-width="12" stroke-linecap="round"
            stroke-dasharray="157" stroke-dashoffset="32"/>
    </svg>
    <div class="gauge-item__label">MUST</div>
    <div class="gauge-item__value">35 → <strong>38</strong> (+3)</div>
  </div>
  <div class="gauge-item">
    <svg width="120" height="80" viewBox="0 0 120 80">
      <path d="M 10 70 A 50 50 0 0 1 110 70" fill="none" stroke="#f3f2f1" stroke-width="12" stroke-linecap="round"/>
      <path d="M 10 70 A 50 50 0 0 1 110 70" fill="none" stroke="#f47738" stroke-width="12" stroke-linecap="round"
            stroke-dasharray="157" stroke-dashoffset="30"/>
    </svg>
    <div class="gauge-item__label">SHOULD</div>
    <div class="gauge-item__value">33 → <strong>39</strong> (+6)</div>
  </div>
  <div class="gauge-item">
    <svg width="120" height="80" viewBox="0 0 120 80">
      <path d="M 10 70 A 50 50 0 0 1 110 70" fill="none" stroke="#f3f2f1" stroke-width="12" stroke-linecap="round"/>
      <path d="M 10 70 A 50 50 0 0 1 110 70" fill="none" stroke="#00703c" stroke-width="12" stroke-linecap="round"
            stroke-dasharray="157" stroke-dashoffset="147"/>
    </svg>
    <div class="gauge-item__label">COULD</div>
    <div class="gauge-item__value">1 → <strong>1</strong></div>
  </div>
</div>

<!-- ═══════════════════ SEGAS SOURCE FILTER ═══════════════════ -->
<h2 class="section-heading section-heading--ho">Standards Sourced from SEGAS</h2>
<p class="section-sub">Filter to see which integrated standards trace to Home Office SEGAS as a source authority.</p>

<div class="segas-filter-bar">
  <button class="segas-filter-btn segas-filter-btn--active" onclick="filterSegasCards('all')">All (18)</button>
  <button class="segas-filter-btn" onclick="filterSegasCards('new')">New standards (9)</button>
  <button class="segas-filter-btn" onclick="filterSegasCards('enriched')">Enriched existing (9)</button>
</div>

<div class="segas-card-grid">
  <!-- Enriched -->
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ENG-003: CI and automated testing</p>
      <p class="segas-card__sub">← SEGAS-00013 Developer Testing</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ENG-004: Documentation for onboarding</p>
      <p class="segas-card__sub">← SEGAS-00003 Minimal documentation set</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">SEC-002: Dependency vulnerability scanning</p>
      <p class="segas-card__sub">← SEGAS-00007 Managing security of dependencies</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">SEC-003: No secrets in source code</p>
      <p class="segas-card__sub">← SEGAS-00006 Managing secrets</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ACC-001: WCAG 2.2 AA compliance</p>
      <p class="segas-card__sub">← SEGAS-00008 Accessibility</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">OPS-001: Monitor and alert on service health</p>
      <p class="segas-card__sub">← SEGAS-00011 Infrastructure monitoring</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">OPS-002: Deployment frequency target</p>
      <p class="segas-card__sub">← SEGAS-00018 Collect DORA metrics</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">OPS-005: Change failure rate tracked</p>
      <p class="segas-card__sub">← SEGAS-00018 Collect DORA metrics</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="enriched">
    <div class="segas-card__icon segas-card__icon--enriched">✓</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ARC-003: APIs follow RESTful conventions</p>
      <p class="segas-card__sub">← SEGAS-00015 Designing an API</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <!-- New -->
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ENG-009: Immutable build artefacts</p>
      <p class="segas-card__sub">← HO Pattern: Immutable artefacts</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ENG-010: Signed commits</p>
      <p class="segas-card__sub">← SEGAS-00009 Signing code commits</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ENG-011: Infrastructure as Code</p>
      <p class="segas-card__sub">← SEGAS-00005 Infrastructure as code</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">SEC-010: Encryption at rest</p>
      <p class="segas-card__sub">← SEGAS-00010 Encrypting data at rest/transit</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">SEC-011: Threat modelling</p>
      <p class="segas-card__sub">← HO Pattern: Threat modelling</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">OPS-008: OpenTelemetry</p>
      <p class="segas-card__sub">← HO Pattern: Observability by OTel</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">OPS-009: Monitoring-as-Code</p>
      <p class="segas-card__sub">← HO Pattern: Monitoring-as-Code</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">OPS-010: Deployment strategy</p>
      <p class="segas-card__sub">← HO Pattern: Selecting deployment strategy</p>
    </div>
    <span class="segas-card__badge segas-card__badge--must">MUST</span>
  </div>
  <div class="segas-card" data-type="new">
    <div class="segas-card__icon segas-card__icon--new">★</div>
    <div class="segas-card__body">
      <p class="segas-card__title">ARC-007: API documented with OpenAPI</p>
      <p class="segas-card__sub">← SEGAS-00016 Documenting an API</p>
    </div>
    <span class="segas-card__badge segas-card__badge--should">SHOULD</span>
  </div>
</div>

<!-- ═══════════════════ SEGAS REFERENCE TABLE ═══════════════════ -->
<h2 class="section-heading section-heading--ho">Full SEGAS Mapping</h2>
<p class="section-sub">Every HO SEGAS standard and its disposition in our integrated set.</p>

<div style="overflow-x:auto;">
<svg width="100%" height="480" viewBox="0 0 800 480" style="max-width:800px; margin:0 auto; display:block;">
  <!-- Header -->
  <rect x="0" y="0" width="800" height="36" fill="#f3f2f1" rx="4"/>
  <text x="20" y="24" font-size="11" font-weight="700" fill="#3d4648">SEGAS Code</text>
  <text x="150" y="24" font-size="11" font-weight="700" fill="#3d4648">Title</text>
  <text x="500" y="24" font-size="11" font-weight="700" fill="#3d4648">Integrated As</text>
  <text x="700" y="24" font-size="11" font-weight="700" fill="#3d4648">Type</text>
  <!-- Rows -->
  <g font-size="10.5" fill="#3d4648">
    <text x="20" y="60">SEGAS-00003</text><text x="150" y="60">Minimal documentation set</text><text x="500" y="60">Source for ENG-004</text><rect x="700" y="49" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="61" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="86">SEGAS-00004</text><text x="150" y="86">Open source licensing</text><text x="500" y="86">Noted (ENG-001 covers intent)</text><rect x="700" y="75" width="46" height="16" rx="8" fill="#f3f2f1"/><text x="708" y="87" fill="#505a5f" font-size="9" font-weight="600">Noted</text>
    <text x="20" y="112">SEGAS-00005</text><text x="150" y="112" font-weight="600">Infrastructure as code</text><text x="500" y="112" font-weight="600" fill="#f47738">New: ENG-011</text><rect x="700" y="101" width="40" height="16" rx="8" fill="#fef3e5"/><text x="708" y="113" fill="#f47738" font-size="9" font-weight="600">New</text>
    <text x="20" y="138">SEGAS-00006</text><text x="150" y="138">Managing secrets</text><text x="500" y="138">Source for SEC-003</text><rect x="700" y="127" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="139" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="164">SEGAS-00007</text><text x="150" y="164">Managing security of dependencies</text><text x="500" y="164">Source for SEC-002</text><rect x="700" y="153" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="165" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="190">SEGAS-00008</text><text x="150" y="190">Accessibility</text><text x="500" y="190">Source for ACC-001</text><rect x="700" y="179" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="191" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="216">SEGAS-00009</text><text x="150" y="216" font-weight="600">Signing code commits</text><text x="500" y="216" font-weight="600" fill="#f47738">New: ENG-010</text><rect x="700" y="205" width="40" height="16" rx="8" fill="#fef3e5"/><text x="708" y="217" fill="#f47738" font-size="9" font-weight="600">New</text>
    <text x="20" y="242">SEGAS-00010</text><text x="150" y="242" font-weight="600">Encrypting data at rest and in transit</text><text x="500" y="242" font-weight="600" fill="#f47738">New: SEC-010</text><rect x="700" y="231" width="40" height="16" rx="8" fill="#fef3e5"/><text x="708" y="243" fill="#f47738" font-size="9" font-weight="600">New</text>
    <text x="20" y="268">SEGAS-00011</text><text x="150" y="268">Infrastructure utilisation monitoring</text><text x="500" y="268">Source for OPS-001</text><rect x="700" y="257" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="269" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="294">SEGAS-00012</text><text x="150" y="294">Low code workflow naming</text><text x="500" y="294">Parked (applicability TBC)</text><rect x="700" y="283" width="48" height="16" rx="8" fill="#f3f2f1"/><text x="708" y="295" fill="#505a5f" font-size="9" font-weight="600">Parked</text>
    <text x="20" y="320">SEGAS-00013</text><text x="150" y="320">Developer Testing</text><text x="500" y="320">Source for ENG-003</text><rect x="700" y="309" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="321" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="346">SEGAS-00014</text><text x="150" y="346">Service reliability</text><text x="500" y="346">Covered by ARC-005/006</text><rect x="700" y="335" width="56" height="16" rx="8" fill="#f3f2f1"/><text x="706" y="347" fill="#505a5f" font-size="9" font-weight="600">Covered</text>
    <text x="20" y="372">SEGAS-00015</text><text x="150" y="372">Designing and Maintaining an API</text><text x="500" y="372">Source for ARC-003</text><rect x="700" y="361" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="373" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="398">SEGAS-00016</text><text x="150" y="398" font-weight="600">Documenting an API</text><text x="500" y="398" font-weight="600" fill="#f47738">New: ARC-007</text><rect x="700" y="387" width="40" height="16" rx="8" fill="#fef3e5"/><text x="708" y="399" fill="#f47738" font-size="9" font-weight="600">New</text>
    <text x="20" y="424">SEGAS-00017</text><text x="150" y="424">Test pyramid</text><text x="500" y="424">Covered by ENG-003</text><rect x="700" y="413" width="56" height="16" rx="8" fill="#f3f2f1"/><text x="706" y="425" fill="#505a5f" font-size="9" font-weight="600">Covered</text>
    <text x="20" y="450">SEGAS-00018</text><text x="150" y="450">Collect DORA metrics</text><text x="500" y="450">Source for OPS-002, OPS-005</text><rect x="700" y="439" width="60" height="16" rx="8" fill="#e6f4ea"/><text x="710" y="451" fill="#00703c" font-size="9" font-weight="600">Enriched</text>
    <text x="20" y="476">SEGAS-00020</text><text x="150" y="476">Use AI</text><text x="500" y="476">Covered by EMG-001–004</text><rect x="700" y="465" width="56" height="16" rx="8" fill="#f3f2f1"/><text x="706" y="477" fill="#505a5f" font-size="9" font-weight="600">Covered</text>
  </g>
  <!-- Row separators -->
  <g stroke="#f3f2f1" stroke-width="1">
    <line x1="0" y1="72" x2="800" y2="72"/><line x1="0" y1="98" x2="800" y2="98"/>
    <line x1="0" y1="124" x2="800" y2="124"/><line x1="0" y1="150" x2="800" y2="150"/>
    <line x1="0" y1="176" x2="800" y2="176"/><line x1="0" y1="202" x2="800" y2="202"/>
    <line x1="0" y1="228" x2="800" y2="228"/><line x1="0" y1="254" x2="800" y2="254"/>
    <line x1="0" y1="280" x2="800" y2="280"/><line x1="0" y1="306" x2="800" y2="306"/>
    <line x1="0" y1="332" x2="800" y2="332"/><line x1="0" y1="358" x2="800" y2="358"/>
    <line x1="0" y1="384" x2="800" y2="384"/><line x1="0" y1="410" x2="800" y2="410"/>
    <line x1="0" y1="436" x2="800" y2="436"/><line x1="0" y1="462" x2="800" y2="462"/>
  </g>
</svg>
</div>

<script>
function filterSegasCards(type) {
  var cards = document.querySelectorAll('.segas-card');
  cards.forEach(function(card) {
    var cardType = card.getAttribute('data-type');
    card.style.display = (type === 'all' || cardType === type) ? '' : 'none';
  });
  document.querySelectorAll('.segas-filter-btn').forEach(function(btn) {
    btn.classList.remove('segas-filter-btn--active');
  });
  event.target.classList.add('segas-filter-btn--active');
}
</script>

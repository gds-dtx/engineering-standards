---
layout: default
title: Engineering Standards
---

<h1>UK Government Engineering Standards</h1>
<p>Machine-readable, context-aware engineering standards for UK Government digital services.</p>

<nav class="page-nav" aria-label="Framework pages">
  <a href="{{ '/methodology/' | relative_url }}">Methodology</a> |
  <a href="{{ '/classification-rubric/' | relative_url }}">Classification Rubric</a> |
  <a href="{{ '/compliance-assessment/' | relative_url }}">Compliance Assessment</a> |
  <a href="{{ '/sources/' | relative_url }}">Sources</a> |
  <a href="{{ '/sources-graph/' | relative_url }}">Sources Graph</a>
</nav>

<div class="filters">
  <button class="filter-btn" onclick="clearAllFilters()" aria-label="Clear all filters" style="margin-bottom:12px;">Clear all filters</button>

  <div class="filters__group">
    <span class="filters__label" id="conformance-label">Conformance</span>
    <div class="filters__buttons" role="group" aria-labelledby="conformance-label">
      <button class="filter-btn filter-btn--active" data-filter-group="conformance" data-filter-value="all" aria-pressed="true" onclick="filterByConformance('all')">All</button>
      <button class="filter-btn" data-filter-group="conformance" data-filter-value="MUST" aria-pressed="false" onclick="filterByConformance('MUST')">MUST</button>
      <button class="filter-btn" data-filter-group="conformance" data-filter-value="SHOULD" aria-pressed="false" onclick="filterByConformance('SHOULD')">SHOULD</button>
      <button class="filter-btn" data-filter-group="conformance" data-filter-value="COULD" aria-pressed="false" onclick="filterByConformance('COULD')">COULD</button>
    </div>
  </div>

  <div class="filters__group">
    <span class="filters__label" id="category-label">Category</span>
    <div class="filters__buttons" role="group" aria-labelledby="category-label">
      <button class="filter-btn filter-btn--active" data-filter-group="category" data-filter-value="all" aria-pressed="true" onclick="filterByCategory('all')">All</button>
      {% assign categories = site.standards | map: "category" | compact | uniq | sort %}
      {% for cat in categories %}
      <button class="filter-btn" data-filter-group="category" data-filter-value="{{ cat }}" aria-pressed="false" onclick="filterByCategory('{{ cat }}')">{{ cat }}</button>
      {% endfor %}
    </div>
  </div>

  <div class="filters__group">
    <span class="filters__label" id="enforcement-label">Enforcement</span>
    <div class="filters__buttons" role="group" aria-labelledby="enforcement-label">
      <button class="filter-btn filter-btn--active" data-filter-group="enforcement" data-filter-value="all" aria-pressed="true" onclick="filterByEnforcement('all')">All</button>
      {% assign enforcements = site.standards | map: "enforcement" | compact | uniq | sort %}
      {% for enf in enforcements %}
      <button class="filter-btn" data-filter-group="enforcement" data-filter-value="{{ enf }}" aria-pressed="false" onclick="filterByEnforcement('{{ enf }}')">{{ enf }}</button>
      {% endfor %}
    </div>
  </div>

  <div class="filters__group">
    <span class="filters__label" id="source-label">Source</span>
    <div class="filters__buttons" role="group" aria-labelledby="source-label">
      <button class="filter-btn filter-btn--active" data-filter-group="source" data-filter-value="all" aria-pressed="true" onclick="filterBySource('all')">All</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="gds" aria-pressed="false" onclick="filterBySource('gds')">GDS</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="ncsc" aria-pressed="false" onclick="filterBySource('ncsc')">NCSC</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="owasp" aria-pressed="false" onclick="filterBySource('owasp')">OWASP</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="dora" aria-pressed="false" onclick="filterBySource('dora')">DORA</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="ho-segas" aria-pressed="false" onclick="filterBySource('ho-segas')">HO SEGAS</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="govuk" aria-pressed="false" onclick="filterBySource('govuk')">Gov.uk</button>
      <button class="filter-btn" data-filter-group="source" data-filter-value="other" aria-pressed="false" onclick="filterBySource('other')">Other</button>
    </div>
  </div>
</div>

<div class="category-key">
  <h3>Core</h3>
  <div class="category-key__items">
    <span><strong>ENG</strong> Engineering practice</span>
    <span><strong>SEC</strong> Security</span>
    <span><strong>ARC</strong> Architecture</span>
    <span><strong>OPS</strong> Operations</span>
    <span><strong>DAT</strong> Data</span>
    <span><strong>ACC</strong> Accessibility</span>
    <span><strong>EMG</strong> Emerging tech (AI)</span>
  </div>
  <h3 style="margin-top: 12px;">Extensions</h3>
  <div class="category-key__items">
    <span><strong>PY</strong> Python / Django / Flask</span>
    <span><strong>JV</strong> Java / Spring Boot</span>
    <span><strong>TS</strong> TypeScript / React / Node</span>
    <span><strong>ORG</strong> Org-specific</span>
  </div>
</div>

{% assign grouped = site.standards | group_by: "category" %}
{% for group in grouped %}
<div class="category-section" data-category="{{ group.name }}">
  <h2>{{ group.name }}</h2>
  <ul class="standards-list">
    {% assign sorted_items = group.items | sort: "standard_id" %}
    {% for standard in sorted_items %}
    <li class="standards-list__item" data-conformance="{{ standard.conformance }}" data-category="{{ standard.category }}" data-enforcement="{{ standard.enforcement }}" data-source="{{ standard.source }}">
      <a href="{{ standard.url | relative_url }}" class="standards-list__link">
        {{ standard.standard_id }}: {{ standard.title }}
      </a>
      <div class="standards-list__meta">
        {% if standard.conformance == "MUST" %}
          <span class="badge badge--must">MUST</span>
        {% elsif standard.conformance == "SHOULD" %}
          <span class="badge badge--should">SHOULD</span>
        {% else %}
          <span class="badge badge--could">COULD</span>
        {% endif %}
        <span>Category: {{ standard.category }}</span>
        {% if standard.enforcement %}<span>Enforcement: {{ standard.enforcement }}</span>{% endif %}
        {% if standard.module %}<span>Module: {{ standard.module }}</span>{% endif %}
      </div>
    </li>
    {% endfor %}
  </ul>
</div>
{% endfor %}

<div id="filter-status" role="status" aria-live="polite" aria-atomic="true" style="font-size:14px; color:#3d4648; margin:12px 0;"></div>

<script>
var activeConformance = 'all';
var activeCategory = 'all';
var activeEnforcement = 'all';
var activeSource = 'all';

var sourceGroups = {
  'gds': ['gds-service-standard', 'gds-api-standards'],
  'ncsc': ['ncsc-secure-by-design', 'ncsc-secure-design', 'ncsc-supply-chain-security'],
  'owasp': ['owasp-top-10'],
  'dora': ['dora-metrics'],
  'ho-segas': ['ho-segas'],
  'govuk': ['technology-code-of-practice', 'government-security-classifications', 'public-sector-bodies-accessibility-regulations', 'uk-gdpr', 'cddo-ai-guidance'],
  'other': ['12-factor-app', 'python-best-practices', 'java-best-practices', 'typescript-best-practices', 'typescript-eslint-docs', 'spring-best-practices', 'react-best-practices', 'django-deployment-checklist', 'org-internal-standards']
};

function matchesSourceGroup(src, group) {
  if (group === 'all') return true;
  var members = sourceGroups[group];
  if (!members) return false;
  return members.indexOf(src) !== -1;
}

function applyFilters() {
  var count = 0;
  document.querySelectorAll('.standards-list__item').forEach(function(item) {
    var conf = item.dataset.conformance || '';
    var cat = item.dataset.category || '';
    var enf = item.dataset.enforcement || '';
    var src = item.dataset.source || '';
    var show = (activeConformance === 'all' || conf === activeConformance) &&
               (activeCategory === 'all' || cat === activeCategory) &&
               (activeEnforcement === 'all' || enf.indexOf(activeEnforcement) !== -1) &&
               matchesSourceGroup(src, activeSource);
    item.style.display = show ? '' : 'none';
    if (show) count++;
  });
  document.querySelectorAll('.category-section').forEach(function(section) {
    var items = section.querySelectorAll('.standards-list__item');
    var visible = Array.from(items).some(function(i) { return i.style.display !== 'none'; });
    section.style.display = visible ? '' : 'none';
  });
  document.getElementById('filter-status').textContent = count + ' standard' + (count !== 1 ? 's' : '') + ' shown';
  updateButtons();
}

function filterByConformance(val) { activeConformance = val; applyFilters(); }
function filterByCategory(val) { activeCategory = val; applyFilters(); }
function filterByEnforcement(val) { activeEnforcement = val; applyFilters(); }
function filterBySource(val) { activeSource = val; applyFilters(); }
function clearAllFilters() { activeConformance = 'all'; activeCategory = 'all'; activeEnforcement = 'all'; activeSource = 'all'; applyFilters(); }

function updateButtons() {
  document.querySelectorAll('[data-filter-group]').forEach(function(btn) {
    var group = btn.dataset.filterGroup;
    var val = btn.dataset.filterValue;
    var active = (group === 'conformance' && val === activeConformance) ||
                 (group === 'category' && val === activeCategory) ||
                 (group === 'enforcement' && val === activeEnforcement) ||
                 (group === 'source' && val === activeSource);
    btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    btn.classList.toggle('filter-btn--active', active);
  });
}
</script>
<!-- Sun  5 Jul 2026 18:42:11 BST -->

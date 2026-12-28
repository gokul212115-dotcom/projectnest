"""apply_admin_theme.py - full TechErrorClear admin theme + quick actions dashboard + mobile polish."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")
(ROOT / 'templates' / 'admin').mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────────────────────────────
# 1. static/css/admin-custom.css — full brand theme
# ─────────────────────────────────────────────────────────────────────
ADMIN_CSS = r'''/* ════════════════════════════════════════════════════════════════════
   TechErrorClear — admin theme
   Light: cream + brown (matches the website)
   Dark:  navy + cyan  (matches the TEC logo)
   ════════════════════════════════════════════════════════════════════ */

/* ---------- LIGHT THEME ---------- */
:root,
html[data-theme="light"] {
    --primary: #b5763a;
    --secondary: #8f5a26;
    --accent: #f3e6d7;
    --primary-fg: #ffffff;

    --body-fg: #17171a;
    --body-bg: #fbf8f4;
    --body-quiet-color: #6d6a65;
    --body-medium-color: #3b3a38;
    --body-loud-color: #17171a;

    --header-color: #f1e4d3;
    --header-branding-color: #ffffff;
    --header-bg: #1c1c20;
    --header-link-color: #ffffff;

    --breadcrumbs-fg: #d9c9b6;
    --breadcrumbs-link-fg: #ffffff;
    --breadcrumbs-bg: #26262c;

    --link-fg: #8f5a26;
    --link-hover-color: #b5763a;
    --link-selected-fg: #8f5a26;

    --hairline-color: #e7e1d8;
    --border-color: #dcd3c5;

    --error-fg: #b3392f;

    --message-success-bg: #eef7f1;
    --message-warning-bg: #fdf6e6;
    --message-error-bg: #fdf0ef;

    --darkened-bg: #f4efe7;
    --selected-bg: #f3e6d7;
    --selected-row: #faf1e4;

    --button-fg: #ffffff;
    --button-bg: #3b3a38;
    --button-hover-bg: #17171a;
    --default-button-bg: #b5763a;
    --default-button-hover-bg: #8f5a26;
    --close-button-bg: #6d6a65;
    --close-button-hover-bg: #57544f;
    --delete-button-bg: #b3392f;
    --delete-button-hover-bg: #952e26;

    --object-tools-fg: #ffffff;
    --object-tools-bg: #1c1c20;
    --object-tools-hover-bg: #333338;

    --nav-bg: #f6f1e9;
    --nav-fg: #3b3a38;
    --nav-selected-bg: #ffffff;
    --nav-selected-fg: #8f5a26;
    --nav-separator-color: #e7e1d8;
    --nav-link-fg: #8f5a26;
    --nav-link-selected-bg: #ffffff;
    --nav-link-selected-fg: #8f5a26;
    --nav-link-hover-bg: #efe6d8;

    --font-family-primary: "Space Grotesk", -apple-system, BlinkMacSystemFont,
                           "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

/* ---------- DARK THEME ---------- */
html[data-theme="dark"] {
    --primary: #163a5f;
    --secondary: #1f4a75;
    --accent: #0f2a4a;
    --primary-fg: #eaf4ff;

    --body-fg: #dbe7f5;
    --body-bg: #0b1220;
    --body-quiet-color: #8fa3bd;
    --body-medium-color: #b6c6dc;
    --body-loud-color: #ffffff;

    --header-color: #cfe8ff;
    --header-branding-color: #ffffff;
    --header-bg: #070d18;
    --header-link-color: #ffffff;

    --breadcrumbs-fg: #9fb6d0;
    --breadcrumbs-link-fg: #ffffff;
    --breadcrumbs-bg: #0e1828;

    --link-fg: #38bdf8;
    --link-hover-color: #7dd3fc;
    --link-selected-fg: #38bdf8;

    --hairline-color: #1b2a3f;
    --border-color: #22344d;

    --error-fg: #f87171;

    --message-success-bg: #0d2a1c;
    --message-warning-bg: #2a2110;
    --message-error-bg: #2c1414;

    --darkened-bg: #101a2c;
    --selected-bg: #12233a;
    --selected-row: #0e1c30;

    --button-fg: #eaf4ff;
    --button-bg: #1e3a5c;
    --button-hover-bg: #27496f;
    --default-button-bg: #0ea5e9;
    --default-button-hover-bg: #38bdf8;
    --close-button-bg: #33475f;
    --close-button-hover-bg: #405a77;
    --delete-button-bg: #ef4444;
    --delete-button-hover-bg: #dc2626;

    --object-tools-fg: #04121f;
    --object-tools-bg: #38bdf8;
    --object-tools-hover-bg: #0ea5e9;

    --nav-bg: #0a1322;
    --nav-fg: #b6c6dc;
    --nav-selected-bg: #12233a;
    --nav-selected-fg: #38bdf8;
    --nav-separator-color: #1b2a3f;
    --nav-link-fg: #7dd3fc;
    --nav-link-selected-bg: #12233a;
    --nav-link-selected-fg: #38bdf8;
    --nav-link-hover-bg: #101c30;
}

/* auto = follow OS — same dark palette */
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] {
        --primary: #163a5f;
        --secondary: #1f4a75;
        --accent: #0f2a4a;
        --primary-fg: #eaf4ff;

        --body-fg: #dbe7f5;
        --body-bg: #0b1220;
        --body-quiet-color: #8fa3bd;
        --body-medium-color: #b6c6dc;
        --body-loud-color: #ffffff;

        --header-color: #cfe8ff;
        --header-branding-color: #ffffff;
        --header-bg: #070d18;
        --header-link-color: #ffffff;

        --breadcrumbs-fg: #9fb6d0;
        --breadcrumbs-link-fg: #ffffff;
        --breadcrumbs-bg: #0e1828;

        --link-fg: #38bdf8;
        --link-hover-color: #7dd3fc;
        --link-selected-fg: #38bdf8;

        --hairline-color: #1b2a3f;
        --border-color: #22344d;

        --error-fg: #f87171;

        --message-success-bg: #0d2a1c;
        --message-warning-bg: #2a2110;
        --message-error-bg: #2c1414;

        --darkened-bg: #101a2c;
        --selected-bg: #12233a;
        --selected-row: #0e1c30;

        --button-fg: #eaf4ff;
        --button-bg: #1e3a5c;
        --button-hover-bg: #27496f;
        --default-button-bg: #0ea5e9;
        --default-button-hover-bg: #38bdf8;
        --close-button-bg: #33475f;
        --close-button-hover-bg: #405a77;
        --delete-button-bg: #ef4444;
        --delete-button-hover-bg: #dc2626;

        --object-tools-fg: #04121f;
        --object-tools-bg: #38bdf8;
        --object-tools-hover-bg: #0ea5e9;

        --nav-bg: #0a1322;
        --nav-fg: #b6c6dc;
        --nav-selected-bg: #12233a;
        --nav-selected-fg: #38bdf8;
        --nav-separator-color: #1b2a3f;
        --nav-link-fg: #7dd3fc;
        --nav-link-selected-bg: #12233a;
        --nav-link-selected-fg: #38bdf8;
        --nav-link-hover-bg: #101c30;
    }
}

/* ---------- GLOBAL POLISH ---------- */
body {
    font-family: "Space Grotesk", -apple-system, BlinkMacSystemFont,
                 "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 15px;
    -webkit-font-smoothing: antialiased;
}

h1, h2, h3,
#branding h1,
.module h2,
.module caption,
.inline-group h2 {
    font-family: "Sora", "Space Grotesk", sans-serif;
}

#header {
    padding: 10px 24px;
    min-height: 58px;
    flex-wrap: wrap;
    row-gap: 8px;
}
#branding h1,
#site-name a {
    font-weight: 700;
    letter-spacing: -.01em;
}
#branding h1 a:link,
#branding h1 a:visited { color: #fff; }
#header a:link, #header a:visited { color: #fff; }

div.breadcrumbs {
    padding: 10px 24px;
    font-size: 13px;
}

/* Module cards */
.module {
    border-radius: 14px;
    border: 1px solid var(--hairline-color);
    overflow: hidden;
    box-shadow: 0 1px 2px rgba(23, 23, 26, .04), 0 8px 24px rgba(23, 23, 26, .05);
    margin-bottom: 20px;
}
.module h2,
.module caption,
.inline-group h2 {
    padding: 12px 16px;
    font-size: 13px;
    letter-spacing: .06em;
    text-transform: uppercase;
}
.module table { border-collapse: collapse; }

/* Buttons — pill shape */
input[type=submit],
input[type=button],
button,
.button,
a.button,
.submit-row input,
.object-tools a {
    border-radius: 999px !important;
    font-weight: 600;
    border: 0;
}
.submit-row input,
a.button { padding: 10px 20px; }
.object-tools a { padding: 9px 16px; }

/* Submit row */
.submit-row {
    background: var(--darkened-bg);
    border: 1px solid var(--hairline-color);
    border-radius: 12px;
    padding: 14px 16px;
}

/* Messages */
.messagelist li {
    border-radius: 10px;
    padding: 12px 16px;
    border: 1px solid var(--hairline-color);
}

/* Changelist */
#changelist { border-radius: 14px; }
#changelist-filter {
    border-radius: 14px;
    border: 1px solid var(--hairline-color);
    padding: 8px 12px;
}
#changelist-search input[type=text] {
    border-radius: 999px;
    padding: 8px 14px;
}

/* Forms */
.form-row { border-bottom-color: var(--hairline-color); }
fieldset.module { padding-bottom: 8px; }
.aligned label { font-weight: 600; }

/* Nav sidebar (Django 4.1+) */
#nav-sidebar { padding: 8px 6px; }
#nav-sidebar a { border-radius: 8px; }

/* Links */
#content a { text-decoration-thickness: 1px; }
#content a:hover { text-decoration-thickness: 2px; }

/* Inline "delete" / "view" small buttons */
.submit-row a.deletelink { border-radius: 999px !important; }
.submit-row a.closelink { border-radius: 999px !important; }

/* Dark-theme default button text (cyan bg → dark text) */
html[data-theme="dark"] .submit-row input.default,
html[data-theme="dark"] input.default,
html[data-theme="dark"] a.default {
    color: #04121f;
    font-weight: 700;
}
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .submit-row input.default,
    html[data-theme="auto"] input.default,
    html[data-theme="auto"] a.default {
        color: #04121f;
        font-weight: 700;
    }
}

/* ---------- QUICK ACTIONS (dashboard) ---------- */
.tec-quick {
    background: var(--body-bg);
    border: 1px solid var(--hairline-color);
    border-radius: 16px;
    padding: 18px 20px;
    margin-bottom: 22px;
    box-shadow: 0 1px 2px rgba(23, 23, 26, .04), 0 8px 24px rgba(23, 23, 26, .06);
}
.tec-quick-head { margin-bottom: 14px; }
.tec-quick-head h2 {
    margin: 0;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: -.01em;
}
.tec-quick-sub {
    display: block;
    font-size: 12px;
    color: var(--body-quiet-color);
    margin-top: 2px;
}
.tec-quick-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 10px;
}
.tec-quick-btn {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 14px;
    border: 1px solid var(--hairline-color);
    border-radius: 12px;
    background: var(--darkened-bg);
    color: var(--body-fg);
    text-decoration: none;
    transition: border-color .18s, transform .12s, box-shadow .18s, background-color .18s;
}
.tec-quick-btn:hover {
    border-color: var(--primary);
    background: var(--selected-bg);
    box-shadow: 0 6px 16px rgba(23, 23, 26, .08);
    transform: translateY(-1px);
    text-decoration: none;
    color: var(--body-fg);
}
.tec-q-icon {
    display: grid;
    place-items: center;
    width: 38px;
    height: 38px;
    flex: 0 0 38px;
    border-radius: 10px;
    background: var(--primary);
    color: var(--primary-fg);
}
.tec-q-text strong {
    display: block;
    font-size: 13px;
    font-weight: 600;
    color: var(--body-fg);
}
.tec-q-text small {
    display: block;
    font-size: 11px;
    color: var(--body-quiet-color);
    margin-top: 1px;
}

/* ---------- MOBILE ---------- */
@media (max-width: 767px) {
    /* 16px stops iOS Safari from zooming when a field is focused */
    input, select, textarea { font-size: 16px !important; }

    #header { padding: 10px 14px; }
    #branding h1, #site-name a { font-size: 1.05rem; }
    div.breadcrumbs { padding: 8px 14px; }

    .submit-row {
        position: sticky;
        bottom: 0;
        z-index: 25;
        background: var(--body-bg);
        border-radius: 0;
        border-left: 0;
        border-right: 0;
        border-bottom: 0;
        margin: 0 -16px;
        padding: 12px 16px;
        box-shadow: 0 -6px 18px rgba(0, 0, 0, .10);
    }
    .submit-row input,
    .submit-row a.deletelink,
    input[type=submit],
    input[type=button],
    button { min-height: 44px; }

    .results, .tabular { overflow-x: auto; }
    .tec-quick-grid { grid-template-columns: 1fr; }
    .tec-quick { padding: 14px; }
    .module { border-radius: 12px; }
}
'''
(ROOT / 'static' / 'css' / 'admin-custom.css').write_text(ADMIN_CSS, encoding='utf-8')
print("OK: wrote static/css/admin-custom.css (full brand theme)")

# ─────────────────────────────────────────────────────────────────────
# 2. templates/admin/base_site.html — add Google Fonts + keep branding
# ─────────────────────────────────────────────────────────────────────
BASE_SITE = r'''{% extends "admin/base.html" %}
{% load static %}

{% block title %}{% if subtitle %}{{ subtitle }} | {% endif %}{{ title }} | TechErrorClear admin{% endblock %}

{% block extrastyle %}{{ block.super }}
    <link rel="icon" href="{% static 'img/tec-logo.jpg' %}">
    <link rel="stylesheet" href="{% static 'css/admin-custom.css' %}">
{% endblock %}

{% block extrahead %}{{ block.super }}
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
{% endblock %}

{% block branding %}
<div id="site-name">
    <a href="{% url 'admin:index' %}" style="display:inline-flex;align-items:center;gap:.55rem;">
        <img src="{% static 'img/tec-logo.jpg' %}" alt="" width="30" height="30" style="border-radius:7px;display:block;">
        <span>TechErrorClear admin</span>
    </a>
</div>
{% endblock %}

{% block nav-global %}{% endblock %}
'''
(ROOT / 'templates' / 'admin' / 'base_site.html').write_text(BASE_SITE, encoding='utf-8')
print("OK: wrote templates/admin/base_site.html (fonts + logo)")

# ─────────────────────────────────────────────────────────────────────
# 3. templates/admin/index.html — dashboard with Quick actions
# ─────────────────────────────────────────────────────────────────────
INDEX_TPL = r'''{% extends "admin/base_site.html" %}
{% load i18n static %}

{% block extrastyle %}{{ block.super }}<link rel="stylesheet" href="{% static "admin/css/dashboard.css" %}">{% endblock %}

{% block coltype %}colMS{% endblock %}

{% block bodyclass %}{{ block.super }} dashboard{% endblock %}

{% block nav-breadcrumbs %}{% endblock %}

{% block nav-sidebar %}{% endblock %}

{% block content %}
<div id="content-main">

  <div class="tec-quick">
    <div class="tec-quick-head">
      <h2>Quick actions</h2>
      <span class="tec-quick-sub">Most-used tasks in one tap</span>
    </div>
    <div class="tec-quick-grid">

      <a class="tec-quick-btn" href="{% url 'admin:business_post_add' %}">
        <span class="tec-q-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>
        </span>
        <span class="tec-q-text"><strong>New guide</strong><small>Add a blog post</small></span>
      </a>

      <a class="tec-quick-btn" href="{% url 'admin:business_booking_changelist' %}?status__exact=new">
        <span class="tec-q-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h16M4 12h16M4 18h10"/></svg>
        </span>
        <span class="tec-q-text"><strong>New bookings</strong><small>Review requests</small></span>
      </a>

      <a class="tec-quick-btn" href="{% url 'admin:business_review_changelist' %}?approved__exact=0">
        <span class="tec-q-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
        </span>
        <span class="tec-q-text"><strong>Pending reviews</strong><small>Approve or hide</small></span>
      </a>

      <a class="tec-quick-btn" href="{% url 'admin:business_service_changelist' %}">
        <span class="tec-q-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>
        </span>
        <span class="tec-q-text"><strong>Services</strong><small>Prices &amp; descriptions</small></span>
      </a>

      <a class="tec-quick-btn" href="{% url 'admin:business_businessprofile_changelist' %}">
        <span class="tec-q-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21V8l9-5 9 5v13"/><path d="M9 21v-6h6v6"/></svg>
        </span>
        <span class="tec-q-text"><strong>Business profile</strong><small>Name, phone, hours</small></span>
      </a>

      <a class="tec-quick-btn" href="{% url 'business:home' %}" target="_blank" rel="noopener">
        <span class="tec-q-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><path d="M15 3h6v6"/><path d="M10 14 21 3"/></svg>
        </span>
        <span class="tec-q-text"><strong>View site</strong><small>Open techerrorclear.com</small></span>
      </a>

    </div>
  </div>

  {% include "admin/app_list.html" with app_list=app_list show_changelinks=True %}
</div>
{% endblock %}

{% block sidebar %}
<div id="content-related">
    <div class="module" id="recent-actions-module">
        <h2>{% translate 'Recent actions' %}</h2>
        <h3>{% translate 'My actions' %}</h3>
        {% load log %}
        {% get_admin_log 10 as admin_log for_user user %}
        {% if not admin_log %}
            <p>{% translate 'None available' %}</p>
        {% else %}
            <ul class="actionlist">
            {% for entry in admin_log %}
            <li class="{% if entry.is_addition %}addlink{% endif %}{% if entry.is_change %}changelink{% endif %}{% if entry.is_deletion %}deletelink{% endif %}">
                {% if entry.is_deletion or not entry.get_admin_url %}
                    {{ entry.object_repr }}
                {% else %}
                    <a href="{{ entry.get_admin_url }}">{{ entry.object_repr }}</a>
                {% endif %}
                <br>
                {% if entry.content_type %}
                    <span class="mini quiet">{% filter capfirst %}{{ entry.content_type.name }}{% endfilter %}</span>
                {% else %}
                    <span class="mini quiet">{% translate 'Unknown content' %}</span>
                {% endif %}
            </li>
            {% endfor %}
            </ul>
        {% endif %}
    </div>
</div>
{% endblock %}
'''
(ROOT / 'templates' / 'admin' / 'index.html').write_text(INDEX_TPL, encoding='utf-8')
print("OK: wrote templates/admin/index.html (Quick actions + Recent actions)")

# ─────────────────────────────────────────────────────────────────────
# 4. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
css_p = ROOT / 'static' / 'css' / 'admin-custom.css'
idx_p = ROOT / 'templates' / 'admin' / 'index.html'
bs_p = ROOT / 'templates' / 'admin' / 'base_site.html'

css = css_p.read_text(encoding='utf-8')
print("admin-custom.css exists        :", css_p.exists())
print("css: light brown theme         :", '--primary: #b5763a' in css)
print("css: dark cyan theme           :", '--primary: #163a5f' in css and '#38bdf8' in css)
print("css: quick actions block       :", '.tec-quick-grid' in css)
print("css: pill buttons              :", 'border-radius: 999px' in css)
print("css: mobile sticky submit row  :", 'position: sticky' in css)
print("base_site has fonts            :", 'Space+Grotesk' in bs_p.read_text(encoding='utf-8'))
print("base_site has admin-custom css :", 'admin-custom.css' in bs_p.read_text(encoding='utf-8'))
print("index.html exists              :", idx_p.exists())
idx = idx_p.read_text(encoding='utf-8')
print("index: quick actions           :", 'tec-quick-grid' in idx)
print("index: app_list include        :", 'admin/app_list.html' in idx)
print("index: recent actions          :", 'get_admin_log' in idx)
print("\n=== DONE ===")
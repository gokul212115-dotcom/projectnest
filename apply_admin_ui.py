"""apply_admin_ui.py - branded mobile-friendly admin login + admin-wide mobile tweaks."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

(ROOT / 'templates' / 'admin').mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────────────────────────────
# 1. templates/admin/login.html
# ─────────────────────────────────────────────────────────────────────
LOGIN_TPL = r'''{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
    <meta name="robots" content="noindex, nofollow">
    <title>Admin sign in — TechErrorClear</title>
    <link rel="icon" href="{% static 'img/tec-logo.jpg' %}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{% static 'css/admin-login.css' %}">
</head>
<body>
    <main class="login-shell">
        <div class="login-card">
            <a class="login-brand" href="/">
                <img src="{% static 'img/tec-logo.jpg' %}" alt="TechErrorClear" width="56" height="56">
                <span>
                    <strong>TechErrorClear</strong>
                    <small>Admin sign in</small>
                </span>
            </a>

            {% if form.non_field_errors %}
                <div class="login-error" role="alert">
                    {% for error in form.non_field_errors %}<p>{{ error }}</p>{% endfor %}
                </div>
            {% endif %}

            <form method="post" action="{% url 'admin:login' %}" novalidate>
                {% csrf_token %}
                <input type="hidden" name="next" value="{{ next|default:'/admin/' }}">

                <div class="login-field">
                    <label for="id_username">Username</label>
                    <input type="text" name="username" id="id_username"
                           value="{{ form.username.value|default:'' }}"
                           autocomplete="username" autocapitalize="none"
                           autocorrect="off" spellcheck="false" autofocus required>
                    {{ form.username.errors }}
                </div>

                <div class="login-field">
                    <label for="id_password">Password</label>
                    <input type="password" name="password" id="id_password"
                           autocomplete="current-password" required>
                    {{ form.password.errors }}
                </div>

                <button class="login-btn" type="submit">Sign in</button>
            </form>

            <div class="login-foot">
                <a href="/">&larr; Back to site</a>
                <span>Secure admin area</span>
            </div>
        </div>
    </main>
</body>
</html>
'''
(ROOT / 'templates' / 'admin' / 'login.html').write_text(LOGIN_TPL, encoding='utf-8')
print("OK: wrote templates/admin/login.html")

# ─────────────────────────────────────────────────────────────────────
# 2. templates/admin/base_site.html
# ─────────────────────────────────────────────────────────────────────
BASE_SITE = r'''{% extends "admin/base.html" %}
{% load static %}

{% block title %}{% if subtitle %}{{ subtitle }} | {% endif %}{{ title }} | TechErrorClear admin{% endblock %}

{% block extrastyle %}{{ block.super }}
    <link rel="icon" href="{% static 'img/tec-logo.jpg' %}">
    <link rel="stylesheet" href="{% static 'css/admin-custom.css' %}">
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
print("OK: wrote templates/admin/base_site.html")

# ─────────────────────────────────────────────────────────────────────
# 3. static/css/admin-login.css
# ─────────────────────────────────────────────────────────────────────
LOGIN_CSS = r''':root {
    --bg: #fbf8f4;
    --surface: #ffffff;
    --ink: #17171a;
    --ink-soft: #3b3a38;
    --muted: #6d6a65;
    --accent: #b5763a;
    --accent-strong: #8f5a26;
    --accent-soft: #f3e6d7;
    --border: #e7e1d8;
    --danger: #b3392f;
}

* { box-sizing: border-box; }
html, body { height: 100%; }

body {
    margin: 0;
    min-height: 100vh;
    min-height: 100dvh;
    display: grid;
    place-items: center;
    padding: 1.25rem;
    background: radial-gradient(1100px 550px at 50% -10%, #f3e6d7 0%, #fbf8f4 55%, #f7f1e8 100%);
    font-family: "Space Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: var(--ink);
    -webkit-font-smoothing: antialiased;
}

.login-shell { width: 100%; max-width: 400px; }

.login-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.75rem 1.5rem;
    box-shadow: 0 20px 50px rgba(23, 23, 26, .12), 0 2px 8px rgba(23, 23, 26, .05);
}

.login-brand {
    display: flex;
    align-items: center;
    gap: .85rem;
    margin-bottom: 1.5rem;
    text-decoration: none;
    color: inherit;
}
.login-brand img {
    width: 56px;
    height: 56px;
    border-radius: 12px;
    display: block;
    flex: 0 0 56px;
}
.login-brand strong {
    display: block;
    font-family: "Sora", sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
    letter-spacing: -.02em;
    color: var(--ink);
}
.login-brand small {
    display: block;
    font-size: .8125rem;
    color: var(--muted);
}

.login-error {
    background: #fdf0ef;
    border: 1px solid #f0c9c5;
    color: var(--danger);
    border-radius: 10px;
    padding: .8rem .9rem;
    font-size: .875rem;
    margin-bottom: 1.1rem;
}
.login-error p { margin: 0; }

.login-field { margin-bottom: 1.1rem; }
.login-field label {
    display: block;
    font-size: .8125rem;
    font-weight: 600;
    color: var(--ink-soft);
    margin-bottom: .4rem;
}
.login-field input {
    width: 100%;
    height: 48px;
    padding: 0 .95rem;
    font-size: 16px;              /* 16px stops iOS auto-zoom on focus */
    font-family: inherit;
    color: var(--ink);
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 10px;
    transition: border-color .2s, box-shadow .2s, background-color .2s;
}
.login-field input:focus {
    outline: none;
    background: var(--surface);
    border-color: var(--accent);
    box-shadow: 0 0 0 3px rgba(181, 118, 58, .18);
}

.errorlist {
    list-style: none;
    margin: .4rem 0 0;
    padding: 0;
    color: var(--danger);
    font-size: .8125rem;
}
.errorlist li { margin: 0; }

.login-btn {
    width: 100%;
    height: 50px;
    border: 0;
    border-radius: 999px;
    background: var(--accent);
    color: #fff;
    font-family: inherit;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: background-color .2s, transform .1s;
    box-shadow: 0 6px 18px rgba(181, 118, 58, .28);
}
.login-btn:hover { background: var(--accent-strong); }
.login-btn:active { transform: translateY(1px); }

.login-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    margin-top: 1.25rem;
    font-size: .8125rem;
    color: var(--muted);
}
.login-foot a { color: var(--accent-strong); text-decoration: none; }
.login-foot a:hover { text-decoration: underline; }

@media (max-width: 380px) {
    .login-card { padding: 1.5rem 1.15rem; }
    .login-foot { flex-direction: column; align-items: flex-start; gap: .35rem; }
}
'''
(ROOT / 'static' / 'css' / 'admin-login.css').write_text(LOGIN_CSS, encoding='utf-8')
print("OK: wrote static/css/admin-login.css")

# ─────────────────────────────────────────────────────────────────────
# 4. static/css/admin-custom.css — admin-wide mobile tweaks
# ─────────────────────────────────────────────────────────────────────
ADMIN_CSS = r'''/* Admin-wide mobile-friendly tweaks */

#header {
    flex-wrap: wrap;
    row-gap: .5rem;
}
#branding img { vertical-align: middle; }

@media (max-width: 767px) {
    /* 16px stops iOS Safari from zooming when a field is focused */
    input, select, textarea { font-size: 16px !important; }

    /* Bigger touch targets for buttons */
    .submit-row input,
    .submit-row a.deletelink,
    input[type="submit"],
    input[type="button"],
    button { min-height: 44px; }

    #header { padding: .75rem 1rem; }
    #branding h1, #site-name a { font-size: 1.05rem; }

    /* Tables scroll horizontally rather than squeeze */
    .results { overflow-x: auto; }
}
'''
(ROOT / 'static' / 'css' / 'admin-custom.css').write_text(ADMIN_CSS, encoding='utf-8')
print("OK: wrote static/css/admin-custom.css")

# ─────────────────────────────────────────────────────────────────────
# 5. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
login_p = ROOT / 'templates' / 'admin' / 'login.html'
base_p = ROOT / 'templates' / 'admin' / 'base_site.html'
print("admin/login.html exists          :", login_p.exists())
print("admin/base_site.html exists      :", base_p.exists())
print("login.html has csrf_token        :", '{% csrf_token %}' in login_p.read_text(encoding='utf-8'))
print("login.html has username field    :", 'name="username"' in login_p.read_text(encoding='utf-8'))
print("login.html has next hidden       :", 'name="next"' in login_p.read_text(encoding='utf-8'))
print("login.html has viewport meta     :", 'name="viewport"' in login_p.read_text(encoding='utf-8'))
print("admin-login.css exists           :", (ROOT / 'static' / 'css' / 'admin-login.css').exists())
print("admin-custom.css exists          :", (ROOT / 'static' / 'css' / 'admin-custom.css').exists())
print("base_site references tec-logo    :", 'tec-logo.jpg' in base_p.read_text(encoding='utf-8'))
print("base_site references custom css  :", 'admin-custom.css' in base_p.read_text(encoding='utf-8'))
print("\n=== DONE ===")
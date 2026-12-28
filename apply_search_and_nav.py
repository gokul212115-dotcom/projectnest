"""apply_search_and_nav.py - header search bar + /search/ results page + mobile nav UX improvements."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ─────────────────────────────────────────────────────────────────────
# 1. templates/business/search.html
# ─────────────────────────────────────────────────────────────────────
SEARCH_TPL = r'''{% extends "business/base.html" %}
{% load static %}

{% block robots %}<meta name="robots" content="noindex, follow">{% endblock %}
{% block title %}{% if q %}Search: {{ q }} | {{ profile.name }}{% else %}Search | {{ profile.name }}{% endif %}{% endblock %}
{% block meta_description %}Search TechErrorClear for services, guides and pages.{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Search</p>
        <h1 class="page-title">{% if q %}Results for "{{ q }}"{% else %}Search the site{% endif %}</h1>
        <form class="search-page-form" action="{% url 'business:search' %}" method="get" role="search">
            <input type="search" name="q" value="{{ q }}" placeholder="Search services, guides, pages..." aria-label="Search site">
            <button class="btn btn-primary" type="submit">Search</button>
        </form>
    </div>
</section>

<section class="section">
    <div class="container">
        {% if q %}
            {% if total %}
                <p class="section-text" style="margin-bottom:2rem;">{{ total }} result{{ total|pluralize }} for "{{ q }}".</p>

                {% if services %}
                    <h2 class="section-title">Services</h2>
                    <div class="grid grid-2" style="margin-bottom:2.5rem;">
                        {% for s in services %}
                            <article class="card">
                                <div class="card-body">
                                    <h3 class="card-title"><a href="{% url 'business:service_detail' s.slug %}" style="color:inherit;text-decoration:none;">{{ s.title }}</a></h3>
                                    <p class="card-text">{{ s.description|truncatewords:20 }}</p>
                                    <a class="btn btn-outline btn-sm" href="{% url 'business:service_detail' s.slug %}">View details</a>
                                </div>
                            </article>
                        {% endfor %}
                    </div>
                {% endif %}

                {% if posts %}
                    <h2 class="section-title">Guides</h2>
                    <div class="grid grid-2" style="margin-bottom:2.5rem;">
                        {% for p in posts %}
                            <article class="card">
                                <div class="card-body">
                                    {% if p.category %}<p class="eyebrow" style="margin-bottom:.25rem;">{{ p.category }}</p>{% endif %}
                                    <h3 class="card-title"><a href="{% url 'business:blog_detail' p.slug %}" style="color:inherit;text-decoration:none;">{{ p.title }}</a></h3>
                                    <p class="card-text">{{ p.excerpt|truncatewords:20 }}</p>
                                    <a class="btn btn-outline btn-sm" href="{% url 'business:blog_detail' p.slug %}">Read guide</a>
                                </div>
                            </article>
                        {% endfor %}
                    </div>
                {% endif %}

                {% if pages %}
                    <h2 class="section-title">Pages</h2>
                    <div class="grid grid-2">
                        {% for pg in pages %}
                            <article class="card">
                                <div class="card-body">
                                    <h3 class="card-title"><a href="{{ pg.url }}" style="color:inherit;text-decoration:none;">{{ pg.title }}</a></h3>
                                    <p class="card-text">{{ pg.desc }}</p>
                                </div>
                            </article>
                        {% endfor %}
                    </div>
                {% endif %}
            {% else %}
                <p class="empty-state">No results for "{{ q }}". Try a different term - for example "mini project", "web app", "report", "viva" or "Pondicherry".</p>
            {% endif %}
        {% else %}
            <p class="empty-state">Type a keyword above - for example "mini project", "web app", "report", "viva" or "Pondicherry".</p>
        {% endif %}
    </div>
</section>

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Need help choosing?</h2>
            <p class="cta-text">Tell us your topic and deadline - we reply within one business day.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
    </div>
</section>

{% endblock %}
'''
(ROOT / 'templates/business/search.html').write_text(SEARCH_TPL, encoding='utf-8')
print("OK: wrote templates/business/search.html")

# ─────────────────────────────────────────────────────────────────────
# 2. business/views.py - Q import + search view
# ─────────────────────────────────────────────────────────────────────
views_path = ROOT / 'business/views.py'
v = views_path.read_text(encoding='utf-8')

if 'from django.db.models import Avg, Q' not in v:
    if 'from django.db.models import Avg' in v:
        v = v.replace('from django.db.models import Avg', 'from django.db.models import Avg, Q', 1)
        print("OK: added Q to models import")
    elif 'from django.db.models import' in v:
        line = [l for l in v.splitlines() if l.startswith('from django.db.models import')][0]
        if 'Q' not in line:
            v = v.replace(line, line + ', Q', 1)
            print("OK: added Q to models import (fallback)")
    else:
        print("! models import line not found - add: from django.db.models import Q")

if 'def search(request):' not in v:
    v = v.rstrip() + '''

def search(request):
    q = (request.GET.get('q') or '').strip()
    services = []
    posts = []
    pages = []

    if q:
        services = list(
            Service.objects.filter(is_active=True)
            .filter(Q(title__icontains=q) | Q(description__icontains=q) | Q(slug__icontains=q))
            .order_by('order', 'id')[:12]
        )
        posts = list(
            Post.objects.filter(published=True)
            .filter(Q(title__icontains=q) | Q(excerpt__icontains=q) |
                    Q(intro_html__icontains=q) | Q(category__icontains=q))
            .order_by('order', '-created_at')[:12]
        )
        page_defs = [
            ('home', 'Home', 'TechErrorClear project center and software studio in Pondicherry'),
            ('about', 'About', 'Our story, mission and studio details'),
            ('services', 'Services', 'All services and pricing'),
            ('gallery', 'Gallery', 'Selected work and project screenshots'),
            ('reviews', 'Reviews', 'Client reviews'),
            ('booking', 'Book a project', 'Request a project form'),
            ('blog_list', 'Blog', 'Guides for students and small businesses'),
            ('project_center_pondicherry', 'Project center in Pondicherry', 'Project center services in Pondicherry'),
            ('project_center_villianur', 'Project center in Villianur', 'Project center services in Villianur'),
        ]
        ql = q.lower()
        for name, title, desc in page_defs:
            if ql in title.lower() or ql in desc.lower():
                try:
                    url = reverse('business:' + name)
                except Exception:
                    url = '/'
                pages.append({'url': url, 'title': title, 'desc': desc})

    return render(request, 'business/search.html', {
        'q': q,
        'services': services,
        'posts': posts,
        'pages': pages,
        'total': len(services) + len(posts) + len(pages),
    })
'''
    views_path.write_text(v, encoding='utf-8')
    print("OK: added search view to business/views.py")
else:
    print("OK: search view already present")

# ─────────────────────────────────────────────────────────────────────
# 3. business/urls.py - add /search/ route
# ─────────────────────────────────────────────────────────────────────
urls_path = ROOT / 'business/urls.py'
u = urls_path.read_text(encoding='utf-8')

if "name='search'" not in u:
    lines = u.splitlines()
    out = []
    inserted = False
    for line in lines:
        out.append(line)
        if (not inserted) and "path('blog/<slug:slug>/'" in line and 'blog_detail' in line:
            out.append("    path('search/', views.search, name='search'),")
            inserted = True
    if inserted:
        u = "\n".join(out) + "\n"
    else:
        idx = u.rfind(']')
        if idx != -1:
            u = u[:idx] + "    path('search/', views.search, name='search'),\n]" + u[idx+1:]
            inserted = True
    urls_path.write_text(u, encoding='utf-8')
    print("OK: added /search/ route" if inserted else "! Could not add /search/ route - add manually")
else:
    print("OK: /search/ route already present")

# ─────────────────────────────────────────────────────────────────────
# 4. templates/business/base.html
#    - search form before nav CTA
#    - wrap robots meta in a block (so search page can noindex)
#    - WebSite SearchAction JSON-LD before </head>
# ─────────────────────────────────────────────────────────────────────
base_path = ROOT / 'templates/business/base.html'
base = base_path.read_text(encoding='utf-8')
base_changed = False

if 'nav-search' not in base:
    form_lines = [
        '                <form class="nav-search" action="{% url \'business:search\' %}" method="get" role="search">',
        '                    <input type="search" name="q" placeholder="Search..." aria-label="Search site" value="{{ request.GET.q|default:\'\' }}">',
        '                    <button type="submit" aria-label="Search">',
        '                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
        '                    </button>',
        '                </form>',
    ]
    lines = base.splitlines()
    out = []
    inserted = False
    for line in lines:
        if (not inserted) and 'nav-cta' in line and 'booking' in line:
            out.extend(form_lines)
            inserted = True
        out.append(line)
    if inserted:
        base = "\n".join(out) + "\n"
        base_changed = True
        print("OK: inserted nav-search form before nav CTA")
    else:
        print("! nav-cta line not found in base.html - search form not inserted")
else:
    print("OK: nav-search form already present")

if '<meta name="robots" content="index, follow">' in base and '{% block robots %}' not in base:
    base = base.replace(
        '<meta name="robots" content="index, follow">',
        '{% block robots %}<meta name="robots" content="index, follow">{% endblock %}',
        1
    )
    base_changed = True
    print("OK: wrapped robots meta in block")
else:
    print("OK: robots block present (or meta not found)")

if 'SearchAction' not in base:
    website_jsonld = '''
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "WebSite",
      "name": "{{ profile.name|escapejs }}",
      "url": "https://techerrorclear.com/",
      "potentialAction": {
        "@type": "SearchAction",
        "target": "https://techerrorclear.com/search/?q={search_term_string}",
        "query-input": "required name=search_term_string"
      }
    }
    </script>
'''
    if '</head>' in base:
        base = base.replace('</head>', website_jsonld + '\n</head>', 1)
        base_changed = True
        print("OK: added WebSite SearchAction JSON-LD")
    else:
        print("! </head> not found - SearchAction JSON-LD not added")
else:
    print("OK: SearchAction JSON-LD already present")

if base_changed:
    base_path.write_text(base, encoding='utf-8')

# ─────────────────────────────────────────────────────────────────────
# 5. static/css/style.css - search + mobile nav improvements
# ─────────────────────────────────────────────────────────────────────
css_path = ROOT / 'static/css/style.css'
css = css_path.read_text(encoding='utf-8')

if '.nav-search' not in css:
    css = css.rstrip() + '''

/* -- Site search (header form + results page) -- */
.nav-search { display: flex; align-items: center; gap: .35rem; }
.nav-search input {
    width: 150px; padding: .5rem .8rem;
    border: 1px solid var(--border); border-radius: 999px;
    background: var(--surface); font: inherit; font-size: .875rem; color: var(--ink);
}
.nav-search input:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px rgba(181,118,58,.18); }
.nav-search button {
    display: grid; place-items: center;
    width: 36px; height: 36px; flex: 0 0 36px;
    border: 1px solid var(--border); border-radius: 50%;
    background: var(--surface); color: var(--ink-soft); cursor: pointer;
    transition: border-color .2s var(--ease), color .2s var(--ease);
}
.nav-search button:hover { border-color: var(--accent); color: var(--accent-strong); }

@media (max-width: 1120px) and (min-width: 901px) {
    .nav-list { gap: 1rem; }
    .site-nav { gap: 1rem; }
    .nav-search input { width: 110px; }
}

.search-page-form { display: flex; gap: .5rem; max-width: 560px; margin-top: 1.25rem; }
.search-page-form input {
    flex: 1; padding: .8rem 1rem;
    border: 1px solid var(--border); border-radius: 999px;
    background: var(--surface); font: inherit; font-size: 1rem; color: var(--ink);
}
.search-page-form input:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px rgba(181,118,58,.18); }

/* -- Mobile nav improvements -- */
@media (max-width: 900px) {
    .nav-toggle {
        width: auto; height: auto; min-height: 48px;
        padding: 8px 12px 6px; align-items: center; border-radius: 10px;
    }
    .nav-toggle-bar { width: 22px; }
    .nav-toggle::after {
        content: "Menu"; margin-top: 3px;
        font-size: .6875rem; font-weight: 700; letter-spacing: .05em;
        text-transform: uppercase; color: var(--ink-soft); text-align: center;
    }
    body.nav-open .nav-toggle::after { content: "Close"; }

    body.nav-open { overflow: hidden; }
    body.nav-open::before {
        content: ""; position: fixed; inset: var(--header-h) 0 0 0;
        background: rgba(18, 18, 20, .38); z-index: 45;
    }

    .nav-link.is-active {
        color: var(--accent-strong); font-weight: 700;
        background: var(--accent-soft); border-radius: 8px;
        padding-left: .75rem; padding-right: .75rem;
    }

    .nav-search { width: 100%; margin-top: 1.1rem; }
    .nav-search input { flex: 1; width: auto; padding: .75rem 1rem; font-size: 1rem; }
    .nav-search button { width: 44px; height: 44px; flex-basis: 44px; }

    .nav-cta { margin-top: 1.1rem; }
}
'''
    css_path.write_text(css, encoding='utf-8')
    print("OK: appended search + mobile nav CSS to style.css")
else:
    print("OK: search CSS already present")

# ─────────────────────────────────────────────────────────────────────
# 6. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
print("search.html exists        :", (ROOT / 'templates/business/search.html').exists())
v2 = (ROOT / 'business/views.py').read_text(encoding='utf-8')
print("views: search function    :", 'def search(request):' in v2)
print("views: Q imported         :", ('Avg, Q' in v2) or (', Q' in v2))
u2 = (ROOT / 'business/urls.py').read_text(encoding='utf-8')
print("urls: search route        :", "name='search'" in u2)
b2 = (ROOT / 'templates/business/base.html').read_text(encoding='utf-8')
print("base: nav-search form     :", 'nav-search' in b2)
print("base: robots block        :", '{% block robots %}' in b2)
print("base: SearchAction JSON-LD:", 'SearchAction' in b2)
c2 = (ROOT / 'static/css/style.css').read_text(encoding='utf-8')
print("css: nav-search styles    :", '.nav-search' in c2)
print("css: search page form     :", '.search-page-form' in c2)
print("css: mobile toggle label  :", 'body.nav-open .nav-toggle::after' in c2)
print("\n=== DONE ===")
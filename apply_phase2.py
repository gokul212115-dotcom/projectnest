"""apply_phase2.py — adds Villianur + Pondicherry project-center landing pages."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ─────────────────────────────────────────────────────────────
# 1. templates/business/location.html
# ─────────────────────────────────────────────────────────────
location_html = r'''{% extends "business/base.html" %}
{% load static %}

{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}{{ meta_description }}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">{{ eyebrow }}</p>
        <h1 class="page-title">{{ heading }}</h1>
        <p class="page-text">{{ subheading }}</p>
    </div>
</section>

<section class="section">
    <div class="container">
        <div class="prose" style="max-width: 720px; margin-inline: auto;">
            {{ intro_html|safe }}

            <h2 class="section-title" style="margin-top: 2.5rem;">{{ local_heading }}</h2>
            {{ local_html|safe }}

            <h2 class="section-title" style="margin-top: 2.5rem;">What we build for {{ location_name }} students</h2>
            <ul>
                <li><strong>Mini projects</strong> - from ₹4,500, delivered in 2-3 weeks with source code, setup guide and a short report.</li>
                <li><strong>Full projects</strong> - from ₹9,500, with complete documentation, presentation slides and viva/demo support.</li>
                <li><strong>Web applications</strong> - from ₹12,000, built with Django, React or plain HTML/CSS/JS.</li>
                <li><strong>Mobile apps</strong> - from ₹15,000, cross-platform Android/iOS.</li>
                <li><strong>Documentation &amp; report</strong> - from ₹1,500, ready to submit.</li>
            </ul>

            <h2 class="section-title" style="margin-top: 2.5rem;">FAQs from {{ location_name }}</h2>
            {{ faq_html|safe }}
        </div>

        <div style="text-align: center; margin-top: 2.5rem;">
            <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
            <a class="btn btn-outline" href="{% url 'business:services' %}">See all services</a>
        </div>
    </div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "TechErrorClear",
  "url": "https://techerrorclear.com{{ request.path }}",
  "telephone": "{{ profile.phone_href|escapejs }}",
  "areaServed": [
    {"@type": "City", "name": "{{ location_name }}"},
    {"@type": "City", "name": "Pondicherry"},
    {"@type": "City", "name": "Chennai"}
  ],
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Pondicherry",
    "addressRegion": "Puducherry",
    "postalCode": "605110",
    "addressCountry": "IN"
  },
  "openingHours": "Mo-Su 08:00-16:00",
  "priceRange": "₹₹"
}
</script>

{% endblock %}
'''
(ROOT / 'templates/business/location.html').write_text(location_html, encoding='utf-8')
print("✓ Wrote templates/business/location.html")

# ─────────────────────────────────────────────────────────────
# 2. business/views.py — append two location views
# ─────────────────────────────────────────────────────────────
views_path = ROOT / 'business/views.py'
views_content = views_path.read_text(encoding='utf-8')

if 'def project_center_villianur' in views_content:
    print("✓ views.py already has location views - skipping")
else:
    views_append = r'''

def project_center_villianur(request):
    context = {
        'page_title': 'Project Center in Villianur | TechErrorClear',
        'meta_description': 'TechErrorClear is a project center serving Villianur, Pondicherry. Mini projects from ₹4,500, full projects from ₹9,500, web apps and mobile apps. Viva support included.',
        'eyebrow': 'Serving Villianur',
        'heading': 'Project Center in Villianur',
        'subheading': 'TechErrorClear builds working software projects for students and small businesses in Villianur and nearby areas.',
        'location_name': 'Villianur',
        'local_heading': 'About Villianur and how we serve it',
        'intro_html': (
            '<p>Villianur is a commune panchayat and taluk headquarters in the Puducherry district, '
            'situated about 8 km from Pondicherry bus station. Many students from Villianur study at '
            'colleges in Pondicherry and need project support that is close, affordable and reliable.</p>'
            '<p>TechErrorClear is a home-based project center in Pondicherry that serves Villianur '
            'students and businesses. You do not need to travel into the city centre - most work is '
            'handled remotely, and we are available for in-person discussions in the Villianur area '
            'by appointment.</p>'
        ),
        'local_html': (
            '<p>We are located about 15-20 minutes from Villianur bus stand and Villianur railway station, '
            'near the Puducherry-Villupuram road. Landmarks nearby include the Varadaraja Perumal Temple '
            '(about 500 m from Villianur bus stop) and the Singiri Koil. If you are coming from Villianur, '
            'the easiest route is via the Puducherry-Villupuram road towards Pondicherry.</p>'
            '<p>Students from Villianur often need mini projects for academic submissions, full projects '
            'with documentation, and viva/demo support. We deliver source code, a setup guide and a short '
            'report - so you can run the project on your own laptop and explain it confidently during '
            'your review.</p>'
        ),
        'faq_html': (
            '<p><strong>Do you meet in person in Villianur?</strong> Yes, by appointment. Most communication '
            'is via WhatsApp or email, and we can arrange a meeting in the Villianur area when needed.</p>'
            '<p><strong>How long does a mini project take?</strong> Usually 2-3 weeks, depending on scope.</p>'
            '<p><strong>What is included?</strong> Source code, setup guide, README and a short report. '
            'Viva/demo support is included on request.</p>'
        ),
    }
    return render(request, 'business/location.html', context)


def project_center_pondicherry(request):
    context = {
        'page_title': 'Best Project Center in Pondicherry | TechErrorClear',
        'meta_description': 'Looking for a project center in Pondicherry? TechErrorClear builds mini projects, full projects, web apps and mobile apps with source code, documentation and viva support. From ₹4,500.',
        'eyebrow': 'Project center in Pondicherry',
        'heading': 'Project Center in Pondicherry',
        'subheading': 'TechErrorClear is a home-based project center in Pondicherry - clean code, honest pricing and working deliverables.',
        'location_name': 'Pondicherry',
        'local_heading': 'Why students in Pondicherry choose TechErrorClear',
        'intro_html': (
            '<p>Pondicherry has a large student population across engineering, arts and science colleges. '
            'Project work is a mandatory part of many courses, and students often need a project center '
            'that delivers working code - not just a report.</p>'
            '<p>TechErrorClear is a home-based studio in Pondicherry that focuses on one project at a time. '
            'We do not run a walk-in shop; we work closely with each student or small business to make sure '
            'the project runs, the documentation is complete, and the viva preparation is solid.</p>'
        ),
        'local_html': (
            '<p>We serve students from colleges across Pondicherry, including areas near the New Bus Stand, '
            'Thattanchavadi, Reddiarpalayam and Villianur. Because we are home-based, most work is handled '
            'remotely - you share your requirements, we build in milestones, and you review progress '
            'before delivery.</p>'
            '<p>If you need to meet in person, we can arrange a convenient location in Pondicherry by '
            'appointment. The advantage of a small studio is direct communication: you talk to the person '
            'building your project, not a sales team.</p>'
        ),
        'faq_html': (
            '<p><strong>What makes TechErrorClear different from other project centers?</strong> We focus on '
            'working code and honest scope. You know what you are getting before we start.</p>'
            '<p><strong>Do you provide documentation?</strong> Yes - full projects include a report, '
            'diagrams and presentation slides.</p>'
            '<p><strong>Can you help with viva?</strong> Yes, viva/demo support is included on request.</p>'
        ),
    }
    return render(request, 'business/location.html', context)
'''
    views_content = views_content.rstrip() + views_append
    views_path.write_text(views_content, encoding='utf-8')
    print("✓ Appended location views to business/views.py")

# ─────────────────────────────────────────────────────────────
# 3. business/urls.py — add 2 routes
# ─────────────────────────────────────────────────────────────
urls_path = ROOT / 'business/urls.py'
urls_content = urls_path.read_text(encoding='utf-8')

if 'project-center-villianur' in urls_content:
    print("✓ urls.py already has location routes - skipping")
else:
    old_tail = "    path('reviews/thank-you/', views.review_thank_you, name='review_thank_you'),\n]"
    new_tail = (
        "    path('reviews/thank-you/', views.review_thank_you, name='review_thank_you'),\n"
        "    path('project-center-villianur/', views.project_center_villianur, name='project_center_villianur'),\n"
        "    path('project-center-pondicherry/', views.project_center_pondicherry, name='project_center_pondicherry'),\n"
        "]"
    )
    if old_tail in urls_content:
        urls_content = urls_content.replace(old_tail, new_tail)
        urls_path.write_text(urls_content, encoding='utf-8')
        print("✓ Added location routes to business/urls.py")
    else:
        print("! Could not find expected tail in urls.py — check manually")

# ─────────────────────────────────────────────────────────────
# 4. business/sitemaps.py — rewrite with 8 routes + lastmod
# ─────────────────────────────────────────────────────────────
sitemaps_content = r'''from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.utils import timezone


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return [
            'business:home',
            'business:about',
            'business:services',
            'business:gallery',
            'business:reviews',
            'business:booking',
            'business:project_center_villianur',
            'business:project_center_pondicherry',
        ]

    def location(self, item):
        return reverse(item)

    def lastmod(self, item):
        return timezone.now()
'''
(ROOT / 'business/sitemaps.py').write_text(sitemaps_content, encoding='utf-8')
print("✓ Updated business/sitemaps.py")

# ─────────────────────────────────────────────────────────────
# 5. templates/business/base.html — footer internal links
# ─────────────────────────────────────────────────────────────
base_path = ROOT / 'templates/business/base.html'
base_content = base_path.read_text(encoding='utf-8')

if 'project_center_villianur' in base_content:
    print("✓ base.html already has location footer links - skipping")
else:
    old_link = '''<li><a href="{% url 'business:booking' %}">Book a project</a></li>'''
    new_links = (
        '''<li><a href="{% url 'business:booking' %}">Book a project</a></li>\n'''
        '''                    <li><a href="{% url 'business:project_center_pondicherry' %}">Project center in Pondicherry</a></li>\n'''
        '''                    <li><a href="{% url 'business:project_center_villianur' %}">Project center in Villianur</a></li>'''
    )
    if old_link in base_content:
        base_content = base_content.replace(old_link, new_links)
        base_path.write_text(base_content, encoding='utf-8')
        print("✓ Added footer internal links to base.html")
    else:
        print("! Could not find booking link in base.html footer — check manually")

# ─────────────────────────────────────────────────────────────
# 6. Verify
# ─────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
print("location.html exists       :", (ROOT / 'templates/business/location.html').exists())
views = (ROOT / 'business/views.py').read_text(encoding='utf-8')
print("views: villianur function  :", 'def project_center_villianur' in views)
print("views: pondicherry function:", 'def project_center_pondicherry' in views)
urls = (ROOT / 'business/urls.py').read_text(encoding='utf-8')
print("urls: villianur route      :", 'project-center-villianur' in urls)
print("urls: pondicherry route    :", 'project-center-pondicherry' in urls)
sm = (ROOT / 'business/sitemaps.py').read_text(encoding='utf-8')
print("sitemap routes             :", sm.count("'business:"))
base = (ROOT / 'templates/business/base.html').read_text(encoding='utf-8')
print("base.html footer links     :", base.count('project_center_'))

print("\n=== DONE ===")
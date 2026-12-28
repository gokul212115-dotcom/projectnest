"""apply_blog.py - structured blog (guides) with Post model, seeded content, templates, sitemap."""
from pathlib import Path
import sys
import re

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ─────────────────────────────────────────────────────────────────────
# 1. Post model — append to business/models.py
# ─────────────────────────────────────────────────────────────────────
models_path = ROOT / 'business' / 'models.py'
models_src = models_path.read_text(encoding='utf-8')

if 'class Post(models.Model)' not in models_src:
    models_src = models_src.rstrip() + '''

class Post(models.Model):
    """Structured guide / blog post — sections, checklist, steps, FAQs."""
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.CharField(max_length=60, blank=True)
    excerpt = models.TextField(blank=True)
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=300, blank=True)
    intro_html = models.TextField(blank=True)
    sections = models.JSONField(default=list, blank=True)
    checklist_title = models.CharField(max_length=120, blank=True)
    checklist = models.JSONField(default=list, blank=True)
    steps = models.JSONField(default=list, blank=True)
    faqs = models.JSONField(default=list, blank=True)
    cover_image = models.ImageField(upload_to='blog/', blank=True, null=True)
    published = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title
'''
    models_path.write_text(models_src, encoding='utf-8')
    print("OK: appended Post model to business/models.py")
else:
    print("OK: Post model already present")

# ─────────────────────────────────────────────────────────────────────
# 2. Initial post data (structured guides)
# ─────────────────────────────────────────────────────────────────────
POSTS = [
    {
        "title": "How to choose a mini project topic that actually gets approved",
        "slug": "how-to-choose-mini-project-topic",
        "category": "Student guide",
        "excerpt": "A practical checklist for picking a mini project topic your guide will approve - scope, data, demoability and effort.",
        "meta_title": "How to Choose a Mini Project Topic | Guide for Pondicherry Students | TechErrorClear",
        "meta_description": "How to pick a mini project topic your guide will approve: scope, data availability, demoability and effort. Practical checklist from TechErrorClear, Pondicherry.",
        "intro_html": (
            "<p>Picking a mini project topic is harder than building it. The wrong topic gets "
            "rejected by your guide, or turns out too large to finish in three weeks.</p>"
            "<p>This guide walks through what makes a topic approvable: a specific problem, data "
            "you can actually collect, a demo you can show, and a scope that fits the timeline. "
            "It is written for students in Pondicherry and nearby colleges, but the same rules "
            "apply anywhere.</p>"
        ),
        "sections": [
            {
                "heading": "Start from a problem, not a technology",
                "body_html": (
                    "<p>Guides approve a topic when they can see what problem it solves. Starting "
                    "with \"I want to use Django\" usually leads to a vague topic. Starting with "
                    "\"attendance in our department is taken on paper\" gives you something concrete.</p>"
                    "<ul>"
                    "<li><strong>Weak:</strong> \"AI-based system for college\"</li>"
                    "<li><strong>Strong:</strong> \"Attendance tracker for a 40-student class with CSV "
                    "export and a monthly summary\"</li>"
                    "</ul>"
                    "<p>The second topic is narrower, easier to demo and easier to write a report around.</p>"
                ),
            },
            {
                "heading": "Test the topic against three questions",
                "body_html": (
                    "<p>Before you take a topic to your guide, answer these three:</p>"
                    "<ul>"
                    "<li><strong>What data does it use?</strong> Can you get sample data easily - "
                    "or create realistic dummy data yourself?</li>"
                    "<li><strong>What can you show in a 5-minute demo?</strong> A working screen "
                    "or flow is stronger than a concept diagram.</li>"
                    "<li><strong>Can you explain it without notes?</strong> If you cannot explain "
                    "a module, you do not want it in your viva.</li>"
                    "</ul>"
                ),
            },
            {
                "heading": "Red flags that get topics rejected",
                "body_html": (
                    "<p>Some patterns usually come back from guides with a rejection:</p>"
                    "<ul>"
                    "<li>Scope that spans three unrelated modules - e.g. \"college management "
                    "with AI chatbot, fee gateway and hostel allocation\"</li>"
                    "<li>Topics that need data you cannot access - live hospital records, "
                    "internal banking data</li>"
                    "<li>Topics that are a common template with only the name changed</li>"
                    "<li>Research-style topics with no deliverable you can demo</li>"
                    "</ul>"
                    "<p>If the topic has one of these, narrow it before you submit.</p>"
                ),
            },
            {
                "heading": "What a good mini project topic looks like",
                "body_html": (
                    "<p>A good topic reads like a small tool: one user, one task, one output. "
                    "Examples:</p>"
                    "<ul>"
                    "<li>Class attendance tracker with export</li>"
                    "<li>Library book issue and return register for one department</li>"
                    "<li>Expense split tracker for a hostel group</li>"
                    "<li>Stock level viewer for a small shop</li>"
                    "<li>To-do and deadline tracker for a project team</li>"
                    "</ul>"
                ),
            },
        ],
        "checklist_title": "Topic approval checklist",
        "checklist": [
            "The problem fits in one sentence without unrelated modules",
            "You can describe who uses it - a class, a department, a small shop",
            "You know what data it stores and where sample data comes from",
            "There is a clear screen or flow you can demo in 5 minutes",
            "The scope can be finished in 2-3 weeks",
            "It does not need paid APIs or paid data",
            "You can explain every module in your own words",
            "It is not a copied template used as-is",
        ],
        "steps": [
            {"title": "Send us your shortlist", "text": "Share two or three topics you have in mind and your deadline. We tell you which one is realistic for a mini project."},
            {"title": "We check scope and data", "text": "We confirm what data is needed, what can be demoed and how long it will take - before you commit to it."},
            {"title": "We build and document it", "text": "Once the topic is final, we build in milestones with a setup guide and short report."},
        ],
        "faqs": [
            {"q": "Can I pick my own topic?", "a": "Yes - send it to us first. We will tell you whether the scope is realistic for a mini project or needs narrowing."},
            {"q": "What if my guide rejects the topic?", "a": "Most rejections are about scope or missing data. We can help adjust the topic to a narrower version that will be approved."},
            {"q": "Do you help if my college gives a fixed list?", "a": "Yes. Send the list and your deadline - we suggest which options are practical to deliver in the time you have."},
        ],
        "published": True,
        "order": 1,
    },

    {
        "title": "Mini project vs full project: which one do you actually need?",
        "slug": "mini-project-vs-full-project",
        "category": "Student guide",
        "excerpt": "The difference in scope, documentation, timeline and how to pick the format your syllabus asks for.",
        "meta_title": "Mini Project vs Full Project - Which One Do You Need? | TechErrorClear",
        "meta_description": "Mini project or full project? Compare scope, documentation, timeline and how to choose based on your syllabus, credits and viva requirements.",
        "intro_html": (
            "<p>Mini projects and full projects look similar on paper but differ in credits, "
            "documentation and depth. Choosing the wrong format wastes weeks.</p>"
            "<p>Here is the difference in plain terms, and how to decide.</p>"
        ),
        "sections": [
            {
                "heading": "Scope and credit weight",
                "body_html": (
                    "<p>A mini project is one module or one small problem - typically a single-role "
                    "app or a single flow. A full project is multi-module - usually with "
                    "authentication, roles, reports and a formal viva.</p>"
                    "<ul>"
                    "<li><strong>Mini:</strong> one problem, one demo, short report</li>"
                    "<li><strong>Full:</strong> multiple modules, structured report, slides, viva</li>"
                    "</ul>"
                ),
            },
            {
                "heading": "Documentation",
                "body_html": (
                    "<p>A mini project needs a short report (often 10-20 pages) and a setup guide. "
                    "A full project requires a formal report with synopsis, chapters, ER diagram "
                    "and slides - and examiners may check the report against the code.</p>"
                ),
            },
            {
                "heading": "Timeline",
                "body_html": (
                    "<ul>"
                    "<li><strong>Mini:</strong> 2-3 weeks typical</li>"
                    "<li><strong>Full:</strong> 4-6 weeks typical, longer if the stack is unfamiliar</li>"
                    "</ul>"
                ),
            },
            {
                "heading": "How to choose",
                "body_html": (
                    "<p>If your course requires a final-semester project with viva, you need the "
                    "full format. If it is an internal lab assessment, a mini project is enough.</p>"
                ),
            },
        ],
        "checklist_title": "Quick decision checklist",
        "checklist": [
            "Does my syllabus call it a final-year project with viva? -> full",
            "Is it internal / lab assessment? -> mini",
            "Is a PPT required? -> full",
            "Do I need a report longer than 20 pages? -> full",
            "Do I have 2-3 weeks or 4-6 weeks?",
            "Is the scope multi-module with roles? -> full",
        ],
        "steps": [],
        "faqs": [
            {"q": "Can I convert a mini project into a full project later?", "a": "Yes. We can extend a mini project into a full project by adding modules, report and slides - you only pay the difference in scope."},
            {"q": "Does the price include the report?", "a": "Both include a report. Mini includes a short report; full includes a full formatted report and PPT."},
            {"q": "Which is better for placement?", "a": "A full project with clean code and a walkthrough gives you more to talk about in interviews, but a well-explained mini project is fine if your course only needs that."},
        ],
        "published": True,
        "order": 2,
    },

    {
        "title": "7 questions to ask before paying a project center",
        "slug": "questions-before-paying-project-center",
        "category": "Student guide",
        "excerpt": "Most students pay first and only later ask what was included. These seven questions take two minutes and prevent most problems.",
        "meta_title": "7 Questions to Ask Before Paying a Project Center | TechErrorClear",
        "meta_description": "Questions to ask before paying a project center: source code, fixed price, revisions, viva support, delivery guarantee and what a fair quote looks like.",
        "intro_html": (
            "<p>Most students pay a project center and only later ask what was included. "
            "These seven questions take two minutes and prevent most problems.</p>"
        ),
        "sections": [
            {
                "heading": "The seven questions",
                "body_html": (
                    "<ol>"
                    "<li><strong>Will I get the source code, not just a demo?</strong> Ask to see the code structure before paying.</li>"
                    "<li><strong>Can I run it on my own laptop?</strong> Ask for a setup guide and a test run.</li>"
                    "<li><strong>Is the price fixed?</strong> Confirm what is included and what is billed extra.</li>"
                    "<li><strong>How many revision rounds are included?</strong> Write it down.</li>"
                    "<li><strong>What happens if the guide asks for a change?</strong> Confirm how scope changes are handled.</li>"
                    "<li><strong>Who explains the code before viva?</strong> Ask for a walkthrough call.</li>"
                    "<li><strong>What if the code does not run on delivery day?</strong> Confirm the fix window.</li>"
                    "</ol>"
                ),
            },
            {
                "heading": "What a fair quote looks like",
                "body_html": (
                    "<p>A fair quote names the modules, the deliverables and the timeline. If a "
                    "quote is a single number with no scope, ask for a written scope.</p>"
                ),
            },
            {
                "heading": "When to walk away",
                "body_html": (
                    "<ul>"
                    "<li>They will not show any code</li>"
                    "<li>They promise \"any topic in 2 days\"</li>"
                    "<li>No clear scope or deliverables</li>"
                    "<li>They reuse the same demo for every student</li>"
                    "</ul>"
                ),
            },
        ],
        "checklist_title": "Before you pay",
        "checklist": [
            "I have a written scope with modules and deliverables",
            "The price is fixed and includes the report and source code",
            "The delivery timeline is in writing",
            "Revision rounds and fix window are clear",
            "A walkthrough or viva call is included or offered",
            "I have seen sample code or a demo from them",
        ],
        "steps": [],
        "faqs": [
            {"q": "Should I pay the full amount in advance?", "a": "No - a 50% advance and 50% on delivery is standard. Avoid paying 100% before you see the code."},
            {"q": "What documents should I get on delivery?", "a": "Source code, setup guide, README and the report. Full projects should also include the slides."},
            {"q": "What if my college asks for a specific report format?", "a": "Send the template before delivery. Most centers will follow it if they have it in advance."},
        ],
        "published": True,
        "order": 3,
    },

    {
        "title": "Web app or mobile app: which fits your small business?",
        "slug": "web-app-vs-mobile-app-small-business",
        "category": "Business guide",
        "excerpt": "A simple comparison of cost, timeline and use cases - and why most small businesses should start with a web app.",
        "meta_title": "Web App vs Mobile App for Small Business | TechErrorClear",
        "meta_description": "Web app or mobile app for a small business? Compare cost, timeline, offline needs and admin panels - and why starting with a web app is usually the cheaper path.",
        "intro_html": (
            "<p>If you are a small business in Pondicherry deciding between a web app and a "
            "mobile app, the cheaper answer is usually the web app first.</p>"
            "<p>Here is the reasoning.</p>"
        ),
        "sections": [
            {
                "heading": "What each one is good for",
                "body_html": (
                    "<ul>"
                    "<li><strong>Web app:</strong> bookable from any device, easy to update, "
                    "works on desktop and mobile browsers, cheaper to build.</li>"
                    "<li><strong>Mobile app:</strong> best when customers need offline access, "
                    "push notifications or camera/location features; costs more and needs store "
                    "publishing.</li>"
                    "</ul>"
                ),
            },
            {
                "heading": "Cost and timeline",
                "body_html": (
                    "<ul>"
                    "<li>Web app: from ₹12,000; 3-5 weeks</li>"
                    "<li>Mobile app: from ₹15,000; 4-8 weeks</li>"
                    "</ul>"
                ),
            },
            {
                "heading": "Start small",
                "body_html": (
                    "<p>Many businesses start with a booking web app and only build a mobile app "
                    "after the workflow is proven. A web app also gives you an admin panel to "
                    "manage bookings, orders or customers.</p>"
                ),
            },
        ],
        "checklist_title": "Which one fits",
        "checklist": [
            "Do customers need to book or order from a browser? -> web app first",
            "Do they need the app offline? -> mobile app",
            "Do you need push notifications? -> mobile app",
            "Do you want the cheapest path to accept bookings? -> web app",
            "Do you need an admin panel? -> both can, web app is simpler",
            "Is your workflow already proven with a spreadsheet? -> start web",
        ],
        "steps": [],
        "faqs": [
            {"q": "Can I add a mobile app later?", "a": "Yes. A web app with a backend API can be extended into a mobile app later."},
            {"q": "Do I need a domain for a web app?", "a": "You can start on a subdomain or a free host; a custom domain comes later when you are ready."},
            {"q": "Which is cheaper to maintain?", "a": "Web apps are usually cheaper to maintain because you do not have to publish updates through app stores."},
        ],
        "published": True,
        "order": 4,
    },
]

# ─────────────────────────────────────────────────────────────────────
# 3. Migration — CreateModel Post + RunPython seed (idempotent)
# ─────────────────────────────────────────────────────────────────────
mig_dir = ROOT / 'business' / 'migrations'
mig_files = sorted([p for p in mig_dir.glob('*.py') if p.name != '__init__.py'])

already_has_post_migration = any("name='Post'" in p.read_text(encoding='utf-8', errors='ignore') for p in mig_files)

if already_has_post_migration:
    print("OK: Post migration already exists - skipping")
else:
    last_name = None
    last_num = 1
    for p in mig_files:
        m = re.match(r'^(\d+)_', p.name)
        if m:
            num = int(m.group(1))
            if num >= last_num:
                last_num = num
                last_name = p.stem

    next_num = last_num + 1
    deps = f"        ('business', '{last_name}')," if last_name else ""

    migration_src = f"""from django.db import migrations, models


POSTS = {POSTS!r}


def seed_posts(apps, schema_editor):
    Post = apps.get_model('business', 'Post')
    for data in POSTS:
        Post.objects.get_or_create(slug=data['slug'], defaults=data)


def unseed_posts(apps, schema_editor):
    Post = apps.get_model('business', 'Post')
    Post.objects.filter(slug__in=[p['slug'] for p in POSTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
{deps}
    ]

    operations = [
        migrations.CreateModel(
            name='Post',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=160)),
                ('slug', models.SlugField(max_length=200, unique=True)),
                ('category', models.CharField(blank=True, max_length=60)),
                ('excerpt', models.TextField(blank=True)),
                ('meta_title', models.CharField(blank=True, max_length=200)),
                ('meta_description', models.CharField(blank=True, max_length=300)),
                ('intro_html', models.TextField(blank=True)),
                ('sections', models.JSONField(blank=True, default=list)),
                ('checklist_title', models.CharField(blank=True, max_length=120)),
                ('checklist', models.JSONField(blank=True, default=list)),
                ('steps', models.JSONField(blank=True, default=list)),
                ('faqs', models.JSONField(blank=True, default=list)),
                ('cover_image', models.ImageField(blank=True, null=True, upload_to='blog/')),
                ('published', models.BooleanField(default=True)),
                ('order', models.IntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={{
                'ordering': ['order', '-created_at'],
            }},
        ),
        migrations.RunPython(seed_posts, unseed_posts),
    ]
"""
    mig_path = mig_dir / f"{next_num:04d}_post.py"
    mig_path.write_text(migration_src, encoding='utf-8')
    print(f"OK: wrote migration {mig_path.name} (depends on {last_name})")

# ─────────────────────────────────────────────────────────────────────
# 4. templates/business/blog.html
# ─────────────────────────────────────────────────────────────────────
BLOG_LIST = r'''{% extends "business/base.html" %}
{% load static %}

{% block title %}Blog - guides for students and small businesses | {{ profile.name }}{% endblock %}
{% block meta_description %}Practical guides from TechErrorClear - choosing a mini project topic, comparing mini and full projects, questions to ask a project center, and choosing between a web app and mobile app.{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Guides</p>
        <h1 class="page-title">Guides &amp; notes</h1>
        <p class="page-text">Structured guides for students and small businesses - how to choose a topic, what to expect from a project center, and how to pick the right build.</p>
    </div>
</section>

<section class="section">
    <div class="container">
        {% if posts %}
            <div class="grid grid-3">
                {% for post in posts %}
                    <article class="card" data-reveal>
                        {% if post.cover_image %}
                            <div class="card-media">
                                <img src="{{ post.cover_image.url }}" alt="{{ post.title }}" loading="lazy">
                            </div>
                        {% endif %}
                        <div class="card-body">
                            {% if post.category %}<p class="eyebrow" style="margin-bottom:.25rem;">{{ post.category }}</p>{% endif %}
                            <h2 class="card-title">
                                <a href="{% url 'business:blog_detail' post.slug %}" style="color:inherit; text-decoration:none;">{{ post.title }}</a>
                            </h2>
                            <p class="card-text">{{ post.excerpt|default:post.intro_html|striptags|truncatewords:24 }}</p>
                            <a class="btn btn-outline btn-sm btn-block" href="{% url 'business:blog_detail' post.slug %}">Read guide</a>
                        </div>
                    </article>
                {% endfor %}
            </div>
        {% else %}
            <p class="empty-state">No guides published yet.</p>
        {% endif %}
    </div>
</section>

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Need help applying this to your project?</h2>
            <p class="cta-text">Tell us your topic and deadline - we reply within one business day.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
    </div>
</section>

{% endblock %}
'''
(ROOT / 'templates' / 'business' / 'blog.html').write_text(BLOG_LIST, encoding='utf-8')
print("OK: wrote templates/business/blog.html")

# ─────────────────────────────────────────────────────────────────────
# 5. templates/business/blog_detail.html
# ─────────────────────────────────────────────────────────────────────
BLOG_DETAIL = r'''{% extends "business/base.html" %}
{% load static %}

{% block title %}{% if post.meta_title %}{{ post.meta_title }}{% else %}{{ post.title }} | {{ profile.name }}{% endif %}{% endblock %}
{% block meta_description %}{% if post.meta_description %}{{ post.meta_description }}{% else %}{{ post.excerpt }}{% endif %}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <nav aria-label="Breadcrumb" style="font-size:.875rem; margin-bottom:.75rem; color:var(--muted);">
            <a href="{% url 'business:home' %}">Home</a> /
            <a href="{% url 'business:blog_list' %}">Blog</a> /
            <span>{{ post.title }}</span>
        </nav>
        {% if post.category %}<p class="eyebrow">{{ post.category }}</p>{% endif %}
        <h1 class="page-title">{{ post.title }}</h1>
        {% if post.excerpt %}<p class="page-text">{{ post.excerpt }}</p>{% endif %}
    </div>
</section>

<section class="section">
    <div class="container" style="max-width: 760px;">
        {% if post.cover_image %}
            <figure style="margin:0 0 2rem; border-radius:14px; overflow:hidden; border:1px solid var(--border);">
                <img src="{{ post.cover_image.url }}" alt="{{ post.title }}" style="width:100%; display:block;">
            </figure>
        {% endif %}

        {% if post.intro_html %}
            <div class="prose">{{ post.intro_html|safe }}</div>
        {% endif %}

        {% for section in post.sections %}
            <h2 class="section-title" style="margin-top:2.5rem;">{{ section.heading }}</h2>
            <div class="prose">{{ section.body_html|safe }}</div>
        {% endfor %}

        {% if post.checklist %}
            <h2 class="section-title" style="margin-top:2.5rem;">{{ post.checklist_title|default:"Checklist" }}</h2>
            <ul class="check-list">
                {% for item in post.checklist %}<li>{{ item }}</li>{% endfor %}
            </ul>
        {% endif %}

        {% if post.steps %}
            <h2 class="section-title" style="margin-top:2.5rem;">How we help</h2>
            <ol class="steps">
                {% for step in post.steps %}
                    <li class="step">
                        <span class="step-number">{{ forloop.counter }}</span>
                        <h3 class="step-title">{{ step.title }}</h3>
                        <p class="step-text">{{ step.text }}</p>
                    </li>
                {% endfor %}
            </ol>
        {% endif %}

        {% if post.faqs %}
            <h2 class="section-title" style="margin-top:2.5rem;">Frequently asked questions</h2>
            <div class="faq-list">
                {% for faq in post.faqs %}
                    <details class="faq-item">
                        <summary>{{ faq.q }}</summary>
                        <p>{{ faq.a }}</p>
                    </details>
                {% endfor %}
            </div>
        {% endif %}

        <div style="text-align:center; margin-top:2.5rem;">
            <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
            <a class="btn btn-outline" href="{% url 'business:services' %}">See all services</a>
        </div>
    </div>
</section>

{% if other_posts %}
<section class="section section--alt">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">More guides</p>
            <h2 class="section-title">Related reading</h2>
        </div>
        <div class="grid grid-3">
            {% for p in other_posts %}
                <article class="card">
                    <div class="card-body">
                        {% if p.category %}<p class="eyebrow" style="margin-bottom:.25rem;">{{ p.category }}</p>{% endif %}
                        <h3 class="card-title"><a href="{% url 'business:blog_detail' p.slug %}" style="color:inherit; text-decoration:none;">{{ p.title }}</a></h3>
                        <p class="card-text">{{ p.excerpt|truncatewords:18 }}</p>
                        <a class="btn btn-outline btn-sm btn-block" href="{% url 'business:blog_detail' p.slug %}">Read guide</a>
                    </div>
                </article>
            {% endfor %}
        </div>
    </div>
</section>
{% endif %}

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Ready to start your project?</h2>
            <p class="cta-text">Tell us what you have in mind - we reply within one business day.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
    </div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "{{ post.title|escapejs }}",
  "description": "{{ post.excerpt|striptags|escapejs }}",
  "datePublished": "{{ post.created_at|date:'c' }}",
  "dateModified": "{{ post.updated_at|date:'c' }}",
  "author": {"@type": "Organization", "name": "{{ profile.name|escapejs }}", "url": "https://techerrorclear.com/"},
  "publisher": {"@type": "Organization", "name": "{{ profile.name|escapejs }}", "url": "https://techerrorclear.com/"},
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://techerrorclear.com/blog/{{ post.slug }}/"},
  "articleSection": "{{ post.category|escapejs }}"{% if post.cover_image %},
  "image": "{{ post.cover_image.url }}"{% endif %}
}
</script>

{% if post.faqs %}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {% for faq in post.faqs %}
    {
      "@type": "Question",
      "name": "{{ faq.q|escapejs }}",
      "acceptedAnswer": {"@type": "Answer", "text": "{{ faq.a|escapejs }}"}
    }{% if not forloop.last %},{% endif %}
    {% endfor %}
  ]
}
</script>
{% endif %}

{% endblock %}
'''
(ROOT / 'templates' / 'business' / 'blog_detail.html').write_text(BLOG_DETAIL, encoding='utf-8')
print("OK: wrote templates/business/blog_detail.html")

# ─────────────────────────────────────────────────────────────────────
# 6. business/views.py — import Post + two views
# ─────────────────────────────────────────────────────────────────────
views_path = ROOT / 'business' / 'views.py'
views_src = views_path.read_text(encoding='utf-8')

if 'get_object_or_404' not in views_src:
    views_src = views_src.replace(
        'from django.shortcuts import redirect, render',
        'from django.shortcuts import get_object_or_404, redirect, render'
    )

if 'Post' not in views_src.split('\n')[0:15][0] and 'from .models import' in views_src:
    # patch models import line to include Post
    if 'GalleryImage, Review, Service' in views_src:
        views_src = views_src.replace(
            'from .models import GalleryImage, Review, Service',
            'from .models import GalleryImage, Post, Review, Service'
        )
    elif 'from .models import Post' not in views_src:
        # fallback: append import near service_content import
        views_src = views_src.replace(
            'from .service_content import SERVICE_CONTENT',
            'from .service_content import SERVICE_CONTENT\nfrom .models import Post'
        )

if 'def blog_list(' not in views_src:
    views_src = views_src.rstrip() + '''

def blog_list(request):
    posts = Post.objects.filter(published=True).order_by('order', '-created_at')
    return render(request, 'business/blog.html', {'posts': posts})


def blog_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, published=True)
    other_posts = (
        Post.objects.filter(published=True)
        .exclude(pk=post.pk)
        .order_by('order', '-created_at')[:3]
    )
    return render(request, 'business/blog_detail.html', {
        'post': post,
        'other_posts': other_posts,
    })
'''
    views_path.write_text(views_src, encoding='utf-8')
    print("OK: added blog views to business/views.py")
else:
    print("OK: blog views already present")

# ─────────────────────────────────────────────────────────────────────
# 7. business/urls.py — add /blog/ + /blog/<slug>/
# ─────────────────────────────────────────────────────────────────────
urls_path = ROOT / 'business' / 'urls.py'
urls_src = urls_path.read_text(encoding='utf-8')

if "name='blog_list'" not in urls_src:
    marker = "    path('reviews/thank-you/', views.review_thank_you, name='review_thank_you'),"
    addition = (
        marker + "\n"
        "    path('blog/', views.blog_list, name='blog_list'),\n"
        "    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),"
    )
    if marker in urls_src:
        urls_src = urls_src.replace(marker, addition)
        urls_path.write_text(urls_src, encoding='utf-8')
        print("OK: added blog routes to business/urls.py")
    else:
        print("! Could not find marker in urls.py - add routes manually")
else:
    print("OK: blog routes already present")

# ─────────────────────────────────────────────────────────────────────
# 8. business/sitemaps.py — rewrite with BlogSitemap
# ─────────────────────────────────────────────────────────────────────
SITEMAPS_SRC = '''from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.utils import timezone

from .models import Post, Service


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
            'business:blog_list',
        ]

    def location(self, item):
        return reverse(item)

    def lastmod(self, item):
        return timezone.now()


class ServiceSitemap(Sitemap):
    priority = 0.9
    changefreq = 'weekly'

    def items(self):
        return Service.objects.filter(is_active=True).order_by('order', 'id')

    def location(self, obj):
        return reverse('business:service_detail', args=[obj.slug])

    def lastmod(self, obj):
        return timezone.now()


class BlogSitemap(Sitemap):
    priority = 0.7
    changefreq = 'weekly'

    def items(self):
        return Post.objects.filter(published=True).order_by('order', '-created_at')

    def location(self, obj):
        return reverse('business:blog_detail', args=[obj.slug])

    def lastmod(self, obj):
        return obj.updated_at
'''
(ROOT / 'business' / 'sitemaps.py').write_text(SITEMAPS_SRC, encoding='utf-8')
print("OK: rewrote business/sitemaps.py (added BlogSitemap + blog_list)")

# ─────────────────────────────────────────────────────────────────────
# 9. config/urls.py — register BlogSitemap
# ─────────────────────────────────────────────────────────────────────
cu_path = ROOT / 'config' / 'urls.py'
cu = cu_path.read_text(encoding='utf-8')

if 'BlogSitemap' not in cu:
    cu = cu.replace(
        'from business.sitemaps import StaticViewSitemap, ServiceSitemap',
        'from business.sitemaps import StaticViewSitemap, ServiceSitemap, BlogSitemap'
    )
    if 'BlogSitemap' not in cu:
        cu = cu.replace(
            'from business.sitemaps import StaticViewSitemap',
            'from business.sitemaps import StaticViewSitemap, BlogSitemap'
        )
    cu = cu.replace(
        "'services': ServiceSitemap,",
        "'services': ServiceSitemap,\n    'blog': BlogSitemap,"
    )
    cu_path.write_text(cu, encoding='utf-8')
    print("OK: registered BlogSitemap in config/urls.py")
else:
    print("OK: BlogSitemap already registered")

# ─────────────────────────────────────────────────────────────────────
# 10. base.html — nav + footer links
# ─────────────────────────────────────────────────────────────────────
base_path = ROOT / 'templates' / 'business' / 'base.html'
base_src = base_path.read_text(encoding='utf-8')

if "url_name == 'blog_list'" not in base_src:
    reviews_nav = '<li><a class="nav-link{% if request.resolver_match.url_name == \'reviews\' %} is-active{% endif %}" href="{% url \'business:reviews\' %}">Reviews</a></li>'
    blog_nav = reviews_nav + '\n                    <li><a class="nav-link{% if request.resolver_match.url_name == \'blog_list\' or request.resolver_match.url_name == \'blog_detail\' %} is-active{% endif %}" href="{% url \'business:blog_list\' %}">Blog</a></li>'
    if reviews_nav in base_src:
        base_src = base_src.replace(reviews_nav, blog_nav)
        print("OK: added Blog link to header nav")
    else:
        print("! header nav marker not found - add Blog link manually")

if "url 'business:blog_list'" not in base_src:
    footer_reviews = '<li><a href="{% url \'business:reviews\' %}">Reviews</a></li>'
    footer_blog = footer_reviews + '\n                    <li><a href="{% url \'business:blog_list\' %}">Blog</a></li>'
    if footer_reviews in base_src:
        base_src = base_src.replace(footer_reviews, footer_blog)
        print("OK: added Blog link to footer Explore")
    else:
        print("! footer marker not found")

base_path.write_text(base_src, encoding='utf-8')

# ─────────────────────────────────────────────────────────────────────
# 11. admin.py — register Post
# ─────────────────────────────────────────────────────────────────────
admin_path = ROOT / 'business' / 'admin.py'
admin_src = admin_path.read_text(encoding='utf-8')

if 'PostAdmin' not in admin_src:
    admin_src = admin_src.rstrip() + '''


from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published', 'order', 'updated_at')
    list_editable = ('published', 'order')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'excerpt', 'intro_html')
    fieldsets = [
        ("Basics", {'fields': ['title', 'slug', 'category', 'excerpt', 'published', 'order']}),
        ("SEO", {'fields': ['meta_title', 'meta_description', 'cover_image']}),
        ("Content", {'fields': ['intro_html', 'sections', 'checklist_title', 'checklist', 'steps', 'faqs']}),
    ]
'''
    admin_path.write_text(admin_src, encoding='utf-8')
    print("OK: registered Post in business/admin.py")
else:
    print("OK: Post admin already present")

# ─────────────────────────────────────────────────────────────────────
# 12. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
models_after = (ROOT / 'business' / 'models.py').read_text(encoding='utf-8')
print("Post model in models.py     :", 'class Post(models.Model)' in models_after)
mig_files_after = sorted((ROOT / 'business' / 'migrations').glob('*_post.py'))
print("post migration exists       :", len(mig_files_after) > 0, [p.name for p in mig_files_after])
print("blog.html exists            :", (ROOT / 'templates' / 'business' / 'blog.html').exists())
print("blog_detail.html exists     :", (ROOT / 'templates' / 'business' / 'blog_detail.html').exists())
v_after = (ROOT / 'business' / 'views.py').read_text(encoding='utf-8')
print("views: blog_list            :", 'def blog_list(' in v_after)
print("views: blog_detail          :", 'def blog_detail(' in v_after)
print("views: Post imported        :", 'Post' in v_after and 'from .models import' in v_after)
u_after = (ROOT / 'business' / 'urls.py').read_text(encoding='utf-8')
print("urls: blog_list             :", 'blog_list' in u_after)
print("urls: blog_detail           :", 'blog_detail' in u_after)
sm_after = (ROOT / 'business' / 'sitemaps.py').read_text(encoding='utf-8')
print("sitemaps: BlogSitemap       :", 'class BlogSitemap' in sm_after)
cu_after = (ROOT / 'config' / 'urls.py').read_text(encoding='utf-8')
print("config: BlogSitemap         :", 'BlogSitemap' in cu_after)
base_after = (ROOT / 'templates' / 'business' / 'base.html').read_text(encoding='utf-8')
print("base.html: blog nav+footer  :", base_after.count('blog_list'))
admin_after = (ROOT / 'business' / 'admin.py').read_text(encoding='utf-8')
print("admin: PostAdmin            :", 'PostAdmin' in admin_after)

print("\n=== DONE ===")
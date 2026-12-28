"""apply_final_pack.py - more blog guides (migration) + analytics + custom 404."""
from pathlib import Path
import sys
import re

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. More blog posts — new data migration
# ═══════════════════════════════════════════════════════════════════
POSTS = [
    {
        "title": "How to write a project report that matches your code",
        "slug": "how-to-write-project-report-matches-code",
        "category": "Student guide",
        "excerpt": "A practical checklist for writing a report that reflects what your code actually does - chapters, diagrams, screenshots and references.",
        "meta_title": "How to Write a Project Report That Matches Your Code | TechErrorClear",
        "meta_description": "Write a project report that matches your code: structure, ER diagrams, screenshots and references. Practical checklist from TechErrorClear, Pondicherry.",
        "intro_html": """<p>Most reports fail because they describe a project that does not match the code. Examiners check the report against the working system - so the two have to agree.</p><p>This guide covers the sections that matter, the diagrams to include and how to keep the report honest about scope.</p>""",
        "sections": [
            {"heading": "Start from the code, not the template",
             "body_html": """<p>Open your project and list every module, screen and database table. Write the report from that list - not from a generic template you found online.</p><ul><li><strong>List modules</strong> - one paragraph per module</li><li><strong>List screens</strong> - one screenshot per screen</li><li><strong>List tables</strong> - one table with columns and purpose</li></ul>"""},
            {"heading": "The sections examiners read first",
             "body_html": """<p>Most examiners start with the abstract, the module list and the conclusion. Make sure those three answer: what problem, what was built and what works.</p><ul><li><strong>Abstract</strong> - one page, no code</li><li><strong>System design</strong> - architecture and data flow</li><li><strong>Implementation</strong> - module-by-module explanation</li><li><strong>Testing</strong> - sample inputs and outputs</li><li><strong>Conclusion</strong> - what is done and what is next</li></ul>"""},
            {"heading": "Diagrams and screenshots",
             "body_html": """<p>Use an ER diagram for the database, a flow diagram for the main user journey and screenshots for each screen. Keep the diagrams simple and label every box.</p>"""},
        ],
        "checklist_title": "Report checklist",
        "checklist": [
            "The abstract describes the problem and the solution in one page",
            "Every module in the code has a matching section in the report",
            "The ER diagram matches the actual database tables",
            "Screenshots are from the working project, not mockups",
            "The conclusion states what is complete and what is future work",
            "References are formatted in the style your college asks for",
        ],
        "steps": [
            {"title": "Send us your code", "text": "Share the source code and any college template. We read through the modules before writing."},
            {"title": "We draft around the modules", "text": "Each chapter maps to real code - no generic filler, no mismatched diagrams."},
            {"title": "You review and submit", "text": "One revision round is included so the report matches the final code."},
        ],
        "faqs": [
            {"q": "Can you write the report if I have only code?", "a": "Yes. Send the source code and screenshots - we read the modules and write the report around what the project actually does."},
            {"q": "Will you follow my college format?", "a": "Yes. Send the template or describe the required structure and we will match it."},
            {"q": "Is the report plagiarism-safe?", "a": "Yes - reports are written fresh for your project and not reused from other students."},
        ],
        "published": True,
        "order": 5,
    },
    {
        "title": "Python mini project ideas for BCA students",
        "slug": "python-mini-project-ideas-for-bca-students",
        "category": "Student guide",
        "excerpt": "Practical Python mini project ideas for BCA students - scope, data, demo and what each project proves.",
        "meta_title": "Python Mini Project Ideas for BCA Students | TechErrorClear",
        "meta_description": "Python mini project ideas for BCA students: attendance tracker, expense splitter, library register and more - scope, data and demo tips.",
        "intro_html": """<p>Python is the easiest language to start a mini project in - but the topic still has to be approvable and demoable.</p><p>Here are practical ideas that fit a 2-3 week timeline and the reasons each one gets approved.</p>""",
        "sections": [
            {"heading": "Beginner-friendly ideas that get approved",
             "body_html": """<ul><li><strong>Attendance tracker</strong> - one class, one date, present/absent list and CSV export</li><li><strong>Expense splitter</strong> - hostel or project group, add expenses and show who owes what</li><li><strong>Library register</strong> - issue, return and overdue list for one department</li><li><strong>To-do and deadline tracker</strong> - tasks with due dates and a simple report</li><li><strong>Stock viewer</strong> - products with quantity and a low-stock alert</li></ul>"""},
            {"heading": "What makes an idea approvable",
             "body_html": """<p>Guides approve topics that solve one clear problem, use data you can create yourself and can be shown in a five-minute demo.</p><ul><li>One user, one task, one output</li><li>No paid APIs or live data</li><li>A screen you can show and explain</li></ul>"""},
            {"heading": "Pick based on the skill you want to show",
             "body_html": """<p>If you want to show database skills, pick the attendance or library project. If you want to show UI, pick the expense splitter with a clean form and summary screen.</p>"""},
        ],
        "checklist_title": "Before you pick a topic",
        "checklist": [
            "The problem fits in one sentence",
            "You know what data is stored and where sample data comes from",
            "There is a screen or flow you can demo in five minutes",
            "The scope fits 2-3 weeks",
            "You can explain every module in your own words",
        ],
        "steps": [
            {"title": "Send us your shortlist", "text": "Share two or three ideas and your deadline. We tell you which one is realistic."},
            {"title": "We confirm scope", "text": "We check what data is needed and how long it will take before you commit."},
            {"title": "We build and document it", "text": "Once the topic is final, we build in milestones with a setup guide and short report."},
        ],
        "faqs": [
            {"q": "Can I use a topic that is not on this list?", "a": "Yes - send it to us first. We will tell you if the scope is realistic or needs narrowing."},
            {"q": "Which idea is easiest to finish in two weeks?", "a": "The to-do tracker and the library register are the smallest scopes. The attendance tracker takes slightly longer because of CSV export."},
            {"q": "Can I add a GUI?", "a": "Yes. Tkinter is enough for a mini project and is easy to explain at viva."},
        ],
        "published": True,
        "order": 6,
    },
    {
        "title": "What to expect at a project viva - common questions",
        "slug": "what-to-expect-at-project-viva",
        "category": "Student guide",
        "excerpt": "How a project viva usually runs, the questions examiners ask and how to prepare without memorising slides.",
        "meta_title": "What to Expect at a Project Viva - Common Questions | TechErrorClear",
        "meta_description": "How a project viva runs, the questions examiners ask about your code and how to prepare without memorising slides.",
        "intro_html": """<p>A viva is not a memory test. Examiners want to know whether you understand what you built and can explain the design choices.</p><p>Here is what usually happens in the first five minutes and the questions that come up most often.</p>""",
        "sections": [
            {"heading": "The first five minutes",
             "body_html": """<p>Most vivas start with a demo of the working project and a two-minute explanation of the problem. Practice that two-minute summary until it sounds natural.</p><ul><li>Show the working screen first</li><li>Explain the problem in one sentence</li><li>Say which module you are proud of and why</li></ul>"""},
            {"heading": "Questions about your code",
             "body_html": """<p>Common questions: which file handles login, how the database table is structured, what happens when the form is submitted and why you chose that framework.</p><p>If you cannot explain a module, remove it from the demo - but do not hide a bug.</p>"""},
            {"heading": "How to answer when you do not know",
             "body_html": """<p>Say what you do know and how you would find the answer. Examiners prefer an honest answer over a guess. For example: I have not tested that case yet, but the code path goes through this module and I would add validation here.</p>"""},
        ],
        "checklist_title": "Viva preparation checklist",
        "checklist": [
            "I can explain the project in two minutes without notes",
            "I can show the login and main flow on my own laptop",
            "I know the database tables and their columns",
            "I can explain one module in detail",
            "I know two things I would improve in the next version",
        ],
        "steps": [
            {"title": "Walk us through your project", "text": "We review the code and report together and list the questions examiners usually ask."},
            {"title": "Practice the two-minute demo", "text": "We run a short mock viva so you can answer in your own words."},
            {"title": "Get a written summary", "text": "You receive a short note of the modules and the questions to revise."},
        ],
        "faqs": [
            {"q": "Do you help with viva preparation?", "a": "Yes - viva and demo preparation is included on request for mini and full projects."},
            {"q": "What if I forget a module during the viva?", "a": "Explain the flow and say you would check the exact line. Examiners care about understanding, not memory."},
            {"q": "Should I show the report during the viva?", "a": "Keep it open for reference. Start with the demo, then use the report if they ask about diagrams or testing."},
        ],
        "published": True,
        "order": 7,
    },
    {
        "title": "How much does a mini project cost in Pondicherry?",
        "slug": "how-much-does-a-mini-project-cost-in-pondicherry",
        "category": "Student guide",
        "excerpt": "What drives the price of a mini project in Pondicherry, what is usually included and how to compare quotes.",
        "meta_title": "How Much Does a Mini Project Cost in Pondicherry? | TechErrorClear",
        "meta_description": "What drives the price of a mini project in Pondicherry, what is usually included and how to compare quotes from project centers.",
        "intro_html": """<p>Prices for mini projects vary widely in Pondicherry - from a few thousand rupees to much more. The difference is usually scope and what is included, not just the number.</p><p>Here is what drives the price and what a fair quote should include.</p>""",
        "sections": [
            {"heading": "What drives the price",
             "body_html": """<ul><li><strong>Number of modules</strong> - one screen versus five screens</li><li><strong>Database</strong> - simple tables versus multiple related tables</li><li><strong>Tech stack</strong> - plain Python versus Django or React</li><li><strong>Documentation</strong> - short report versus full report and slides</li><li><strong>Timeline</strong> - rush delivery adds cost</li></ul>"""},
            {"heading": "What is usually included",
             "body_html": """<p>A fair mini project quote includes working source code, a setup guide, a short report and a walkthrough. If a quote is a single number with no scope, ask for it in writing.</p>"""},
            {"heading": "When a cheaper quote is not cheaper",
             "body_html": """<p>A low price often means reused code, no documentation and no support when the project fails to run. Ask these questions before paying: will I get the source code, can I run it on my laptop and what is the fix window after delivery.</p>"""},
        ],
        "checklist_title": "Before you pay",
        "checklist": [
            "I have a written scope with modules and deliverables",
            "The price includes source code and the report",
            "The delivery timeline is in writing",
            "Revision rounds and fix window are clear",
            "A walkthrough or viva call is included",
        ],
        "steps": [
            {"title": "Send your topic and deadline", "text": "We tell you the realistic scope and the starting price for that scope."},
            {"title": "We confirm what is included", "text": "Source code, report, setup guide and viva support are listed before you pay anything."},
            {"title": "You pay 50% to start", "text": "The balance is due on delivery. The price does not change unless the scope changes."},
        ],
        "faqs": [
            {"q": "What is the starting price for a mini project?", "a": "At TechErrorClear, mini projects start from Rs 4,500 depending on the number of modules and documentation."},
            {"q": "Do you charge extra for the report?", "a": "No - a short report is included in the mini project price."},
            {"q": "Should I pay the full amount in advance?", "a": "No. A 50% advance and 50% on delivery is standard."},
        ],
        "published": True,
        "order": 8,
    },
    {
        "title": "Django vs PHP for a student project - which is easier to explain?",
        "slug": "django-vs-php-for-a-student-project",
        "category": "Student guide",
        "excerpt": "Django and PHP compared for student projects - setup, admin panel, database and what is easier to defend at viva.",
        "meta_title": "Django vs PHP for a Student Project - Which Is Easier? | TechErrorClear",
        "meta_description": "Django vs PHP for student projects: setup, built-in admin, database and what is easier to explain at viva.",
        "intro_html": """<p>Both Django and PHP can build the same student project. The difference shows up when you have to explain the code at viva.</p><p>Here is a practical comparison based on setup time, admin panels and how easy each is to defend.</p>""",
        "sections": [
            {"heading": "What Django gives you",
             "body_html": """<p>Django ships with an admin panel, an ORM and clear project structure. That means you can show a working admin and a database without writing everything from scratch.</p><ul><li>Built-in admin - easy to demo</li><li>Models and migrations - clear database story</li><li>Batteries included - auth and forms</li></ul>"""},
            {"heading": "What PHP gives you",
             "body_html": """<p>PHP is easy to deploy and widely supported. A simple PHP project can run on almost any shared host.</p><ul><li>Easy hosting</li><li>Simple to read for beginners</li><li>Large set of examples online</li></ul>"""},
            {"heading": "Which is easier to explain at viva",
             "body_html": """<p>Django is usually easier to defend because the admin panel and models map directly to the database tables. You can explain one model and one view and the examiner sees the structure. PHP projects often need more explanation of folder structure and manual database code.</p>"""},
        ],
        "checklist_title": "Choose based on this",
        "checklist": [
            "I want a built-in admin panel - Django",
            "I want the simplest possible deployment - PHP",
            "I want to show a clear database design - Django",
            "I am more comfortable with Python - Django",
            "I am more comfortable with shared hosting - PHP",
        ],
        "steps": [
            {"title": "Tell us your stack preference", "text": "Send your syllabus constraints and the language you are comfortable with."},
            {"title": "We confirm the easier option", "text": "We tell you which stack makes the viva explanation simpler for your project."},
            {"title": "We build and explain the flow", "text": "You get the code and a walkthrough that maps each module to the explanation."},
        ],
        "faqs": [
            {"q": "Is Django harder to learn for a student?", "a": "The basics are straightforward. The built-in admin reduces the amount of code you need to write."},
            {"q": "Can I switch from PHP to Django later?", "a": "It is a rebuild, not a switch. Pick the stack before development starts."},
            {"q": "Which stack is better for a web application project?", "a": "Django is a strong default for a database-backed web app; PHP is fine for simpler sites."},
        ],
        "published": True,
        "order": 9,
    },
]

mig_dir = ROOT / 'business' / 'migrations'
mig_files = sorted([p for p in mig_dir.glob('*.py') if p.name != '__init__.py'])
max_num = 0
last_stem = None
for p in mig_files:
    m = re.match(r'^(\d+)_', p.name)
    if m:
        n = int(m.group(1))
        if n > max_num:
            max_num = n
            last_stem = p.stem

existing_text = "\n".join(p.read_text(encoding='utf-8', errors='ignore') for p in mig_files)
if "slug': 'how-to-write-project-report-matches-code'" in existing_text or "how-to-write-project-report-matches-code" in existing_text:
    print("OK: more-posts migration already exists - skipping")
else:
    next_num = max_num + 1
    dep = f"        ('business', '{last_stem}')," if last_stem else ""
    mig_src = f'''from django.db import migrations


POSTS = {POSTS!r}


def seed_more_posts(apps, schema_editor):
    Post = apps.get_model('business', 'Post')
    for data in POSTS:
        Post.objects.get_or_create(slug=data['slug'], defaults=data)


def unseed_more_posts(apps, schema_editor):
    Post = apps.get_model('business', 'Post')
    Post.objects.filter(slug__in=[p['slug'] for p in POSTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
{dep}
    ]

    operations = [
        migrations.RunPython(seed_more_posts, unseed_more_posts),
    ]
'''
    mig_path = mig_dir / f"{next_num:04d}_more_blog_posts.py"
    mig_path.write_text(mig_src, encoding='utf-8')
    print(f"OK: wrote migration {mig_path.name}")

# ═══════════════════════════════════════════════════════════════════
# 2. Analytics — settings + context processor + include
# ═══════════════════════════════════════════════════════════════════
settings_path = ROOT / 'config' / 'settings.py'
s = settings_path.read_text(encoding='utf-8')

if 'GA_MEASUREMENT_ID' not in s:
    s = s.rstrip() + '''

# ── Analytics (optional) — set env vars to enable ──
GA_MEASUREMENT_ID = os.environ.get('GA_MEASUREMENT_ID', '')
PLAUSIBLE_DOMAIN = os.environ.get('PLAUSIBLE_DOMAIN', '')
PLAUSIBLE_SCRIPT_URL = os.environ.get(
    'PLAUSIBLE_SCRIPT_URL', 'https://plausible.io/js/script.js'
)
'''
    settings_path.write_text(s, encoding='utf-8')
    print("OK: added analytics settings")

if 'business.context_processors.analytics' not in s:
    s = s.replace(
        "'business.context_processors.business_profile',",
        "'business.context_processors.business_profile',\n"
        "                'business.context_processors.analytics',",
        1
    )
    settings_path.write_text(s, encoding='utf-8')
    print("OK: registered analytics context processor")

cp_path = ROOT / 'business' / 'context_processors.py'
cp = cp_path.read_text(encoding='utf-8')
if 'from django.conf import settings' not in cp:
    cp = cp.replace(
        'from .models import BusinessProfile',
        'from django.conf import settings\nfrom .models import BusinessProfile',
        1
    )
if 'def analytics(' not in cp:
    cp = cp.rstrip() + '''


def analytics(request):
    return {
        'GA_MEASUREMENT_ID': getattr(settings, 'GA_MEASUREMENT_ID', ''),
        'PLAUSIBLE_DOMAIN': getattr(settings, 'PLAUSIBLE_DOMAIN', ''),
        'PLAUSIBLE_SCRIPT_URL': getattr(settings, 'PLAUSIBLE_SCRIPT_URL', ''),
    }
'''
cp_path.write_text(cp, encoding='utf-8')
print("OK: added analytics context processor")

analytics_inc = r'''{% if GA_MEASUREMENT_ID %}
<script async src="https://www.googletagmanager.com/gtag/js?id={{ GA_MEASUREMENT_ID }}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', '{{ GA_MEASUREMENT_ID }}');
</script>
{% elif PLAUSIBLE_DOMAIN %}
<script defer data-domain="{{ PLAUSIBLE_DOMAIN }}" src="{{ PLAUSIBLE_SCRIPT_URL }}"></script>
{% endif %}
'''
inc_path = ROOT / 'templates' / 'business' / '_analytics.html'
inc_path.write_text(analytics_inc, encoding='utf-8')
print("OK: wrote templates/business/_analytics.html")

base_path = ROOT / 'templates' / 'business' / 'base.html'
base = base_path.read_text(encoding='utf-8')
if 'business/_analytics.html' not in base:
    if '</head>' in base:
        base = base.replace('</head>', '    {% include "business/_analytics.html" %}\n</head>', 1)
        base_path.write_text(base, encoding='utf-8')
        print("OK: included analytics snippet in base.html")
    else:
        print("! </head> not found in base.html")
else:
    print("OK: analytics include already present")

# ═══════════════════════════════════════════════════════════════════
# 3. Custom 404 page
# ═══════════════════════════════════════════════════════════════════
NOT_FOUND = r'''{% extends "business/base.html" %}
{% block title %}Page not found - {{ profile.name }}{% endblock %}
{% block meta_description %}The page you requested was not found on {{ profile.name }}.{% endblock %}
{% block robots %}<meta name="robots" content="noindex, follow">{% endblock %}

{% block content %}
<section class="page-header">
    <div class="container">
        <p class="eyebrow">404</p>
        <h1 class="page-title">Page not found</h1>
        <p class="page-text">The page you are looking for does not exist or has moved. Try one of these instead:</p>
    </div>
</section>

<section class="section">
    <div class="container" style="text-align:center;">
        <div style="display:flex;gap:.75rem;justify-content:center;flex-wrap:wrap;">
            <a class="btn btn-primary" href="{% url 'business:home' %}">Home</a>
            <a class="btn btn-outline" href="{% url 'business:services' %}">Services</a>
            <a class="btn btn-outline" href="{% url 'business:gallery' %}">Gallery</a>
            <a class="btn btn-outline" href="{% url 'business:blog_list' %}">Blog</a>
            <a class="btn btn-outline" href="{% url 'business:contact' %}">Contact</a>
        </div>
    </div>
</section>
{% endblock %}
'''
(ROOT / 'templates' / '404.html').write_text(NOT_FOUND, encoding='utf-8')
print("OK: wrote templates/404.html")

# ═══════════════════════════════════════════════════════════════════
# 4. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
migs = sorted(p.name for p in (ROOT / 'business' / 'migrations').glob('*more_blog_posts*.py'))
print("migration: more posts        :", migs)
s2 = settings_path.read_text(encoding='utf-8')
print("settings: GA_MEASUREMENT_ID  :", 'GA_MEASUREMENT_ID' in s2)
print("settings: analytics CP       :", 'business.context_processors.analytics' in s2)
c2 = cp_path.read_text(encoding='utf-8')
print("context_processors: analytics:", 'def analytics(' in c2)
print("_analytics.html exists       :", inc_path.exists())
b2 = base_path.read_text(encoding='utf-8')
print("base: analytics include      :", 'business/_analytics.html' in b2)
print("404.html exists              :", (ROOT / 'templates' / '404.html').exists())
print("\n=== DONE ===")
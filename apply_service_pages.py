"""apply_service_pages.py - adds detailed service landing pages for all 6 services."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ─────────────────────────────────────────────────────────────────────
# 1. business/service_content.py  (page content for all 6 slugs)
# ─────────────────────────────────────────────────────────────────────
SERVICE_CONTENT_SRC = r'''"""Detailed landing-page content for each service slug.

Each entry powers /services/<slug>/ pages.
Edit the strings here to update copy without touching the template.
"""

SERVICE_CONTENT = {
    "mini-project": {
        "meta_title": "Mini Project Development in Pondicherry | TechErrorClear",
        "meta_description": "Mini project development for BCA, B.Sc, B.Tech, MCA and M.Sc students in Pondicherry. From ₹4,500. Source code, setup guide, report and viva support. Delivered in 2-3 weeks.",
        "tagline": "A compact, submission-ready project built around your syllabus - delivered in 2-3 weeks.",
        "intro_html": (
            "<p>A mini project is the smaller of the two project formats most colleges ask for. "
            "It usually covers one module or a single problem statement and is assessed as part "
            "of internal marks or lab work. The scope is deliberately narrow - but the code still "
            "has to run, and you still have to explain it at a demo or viva.</p>"
            "<p>TechErrorClear builds mini projects for students across Pondicherry, Villianur and "
            "nearby areas. You send the topic and deadline; we build working code around your "
            "syllabus, deliver a setup guide and a short report, and walk you through the code so "
            "you can defend it.</p>"
            "<p>A mini project does not need a 60-page report. What it needs is a working demo, "
            "clean source code and a clear explanation. That is exactly what this package "
            "delivers.</p>"
        ),
        "who_its_for": [
            "BCA, B.Sc (CS / IT), B.Tech, B.E, MCA, M.Sc and Diploma students doing a mini project",
            "Students who need a working project ready for internal assessment or lab evaluation",
            "Anyone who has a topic from college but needs help turning it into working code",
            "Students who want to understand the code they submit - not just upload a zip file",
            "Teams of two or three working on a shared mini project",
        ],
        "what_you_get": [
            "Complete, working source code - no placeholder modules",
            "Setup guide and README with run instructions",
            "Short project report in your college's required format",
            "Database file or schema (SQLite or MySQL, as needed)",
            "Walkthrough call to run the project on your own machine",
            "Viva and demo preparation support on request",
        ],
        "process": [
            {"title": "Share your topic", "text": "Send your project topic, syllabus constraints and deadline via WhatsApp or the booking form. Attach any reference your college provided."},
            {"title": "Scope and quote", "text": "We confirm the module list, the technology and the timeline. You get a fixed quote - no hourly billing, no surprise additions later."},
            {"title": "Build in milestones", "text": "We build in two or three milestones and share progress screenshots or a short video at each step so you can review before the next."},
            {"title": "Delivery and walkthrough", "text": "You receive the source code, setup guide and report. We do a short call to walk through the code and answer demo questions."},
        ],
        "tech_stack": [
            "Python", "Java", "C# / .NET", "PHP",
            "HTML / CSS / JavaScript", "SQLite", "MySQL",
        ],
        "faqs": [
            {"q": "How long does a mini project take?", "a": "Usually 2-3 weeks from the day the topic is confirmed. If your deadline is tighter, tell us upfront - we can often deliver a smaller scope in 7-10 days."},
            {"q": "Can I run the project on my own laptop?", "a": "Yes. Every mini project ships with a setup guide and README. If you can install Python or run a database, you can run the project. If you get stuck, we help you debug on a call."},
            {"q": "Does the price include the report?", "a": "Yes. The short report is part of the package. If your college requires a specific format, send us the template and we will follow it."},
            {"q": "What if my college asks for a demo or viva?", "a": "Demo and viva preparation is included on request. We do a 20-30 minute call, walk through each module and cover the questions examiners usually ask."},
            {"q": "Do you help if I do not understand the code?", "a": "Yes - that is part of the walkthrough. We explain the flow module by module. If needed, we can record a short explanation video of the code for you."},
            {"q": "Is the code copied from somewhere?", "a": "No. Every project is built from scratch for your topic. We do not resell the same code to another student, which also means it will pass a similarity check."},
            {"q": "Do you work with students outside Pondicherry?", "a": "Yes. We work remotely across India. Most communication happens over WhatsApp or email and file sharing."},
        ],
    },

    "full-project": {
        "meta_title": "Full Project Development in Pondicherry | TechErrorClear",
        "meta_description": "Full project development for final-year students in Pondicherry - working code, project report, presentation slides and viva support. From ₹9,500. Delivered in 4-6 weeks.",
        "tagline": "End-to-end project with full documentation, presentation and viva support - everything your final review needs.",
        "intro_html": (
            "<p>A full project is the main project of your final year - multiple modules, a formal "
            "report, a presentation and usually a viva or project defence in front of a panel. It "
            "carries more credits than a mini project and is graded on completeness: working code, "
            "documentation, and your ability to explain the design.</p>"
            "<p>TechErrorClear builds full projects end to end for students in Pondicherry and "
            "across Tamil Nadu. You get the complete source code, a structured report, "
            "presentation slides and a walkthrough session before your review. Every project is "
            "built from scratch for your topic - not copied from a template library.</p>"
            "<p>Because the report, diagrams and slides are part of the package, you do not need to "
            "chase separate writers. One team handles the code and the documentation together, "
            "which also means the report actually matches the code you submit.</p>"
        ),
        "who_its_for": [
            "Final-year B.E, B.Tech, BCA, MCA, M.Sc and MBA students",
            "Students whose project carries multiple credits and needs a full report plus PPT",
            "Teams of 2-4 members looking for a coordinated delivery",
            "Students who want the complete package - code, report, slides and demo support",
            "Anyone who has a project topic approved and needs to take it to final submission",
        ],
        "what_you_get": [
            "Complete source code, organised into modules",
            "Full project report - synopsis, chapters, ER diagram, screenshots",
            "Presentation slides (PPT) ready for your review",
            "Setup guide and README",
            "Database schema and sample data",
            "One revision round within 7 days of delivery",
            "Viva and demo preparation support on request",
        ],
        "process": [
            {"title": "Share your topic and template", "text": "Send your topic, college guidelines and any report template. If you have a reference paper or abstract, include that too."},
            {"title": "Scope, modules and quote", "text": "We confirm the module list, technology stack, documentation scope and delivery dates before we start."},
            {"title": "Build and document together", "text": "We build in milestones and prepare the report alongside the code, so the diagrams and screenshots reflect the working system."},
            {"title": "Delivery and viva walkthrough", "text": "You get the code, report, slides and a call to walk through the project - covering the flow, the design decisions and likely viva questions."},
        ],
        "tech_stack": [
            "Django", "Spring Boot", "Laravel", "React", "Angular",
            "MySQL", "PostgreSQL", "MongoDB",
        ],
        "faqs": [
            {"q": "How long is the project report?", "a": "Usually 40-70 pages depending on your college guidelines. We follow the structure your department requires - synopsis, chapters, diagrams, screenshots, conclusion and references."},
            {"q": "Is the PPT included?", "a": "Yes. A presentation deck is part of the full project package, formatted for a typical 10-15 minute review."},
            {"q": "Can my team share one project?", "a": "Yes. Full projects are commonly submitted by teams of 2-4. We can coordinate delivery so each member understands their module."},
            {"q": "What about plagiarism?", "a": "The code is built for your topic and the report is written fresh around your project. We do not recycle content, so it holds up to similarity checks."},
            {"q": "Do you offer revisions?", "a": "Yes - one revision round within 7 days of delivery is included. That covers small changes in report text, slides or module behaviour."},
            {"q": "Can you support me at the viva?", "a": "Yes. Viva and demo preparation is included on request. We walk through the code and typical examiner questions on a call before your review."},
        ],
    },

    "web-app": {
        "meta_title": "Web Application Development in Pondicherry | TechErrorClear",
        "meta_description": "Custom web application development in Pondicherry - booking sites, dashboards, portals and internal tools. Django, React, HTML/CSS/JS. From ₹12,000.",
        "tagline": "Custom dashboards, portals and booking systems - built to solve one specific business problem.",
        "intro_html": (
            "<p>A web application is software you open in a browser - a booking site, an admin "
            "dashboard, an order portal or an internal tool. For a small business, it replaces a "
            "spreadsheet or a paper register. For a student, it is a real-world project that shows "
            "a working full stack.</p>"
            "<p>TechErrorClear builds custom web applications with Django, React or plain HTML, "
            "CSS and JavaScript, backed by a database. Every build includes an admin panel so you "
            "can manage the data yourself, a responsive UI that works on mobile, and deployment "
            "guidance so the app is reachable on a real URL.</p>"
            "<p>We focus on one specific problem per application. If you need a booking flow, a "
            "product catalogue or an internal approval system, that is what we build - not an "
            "oversized platform you will never fully use.</p>"
        ),
        "who_its_for": [
            "Small businesses that need a booking site, order portal or internal dashboard",
            "Startups validating an idea with a working MVP",
            "Freelancers and agencies needing a backend for their front-end",
            "Students who want a real-world project as their final submission",
            "Business owners replacing spreadsheets or paper registers with a working system",
        ],
        "what_you_get": [
            "Responsive UI - works on desktop, tablet and mobile",
            "Backend logic with database (Django / Node / PHP)",
            "Admin panel to manage data yourself",
            "Authentication and role-based access (if needed)",
            "Deployment guidance - Render, Railway or your own host",
            "README and setup guide",
            "One revision round within 7 days of delivery",
        ],
        "process": [
            {"title": "Discovery call", "text": "We talk through the business problem, the users and what the app actually needs to do. No feature list is final until this is clear."},
            {"title": "Scope and design", "text": "We confirm pages, data models, user roles and the stack. You get a wireframe or a clear scope document before development starts."},
            {"title": "Build in milestones", "text": "We build in stages - auth, core flow, admin panel - and share progress so you can review early."},
            {"title": "QA and deployment", "text": "We test the flows, fix defects, deploy the app to a live URL and hand over the source code and setup guide."},
        ],
        "tech_stack": [
            "Django", "React", "HTML / CSS / JavaScript",
            "PostgreSQL", "SQLite", "Tailwind CSS", "Bootstrap",
        ],
        "faqs": [
            {"q": "Do you help with hosting and domain?", "a": "Yes. We deploy to Render or Railway as part of the delivery and give you the exact steps to connect your own domain."},
            {"q": "Can I manage the content myself?", "a": "Yes. Every web app includes an admin panel so you can add, edit or remove records without touching code."},
            {"q": "What about maintenance after launch?", "a": "The first 7 days include bug fixes. After that, maintenance is optional and priced separately if you need ongoing support."},
            {"q": "How many revisions are included?", "a": "One revision round within 7 days of delivery is included - covering layout tweaks, text changes or small flow adjustments."},
            {"q": "Is security handled?", "a": "Yes - CSRF protection, secure auth, hashed passwords and HTTPS-ready setup are standard in every build."},
            {"q": "How long does a web app take?", "a": "A small app (booking, dashboard) usually takes 3-5 weeks. Larger portals with multiple roles take longer - we confirm the timeline in the scope stage."},
        ],
    },

    "mobile-app": {
        "meta_title": "Mobile App Development in Pondicherry | TechErrorClear",
        "meta_description": "Cross-platform Android and iOS mobile app development in Pondicherry. React Native and Flutter. From ₹15,000. Includes backend API and store publishing guidance.",
        "tagline": "Cross-platform Android and iOS apps - one codebase, both stores, no surprises.",
        "intro_html": (
            "<p>A mobile app puts your service in your customer's pocket. For a small business, "
            "that usually means bookings, orders or a loyalty card. For a student, a mobile "
            "project is a strong final submission because it demonstrates UI, API integration and "
            "offline handling together.</p>"
            "<p>TechErrorClear builds cross-platform apps with React Native or Flutter - one "
            "codebase that runs on both Android and iOS. If your app needs a backend, we build "
            "the API alongside it, so you do not need a second vendor.</p>"
            "<p>You receive the full source code, an APK you can install on a phone today, and a "
            "guide for publishing to the Play Store or App Store when you are ready.</p>"
        ),
        "who_its_for": [
            "Small businesses that want bookings or orders in a mobile app",
            "Startups building an MVP for Android and iOS on one codebase",
            "Students doing a mobile app as their final-year project",
            "Anyone who has a web service and wants a native app companion",
            "Businesses that need offline-capable field apps for staff",
        ],
        "what_you_get": [
            "Complete React Native or Flutter source code",
            "Backend API if your app needs one",
            "APK for Android (installable on a phone)",
            "Setup guide to run the project locally",
            "Store publishing checklist for Play Store / App Store",
            "One revision round within 7 days of delivery",
            "Walkthrough call to explain the code structure",
        ],
        "process": [
            {"title": "Define the app", "text": "We map the screens, user flow and the data the app needs to read and write."},
            {"title": "Design and stack", "text": "We pick React Native or Flutter based on your needs and share a simple wireframe before coding starts."},
            {"title": "Build and test on device", "text": "We build in milestones and test on real devices - not just the simulator - so the experience matches a real phone."},
            {"title": "Deliver and guide store publish", "text": "You get the source code and APK. If you want to publish, we walk through the Play Store / App Store listing steps."},
        ],
        "tech_stack": [
            "React Native", "Flutter", "Expo",
            "Firebase", "Django REST", "Node.js",
        ],
        "faqs": [
            {"q": "Does the price cover both Android and iOS?", "a": "Yes. Cross-platform means one codebase that runs on both. Store publishing is optional - you can distribute directly or publish on the stores."},
            {"q": "Is a backend included?", "a": "A simple backend (API + database) is included if the app needs to store data. Larger backends are quoted separately."},
            {"q": "Do you publish to the Play Store?", "a": "We provide a publishing guide and checklist. If you want us to publish it for you, that is a separate service and depends on your store account setup."},
            {"q": "How long does a mobile app take?", "a": "Small apps usually take 4-8 weeks depending on the number of screens and backend complexity."},
            {"q": "Can I update the app later?", "a": "Yes - you own the source code. You can either update it yourself or ask us for follow-up work."},
            {"q": "Can you build for students?", "a": "Yes. A mobile app is a strong final-year project. We deliver the code, the setup guide and a walkthrough you can use for your viva."},
        ],
    },

    "backend": {
        "meta_title": "Database Design and Backend API Development | TechErrorClear",
        "meta_description": "Database design, REST API and server-side development for businesses and students in Pondicherry. Django REST, Node, MySQL, PostgreSQL. From ₹6,500.",
        "tagline": "Schema design, APIs and server logic - the invisible part that makes everything else work.",
        "intro_html": (
            "<p>The backend is where your data lives and where the logic runs - database tables, "
            "APIs, authentication and server-side rules. Even if you already have a front-end, a "
            "backend is what turns a set of screens into a working application.</p>"
            "<p>TechErrorClear designs schemas, builds REST APIs and sets up authentication for "
            "small businesses, students and teams that need an extra pair of hands. We document "
            "every endpoint so your front-end developer - or you - can integrate without "
            "guesswork.</p>"
            "<p>You receive the database schema and ER diagram, the API code, Postman or OpenAPI "
            "documentation, and a deployment guide so the server runs on your own machine or a "
            "cloud host.</p>"
        ),
        "who_its_for": [
            "Small businesses with a front-end that needs a real backend",
            "Students who need a database design or API for their project",
            "Developers who need an extra pair of hands for backend work",
            "Teams building a front-end but not comfortable with SQL or auth",
            "Anyone migrating from spreadsheets or hard-coded data to a proper database",
        ],
        "what_you_get": [
            "Database schema and ER diagram",
            "REST API with clean, documented endpoints",
            "Authentication - JWT or session based",
            "API documentation (Postman collection or OpenAPI / Swagger)",
            "Deployment guide (local + cloud)",
            "Seed data and sample requests",
            "One revision round within 7 days of delivery",
        ],
        "process": [
            {"title": "Model the data", "text": "We map the entities, relationships and constraints, then produce an ER diagram for your review before we write code."},
            {"title": "Design the API", "text": "We list every endpoint - method, path, request and response format - so the front-end team can start integrating early."},
            {"title": "Build and test", "text": "We build the API and database, write tests for the core flows, and share a Postman collection so you can try each endpoint yourself."},
            {"title": "Deploy and handover", "text": "We deploy the backend and hand over the source, docs and a short walkthrough of the data model and API structure."},
        ],
        "tech_stack": [
            "Django REST Framework", "Node.js / Express",
            "PostgreSQL", "MySQL", "SQLite", "Firebase", "JWT",
        ],
        "faqs": [
            {"q": "Can you work with my existing front-end?", "a": "Yes. We build the backend to match the screens you already have and give you a documented API so your front-end can connect."},
            {"q": "What documentation do you provide?", "a": "A Postman collection or OpenAPI/Swagger spec covering every endpoint - method, request body, response and errors."},
            {"q": "Do you handle deployment?", "a": "Yes, we deploy to Render or Railway and share the setup so you can deploy updates yourself later."},
            {"q": "Is authentication included?", "a": "Yes - JWT or session-based auth with role support can be included based on your project needs."},
            {"q": "What if I only need the database design?", "a": "That is a smaller scope and we can quote just the schema, ER diagram and migration scripts."},
            {"q": "How long does a backend take?", "a": "Simple APIs take 1-3 weeks. Larger systems with multiple roles and integrations take longer - confirmed in the scope stage."},
        ],
    },

    "documentation": {
        "meta_title": "Project Report and Documentation Service | TechErrorClear",
        "meta_description": "Project report, synopsis, user manual, ER diagrams and presentation slides for students and businesses. From ₹1,500. Delivered in 2-5 days.",
        "tagline": "Report, synopsis, diagrams and slides - formatted to your college template, ready to submit.",
        "intro_html": (
            "<p>A project report is often the difference between an average grade and a good one - "
            "and it is the part students leave to the last week. We write reports that match your "
            "actual code, follow your college template, and include the diagrams and screenshots "
            "examiners look for.</p>"
            "<p>TechErrorClear prepares project reports, synopses, user manuals, ER diagrams, "
            "flowcharts and presentation slides. You can send us your source code or just "
            "describe the project; we write the document around what the project does, not "
            "generic filler.</p>"
            "<p>This is a documentation-only service. If you also need the code built, see our "
            "mini project and full project pages - both include the report.</p>"
        ),
        "who_its_for": [
            "Students who already have working code and need a report for submission",
            "Teams preparing final submission and needing a formatted write-up",
            "Businesses that need a user manual or technical documentation",
            "Students who need a clean synopsis or abstract for project approval",
            "Anyone who needs diagrams, flowcharts or presentation slides for a review",
        ],
        "what_you_get": [
            "Project report - synopsis, chapters, screenshots, conclusion and references",
            "ER diagrams and flowcharts",
            "User manual (for business documentation)",
            "Presentation slides (PPT)",
            "Formatting to your college template (Word / Google Docs)",
            "One revision round within 7 days of delivery",
        ],
        "process": [
            {"title": "Send your material", "text": "Share your code, screenshots or just a description of the project. If your college gave a template, attach that too."},
            {"title": "Agree the outline", "text": "We confirm the chapters, diagram list and slide count so there are no surprises at delivery."},
            {"title": "Write and format", "text": "We write the report around what your project actually does - no generic filler - and format it to your template."},
            {"title": "Deliver and revise", "text": "You receive the Word/Google Doc and PPT. One revision round is included within 7 days."},
        ],
        "tech_stack": [
            "Word / Google Docs", "draw.io", "PowerPoint", "LaTeX (optional)",
        ],
        "faqs": [
            {"q": "Can you write the report from my code?", "a": "Yes. Send the source code and screenshots - we read through the modules and write the report around what the project actually does."},
            {"q": "Will you follow my college's format?", "a": "Yes. Send the template (or describe the required structure) and we will match it - font, headings, tables, page numbering."},
            {"q": "Is the report plagiarism-safe?", "a": "Yes. Reports are written fresh for your project. We do not reuse content from other students."},
            {"q": "Do you provide the PPT?", "a": "Yes - a presentation deck is part of the documentation package."},
            {"q": "How fast is the turnaround?", "a": "A synopsis or short report takes 2-3 days. A full report with diagrams and slides takes 4-5 days."},
            {"q": "What if my project code is not finished?", "a": "We can still draft the report from the module list and screenshots you have - you can then update the implementation section once the code is final."},
        ],
    },
}
'''
(ROOT / 'business' / 'service_content.py').write_text(SERVICE_CONTENT_SRC, encoding='utf-8')
print("OK: wrote business/service_content.py")

# ─────────────────────────────────────────────────────────────────────
# 2. templates/business/service_detail.html
# ─────────────────────────────────────────────────────────────────────
SERVICE_DETAIL_TEMPLATE = r'''{% extends "business/base.html" %}
{% load static %}
{% load service_images %}

{% block title %}{% if content.meta_title %}{{ content.meta_title }}{% else %}{{ service.title }} | {{ profile.name }}{% endif %}{% endblock %}
{% block meta_description %}{% if content.meta_description %}{{ content.meta_description }}{% else %}{{ service.description }}{% endif %}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <nav aria-label="Breadcrumb" style="font-size:.875rem; margin-bottom:.75rem; color:var(--muted);">
            <a href="{% url 'business:home' %}">Home</a> /
            <a href="{% url 'business:services' %}">Services</a> /
            <span>{{ service.title }}</span>
        </nav>
        <p class="eyebrow">Service</p>
        <h1 class="page-title">{{ service.title }}</h1>
        <p class="page-text">{% if content.tagline %}{{ content.tagline }}{% else %}{{ service.description }}{% endif %}</p>
    </div>
</section>

<section class="section">
    <div class="container split">
        <div class="split-main">
            <figure style="margin:0 0 2rem; border-radius:14px; overflow:hidden; border:1px solid var(--border);">
                {% if service.image %}
                    <img src="{{ service.image.url }}" alt="{{ service.title }}" style="width:100%; display:block;">
                {% else %}
                    <img src="{% static service.slug|service_image %}" alt="{{ service.title }}" style="width:100%; display:block;">
                {% endif %}
            </figure>

            {% if content.intro_html %}
                <div class="prose">{{ content.intro_html|safe }}</div>
            {% else %}
                <div class="prose"><p>{{ service.description|linebreaksbr }}</p></div>
            {% endif %}

            {% if content.who_its_for %}
                <h2 class="section-title" style="margin-top:2.5rem;">Who it is for</h2>
                <ul class="check-list">
                    {% for item in content.who_its_for %}<li>{{ item }}</li>{% endfor %}
                </ul>
            {% endif %}

            {% if content.what_you_get %}
                <h2 class="section-title" style="margin-top:2.5rem;">What you get</h2>
                <ul class="check-list">
                    {% for item in content.what_you_get %}<li>{{ item }}</li>{% endfor %}
                </ul>
            {% endif %}

            {% if content.process %}
                <h2 class="section-title" style="margin-top:2.5rem;">How it works</h2>
                <ol class="steps">
                    {% for step in content.process %}
                        <li class="step">
                            <span class="step-number">{{ forloop.counter }}</span>
                            <h3 class="step-title">{{ step.title }}</h3>
                            <p class="step-text">{{ step.text }}</p>
                        </li>
                    {% endfor %}
                </ol>
            {% endif %}

            {% if content.faqs %}
                <h2 class="section-title" style="margin-top:2.5rem;">Frequently asked questions</h2>
                <div class="faq-list">
                    {% for faq in content.faqs %}
                        <details class="faq-item">
                            <summary>{{ faq.q }}</summary>
                            <p>{{ faq.a }}</p>
                        </details>
                    {% endfor %}
                </div>
            {% endif %}
        </div>

        <aside class="split-aside">
            <div class="panel">
                <h3 class="panel-title">Pricing</h3>
                <ul class="info-list">
                    <li class="info-item">
                        <span class="info-label">Starting from</span>
                        <span class="info-value">{{ service.price|default:"On request" }}</span>
                    </li>
                    {% if service.duration %}
                    <li class="info-item">
                        <span class="info-label">Typical timeline</span>
                        <span class="info-value">{{ service.duration }}</span>
                    </li>
                    {% endif %}
                </ul>
                <a class="btn btn-primary btn-block" href="{% url 'business:booking' %}?service={{ service.slug }}">Request a project</a>
            </div>

            {% if content.tech_stack %}
            <div class="panel panel--soft" style="margin-top:1.25rem;">
                <h3 class="panel-title">Tech we use</h3>
                <ul class="check-list">
                    {% for tech in content.tech_stack %}<li>{{ tech }}</li>{% endfor %}
                </ul>
            </div>
            {% endif %}
        </aside>
    </div>
</section>

{% if other_services %}
<section class="section section--alt">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">Other services</p>
            <h2 class="section-title">Explore more options</h2>
        </div>
        <div class="grid grid-3">
            {% for s in other_services %}
                <article class="card service-card">
                    <div class="card-body">
                        <h3 class="card-title"><a href="{% url 'business:service_detail' s.slug %}" style="color:inherit; text-decoration:none;">{{ s.title }}</a></h3>
                        <p class="card-text">{{ s.description|truncatewords:18 }}</p>
                        <div class="card-meta">
                            <span class="price">{{ s.price|default:"On request" }}</span>
                            {% if s.duration %}<span class="duration">{{ s.duration }}</span>{% endif %}
                        </div>
                        <a class="btn btn-outline btn-sm btn-block" href="{% url 'business:service_detail' s.slug %}">View details</a>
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
            <h2 class="cta-title">Ready to start your {{ service.title|lower }}?</h2>
            <p class="cta-text">Tell us what you need and we will reply within one business day.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}?service={{ service.slug }}">Request a project</a>
    </div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "{{ service.title|escapejs }}",
  "serviceType": "{{ service.title|escapejs }}",
  "provider": {
    "@type": "LocalBusiness",
    "name": "{{ profile.name|escapejs }}",
    "url": "https://techerrorclear.com/",
    "telephone": "{{ profile.phone_href|escapejs }}"
  },
  "areaServed": [
    {"@type": "City", "name": "Pondicherry"},
    {"@type": "City", "name": "Villianur"},
    {"@type": "City", "name": "Chennai"}
  ],
  "description": "{{ service.description|striptags|escapejs }}",
  "offers": {
    "@type": "Offer",
    "priceCurrency": "INR",
    "description": "{{ service.price|default:'On request'|escapejs }}",
    "availability": "https://schema.org/InStock"
  }
}
</script>

{% if content.faqs %}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {% for faq in content.faqs %}
    {
      "@type": "Question",
      "name": "{{ faq.q|escapejs }}",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "{{ faq.a|escapejs }}"
      }
    }{% if not forloop.last %},{% endif %}
    {% endfor %}
  ]
}
</script>
{% endif %}

{% endblock %}
'''
(ROOT / 'templates' / 'business' / 'service_detail.html').write_text(SERVICE_DETAIL_TEMPLATE, encoding='utf-8')
print("OK: wrote templates/business/service_detail.html")

# ─────────────────────────────────────────────────────────────────────
# 3. business/views.py - import + service_detail view
# ─────────────────────────────────────────────────────────────────────
views_path = ROOT / 'business' / 'views.py'
views = views_path.read_text(encoding='utf-8')

if 'get_object_or_404' not in views:
    views = views.replace(
        'from django.shortcuts import redirect, render',
        'from django.shortcuts import get_object_or_404, redirect, render'
    )

if 'SERVICE_CONTENT' not in views:
    views = views.replace(
        'from .models import GalleryImage, Review, Service',
        'from .models import GalleryImage, Review, Service\nfrom .service_content import SERVICE_CONTENT'
    )

if 'def service_detail(' not in views:
    views = views.rstrip() + '''

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)
    content = SERVICE_CONTENT.get(slug, {})
    other_services = (
        Service.objects.filter(is_active=True)
        .exclude(slug=slug)
        .order_by('order', 'id')[:3]
    )
    return render(request, 'business/service_detail.html', {
        'service': service,
        'content': content,
        'other_services': other_services,
    })
'''
views_path.write_text(views, encoding='utf-8')
print("OK: patched business/views.py")

# ─────────────────────────────────────────────────────────────────────
# 4. business/urls.py - add /services/<slug>/ route
# ─────────────────────────────────────────────────────────────────────
urls_path = ROOT / 'business' / 'urls.py'
urls = urls_path.read_text(encoding='utf-8')

if "name='service_detail'" not in urls:
    urls = urls.replace(
        "    path('services/', views.services, name='services'),",
        "    path('services/', views.services, name='services'),\n"
        "    path('services/<slug:slug>/', views.service_detail, name='service_detail'),"
    )
    urls_path.write_text(urls, encoding='utf-8')
    print("OK: added /services/<slug>/ route")
else:
    print("OK: service_detail route already present")

# ─────────────────────────────────────────────────────────────────────
# 5. business/sitemaps.py - add ServiceSitemap
# ─────────────────────────────────────────────────────────────────────
SITEMAPS_SRC = '''from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.utils import timezone

from .models import Service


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


class ServiceSitemap(Sitemap):
    priority = 0.9
    changefreq = 'weekly'

    def items(self):
        return Service.objects.filter(is_active=True).order_by('order', 'id')

    def location(self, obj):
        return reverse('business:service_detail', args=[obj.slug])

    def lastmod(self, obj):
        return timezone.now()
'''
(ROOT / 'business' / 'sitemaps.py').write_text(SITEMAPS_SRC, encoding='utf-8')
print("OK: rewrote business/sitemaps.py (with ServiceSitemap)")

# ─────────────────────────────────────────────────────────────────────
# 6. config/urls.py - register ServiceSitemap
# ─────────────────────────────────────────────────────────────────────
conf_urls_path = ROOT / 'config' / 'urls.py'
cu = conf_urls_path.read_text(encoding='utf-8')

if 'ServiceSitemap' not in cu:
    cu = cu.replace(
        'from business.sitemaps import StaticViewSitemap',
        'from business.sitemaps import StaticViewSitemap, ServiceSitemap'
    )

if "'services': ServiceSitemap" not in cu:
    cu = cu.replace(
        "'static': StaticViewSitemap,",
        "'static': StaticViewSitemap,\n    'services': ServiceSitemap,"
    )

conf_urls_path.write_text(cu, encoding='utf-8')
print("OK: registered ServiceSitemap in config/urls.py")

# ─────────────────────────────────────────────────────────────────────
# 7. services.html - cards link to detail page
# ─────────────────────────────────────────────────────────────────────
svc_path = ROOT / 'templates' / 'business' / 'services.html'
svc = svc_path.read_text(encoding='utf-8')

old_btn = "href=\"{% url 'business:booking' %}?service={{ service.slug }}\">Book this package</a>"
new_btn = "href=\"{% url 'business:service_detail' service.slug %}\">View details</a>"
if old_btn in svc:
    svc = svc.replace(old_btn, new_btn)
    print("OK: services.html card button -> View details")

old_title = '<h2 class="card-title">{{ service.title }}</h2>'
new_title = '<h2 class="card-title"><a href="{% url \'business:service_detail\' service.slug %}" style="color:inherit; text-decoration:none;">{{ service.title }}</a></h2>'
if old_title in svc:
    svc = svc.replace(old_title, new_title)
    print("OK: services.html card title linked")

svc_path.write_text(svc, encoding='utf-8')

# ─────────────────────────────────────────────────────────────────────
# 8. home.html - featured cards link to detail page
# ─────────────────────────────────────────────────────────────────────
home_path = ROOT / 'templates' / 'business' / 'home.html'
home = home_path.read_text(encoding='utf-8')

old_home = "href=\"{% url 'business:booking' %}?service={{ service.slug }}\">Learn more &rarr;</a>"
new_home = "href=\"{% url 'business:service_detail' service.slug %}\">Learn more &rarr;</a>"
if old_home in home:
    home = home.replace(old_home, new_home)
    home_path.write_text(home, encoding='utf-8')
    print("OK: home.html featured card -> detail page")
else:
    print("! home.html featured card link not found — check manually")

# ─────────────────────────────────────────────────────────────────────
# 9. style.css - FAQ accordion styles
# ─────────────────────────────────────────────────────────────────────
css_path = ROOT / 'static' / 'css' / 'style.css'
css = css_path.read_text(encoding='utf-8')

if '.faq-list' not in css:
    css = css.rstrip() + '''

/* FAQ accordion (service detail pages) */
.faq-list { display: flex; flex-direction: column; gap: .75rem; }
.faq-item {
    padding: 1rem 1.25rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
}
.faq-item summary {
    cursor: pointer;
    font-weight: 600;
    color: var(--ink);
    list-style: none;
    display: flex;
    justify-content: space-between;
    gap: 1rem;
}
.faq-item summary::-webkit-details-marker { display: none; }
.faq-item summary::after {
    content: "+";
    color: var(--accent);
    font-weight: 700;
    flex: 0 0 auto;
}
.faq-item[open] summary::after { content: "-"; }
.faq-item p { margin: .75rem 0 0; color: var(--ink-soft); font-size: .9375rem; }
'''
    css_path.write_text(css, encoding='utf-8')
    print("OK: appended FAQ styles to style.css")

# ─────────────────────────────────────────────────────────────────────
# 10. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
print("service_content.py exists   :", (ROOT / 'business' / 'service_content.py').exists())
print("service_detail.html exists  :", (ROOT / 'templates' / 'business' / 'service_detail.html').exists())
v = (ROOT / 'business' / 'views.py').read_text(encoding='utf-8')
print("views: service_detail       :", 'def service_detail(' in v)
print("views: get_object_or_404    :", 'get_object_or_404' in v)
u = (ROOT / 'business' / 'urls.py').read_text(encoding='utf-8')
print("urls: service_detail route  :", 'service_detail' in u)
sm = (ROOT / 'business' / 'sitemaps.py').read_text(encoding='utf-8')
print("sitemaps: ServiceSitemap    :", 'class ServiceSitemap' in sm)
conf = (ROOT / 'config' / 'urls.py').read_text(encoding='utf-8')
print("config: ServiceSitemap      :", 'ServiceSitemap' in conf)
svc = (ROOT / 'templates' / 'business' / 'services.html').read_text(encoding='utf-8')
print("services.html: detail link  :", 'service_detail' in svc)
print("\n=== DONE ===")
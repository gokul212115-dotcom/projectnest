"""setup_project.py — creates all Django project files for ProjectNest."""
from pathlib import Path
import shutil
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')

if not ROOT.exists():
    print(f"ERROR: {ROOT} does not exist")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# --- 1. Folders ----------------------------------------------------
folders = [
    'config', 'business', 'business/migrations',
    'business/management', 'business/management/commands',
    'templates/business', 'static/css', 'static/js',
]
for folder in folders:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)
print(f"✓ Created {len(folders)} folders")

# --- 2. Empty __init__.py markers ----------------------------------
for f in ['config/__init__.py', 'business/__init__.py',
          'business/migrations/__init__.py',
          'business/management/__init__.py',
          'business/management/commands/__init__.py']:
    (ROOT / f).write_text('', encoding='utf-8')
print("✓ Created __init__.py files\n")

# --- 3. File contents ----------------------------------------------
FILES = {}

FILES['manage.py'] = r'''#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Couldn't import Django. Did you run pip install Django?") from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
'''

FILES['requirements.txt'] = r'''Django>=5.0
Pillow>=10.0
'''

FILES['.env.example'] = r'''DJANGO_SECRET_KEY=change-me-to-a-long-random-string
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
'''

FILES['.gitignore'] = r'''__pycache__/
*.py[cod]
.venv/
venv/
db.sqlite3
db.sqlite3-journal
/media/
/staticfiles/
.env
.vscode/
.idea/
*.swp
.DS_Store
Thumbs.db
'''

FILES['manage.ps1'] = r'''& "C:\Users\kulas\AppData\Local\Python\pythoncore-3.15-64\python.exe" manage.py @args
'''

FILES['config/settings.py'] = r'''import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'dev-secret-key-not-for-production-change-me-1234567890'
)

DEBUG = os.environ.get('DJANGO_DEBUG', 'true').lower() == 'true'

ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', '127.0.0.1,localhost').split(',')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'business.apps.BusinessConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'business.context_processors.business_profile',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
'''

FILES['config/urls.py'] = r'''from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('business.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
'''

FILES['config/wsgi.py'] = r'''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
application = get_wsgi_application()
'''

FILES['config/asgi.py'] = r'''import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
application = get_asgi_application()
'''

FILES['business/apps.py'] = r'''from django.apps import AppConfig

class BusinessConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'business'
'''

FILES['business/models.py'] = r'''from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class BusinessProfile(models.Model):
    name = models.CharField(max_length=120, default="ProjectNest")
    tagline = models.CharField(max_length=200, blank=True)
    headline = models.CharField(max_length=200, blank=True)
    intro = models.TextField(blank=True)
    story = models.TextField(blank=True)
    mission = models.TextField(blank=True)

    phone = models.CharField(max_length=40, blank=True)
    phone_href = models.CharField(max_length=40, blank=True,
        help_text="Digits only, e.g. +919500941339")
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    hours = models.CharField(max_length=120, blank=True)

    instagram_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)

    logo = models.ImageField(upload_to='brand/', blank=True, null=True)
    hero_image = models.ImageField(upload_to='brand/', blank=True, null=True)

    stats = models.JSONField(default=list, blank=True,
        help_text='List of {"value": "100+", "label": "Projects delivered"} objects')
    booking_notes = models.TextField(blank=True,
        help_text='One note per line — shown on the booking page sidebar')

    class Meta:
        verbose_name = "Business profile"
        verbose_name_plural = "Business profile"

    def __str__(self):
        return self.name or "Business profile"

    @property
    def booking_notes_list(self):
        return [line.strip() for line in self.booking_notes.splitlines() if line.strip()]


class Service(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.CharField(max_length=60, blank=True,
        help_text='e.g. "From 4,500" or leave blank for "On request"')
    duration = models.CharField(max_length=60, blank=True,
        help_text='e.g. "2-3 weeks"')
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    featured = models.BooleanField(default=False,
        help_text="Show on the homepage")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    title = models.CharField(max_length=120, blank=True)
    caption = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=60, blank=True,
        help_text='Used by the filter chips on the gallery page')
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title or f"Image #{self.pk}"


class Booking(models.Model):
    TIME_CHOICES = [
        ('', 'Any time'),
        ('morning', 'Morning'),
        ('afternoon', 'Afternoon'),
        ('evening', 'Evening'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL,
        null=True, blank=True)
    preferred_date = models.DateField(null=True, blank=True)
    preferred_time = models.CharField(max_length=20, choices=TIME_CHOICES, blank=True)
    message = models.TextField(blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        svc = self.service.title if self.service else 'general enquiry'
        return f"{self.name} — {svc}"


class Review(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    rating = models.PositiveSmallIntegerField(
        default=5,
        choices=[(i, str(i)) for i in range(1, 6)],
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    text = models.TextField()
    approved = models.BooleanField(default=False,
        help_text="Tick to publish on the site")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.rating}★)"
'''

FILES['business/forms.py'] = r'''from django import forms
from .models import Booking, Review


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'service',
                  'preferred_date', 'preferred_time', 'message']
        widgets = {
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
            'message': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'What are you building? Any tech preferences, deadline or deliverables?',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        qs = self.fields['service'].queryset
        self.fields['service'].queryset = qs.filter(is_active=True)
        self.fields['service'].empty_label = 'Choose a package...'


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['name', 'email', 'rating', 'text']
        widgets = {
            'rating': forms.RadioSelect,
            'text': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'What was the project like? What did you love about the delivery?',
            }),
        }
'''

FILES['business/views.py'] = r'''from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import redirect, render

from .forms import BookingForm, ReviewForm
from .models import GalleryImage, Review, Service


def home(request):
    featured_services = Service.objects.filter(
        is_active=True, featured=True
    ).order_by('order', 'id')[:3]
    featured_images = GalleryImage.objects.all().order_by('order', 'id')[:6]
    latest_reviews = Review.objects.filter(approved=True).order_by('-created_at')[:3]
    return render(request, 'business/home.html', {
        'featured_services': featured_services,
        'featured_images': featured_images,
        'latest_reviews': latest_reviews,
    })


def about(request):
    return render(request, 'business/about.html')


def services(request):
    return render(request, 'business/services.html', {
        'services': Service.objects.filter(is_active=True).order_by('order', 'id'),
    })


def gallery(request):
    images = GalleryImage.objects.all().order_by('order', 'id')
    categories = list(
        images.exclude(category='')
        .values_list('category', flat=True)
        .distinct()
    )
    return render(request, 'business/gallery.html', {
        'images': images,
        'categories': categories,
    })


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(
                request,
                f"Thanks {obj.name} — we received your request and will reply within one business day."
            )
            return redirect('business:booking')
    else:
        initial = {}
        slug = request.GET.get('service')
        if slug:
            svc = Service.objects.filter(slug=slug, is_active=True).first()
            if svc:
                initial['service'] = svc
        form = BookingForm(initial=initial)

    return render(request, 'business/booking.html', {'form': form})


def reviews(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.approved = False
            review.save()
            messages.success(
                request,
                "Thanks for your review — it will appear once we've read it (usually within a day)."
            )
            return redirect('business:reviews')
    else:
        form = ReviewForm()

    qs = Review.objects.filter(approved=True).order_by('-created_at')
    avg = qs.aggregate(avg=Avg('rating'))['avg'] or 0
    return render(request, 'business/reviews.html', {
        'reviews': qs,
        'average_rating': avg,
        'review_count': qs.count(),
        'form': form,
    })
'''

FILES['business/urls.py'] = r'''from django.urls import path
from . import views

app_name = 'business'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('gallery/', views.gallery, name='gallery'),
    path('booking/', views.booking, name='booking'),
    path('reviews/', views.reviews, name='reviews'),
]
'''

FILES['business/context_processors.py'] = r'''from .models import BusinessProfile


def business_profile(request):
    profile = BusinessProfile.objects.first()
    if profile is None:
        profile = BusinessProfile(
            name="ProjectNest",
            tagline="Project development, done properly",
            headline="From idea to working project.",
            intro="Run 'python manage.py seed_data' to populate content.",
        )
    return {'profile': profile}
'''

FILES['business/admin.py'] = r'''from django.contrib import admin
from .models import BusinessProfile, Service, GalleryImage, Booking, Review


@admin.register(BusinessProfile)
class BusinessProfileAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Identity",   {'fields': ['name', 'tagline', 'headline', 'intro', 'logo']}),
        ("About page", {'fields': ['story', 'mission']}),
        ("Contact",    {'fields': ['phone', 'phone_href', 'email', 'address', 'hours']}),
        ("Socials",    {'fields': ['instagram_url', 'facebook_url', 'twitter_url']}),
        ("Homepage",   {'fields': ['hero_image', 'stats']}),
        ("Booking page", {'fields': ['booking_notes']}),
    ]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'duration', 'featured', 'is_active', 'order')
    list_editable = ('featured', 'is_active', 'order')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description')


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'category', 'order')
    list_editable = ('category', 'order')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'service', 'preferred_date',
                    'preferred_time', 'status', 'created_at')
    list_filter = ('status', 'service')
    list_editable = ('status',)
    search_fields = ('name', 'email', 'phone', 'message')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'approved', 'created_at')
    list_filter = ('approved', 'rating')
    list_editable = ('approved',)
    search_fields = ('name', 'text')
    readonly_fields = ('created_at',)
    actions = ('approve_reviews', 'unapprove_reviews')

    @admin.action(description="Approve selected reviews")
    def approve_reviews(self, request, queryset):
        updated = queryset.update(approved=True)
        self.message_user(request, f"Approved {updated} review(s).")

    @admin.action(description="Unapprove selected reviews")
    def unapprove_reviews(self, request, queryset):
        updated = queryset.update(approved=False)
        self.message_user(request, f"Unapproved {updated} review(s).")
'''

FILES['business/management/commands/seed_data.py'] = r'''from django.core.management.base import BaseCommand
from business.models import BusinessProfile, Service, GalleryImage, Review


class Command(BaseCommand):
    help = "Seed initial ProjectNest content (safe to re-run — uses get_or_create)"

    def handle(self, *args, **options):
        profile, created = BusinessProfile.objects.get_or_create(pk=1, defaults={
            'name': 'ProjectNest',
            'tagline': 'Project development, done properly',
            'headline': 'From idea to working project.',
            'intro': (
                'ProjectNest turns your idea into working software — mini projects, '
                'full projects, web apps and documentation, built with clean code and honest support.'
            ),
            'story': (
                'ProjectNest started as a home-based studio helping students and small '
                'businesses turn their ideas into working software. What began with a few '
                'mini projects for friends grew into a full project development service — '
                'web apps, mobile builds, databases and complete documentation.\n\n'
                'We still work the same way: one project at a time, direct communication, '
                'and code that actually runs after delivery.'
            ),
            'mission': (
                'To make project development simple, affordable and genuinely useful — '
                'delivering working code, clear documentation and honest support.'
            ),
            'phone': '+91 95009 41339',
            'phone_href': '+919500941339',
            'email': '',
            'address': 'Home-based studio\nRemote-first, on-site by appointment',
            'hours': 'Mon – Sun, 8:00 AM – 4:00 PM',
            'stats': [
                {'value': '100+', 'label': 'Projects delivered'},
                {'value': '10+',  'label': 'Tech stacks'},
                {'value': '24h',  'label': 'Average reply time'},
            ],
            'booking_notes': (
                '50% advance to start, balance on delivery.\n'
                'All projects include source code, setup guide and README.\n'
                'Free revisions within 7 days of delivery.\n'
                'Viva / demo support included on request.'
            ),
        })
        self.stdout.write(self.style.SUCCESS('Profile created') if created else 'Profile already exists')

        services = [
            {'slug': 'mini-project', 'title': 'Mini Project',
             'description': 'A compact, working project with clean source code, setup guide and a short report — ideal for academic submissions.',
             'price': 'From ₹4,500', 'duration': '2–3 weeks', 'featured': True, 'order': 1},
            {'slug': 'full-project', 'title': 'Full Project',
             'description': 'End-to-end project with complete documentation, report, presentation slides and viva / demo support.',
             'price': 'From ₹9,500', 'duration': '4–6 weeks', 'featured': True, 'order': 2},
            {'slug': 'web-app', 'title': 'Web Application',
             'description': 'Responsive web apps built with Django, React or plain HTML / CSS / JS — dashboards, portals and small business sites.',
             'price': 'From ₹12,000', 'duration': '3–5 weeks', 'featured': True, 'order': 3},
            {'slug': 'mobile-app', 'title': 'Mobile App',
             'description': 'Cross-platform Android / iOS apps with clean UI, offline support and optional backend integration.',
             'price': 'From ₹15,000', 'duration': '4–8 weeks', 'featured': False, 'order': 4},
            {'slug': 'backend', 'title': 'Database & Backend',
             'description': 'Database design, APIs and server-side logic — MySQL, PostgreSQL, SQLite, Firebase or REST.',
             'price': 'From ₹6,500', 'duration': '1–3 weeks', 'featured': False, 'order': 5},
            {'slug': 'documentation', 'title': 'Documentation & Report',
             'description': 'Project report, synopsis, user manual, diagrams and presentation slides — ready to submit.',
             'price': 'From ₹1,500', 'duration': '2–5 days', 'featured': False, 'order': 6},
        ]
        for s in services:
            Service.objects.get_or_create(slug=s['slug'], defaults=s)
        self.stdout.write(self.style.SUCCESS(f"Services: {Service.objects.count()}"))

        gallery_items = [
            {'title': 'Inventory dashboard', 'caption': 'Django + SQLite', 'category': 'Web', 'order': 1},
            {'title': 'Attendance tracker', 'caption': 'Python + Tkinter', 'category': 'Mini Project', 'order': 2},
            {'title': 'College management system', 'caption': 'Full docs + slides', 'category': 'Full Project', 'order': 3},
            {'title': 'Expense tracker', 'caption': 'React Native', 'category': 'Mobile App', 'order': 4},
            {'title': 'Booking REST API', 'caption': 'Django REST', 'category': 'Backend', 'order': 5},
            {'title': 'Salon booking site', 'caption': 'HTML · CSS · JS', 'category': 'Web', 'order': 6},
        ]
        for g in gallery_items:
            GalleryImage.objects.get_or_create(title=g['title'], defaults=g)
        self.stdout.write(self.style.SUCCESS(f"Gallery: {GalleryImage.objects.count()}"))

        reviews = [
            {'name': 'Arjun K.', 'rating': 5,
             'text': 'Delivered my full project on time with clear docs. Viva support was a bonus.',
             'approved': True},
            {'name': 'Meera S.', 'rating': 5,
             'text': 'Needed a small web app quickly — got it working and well-documented within two weeks.',
             'approved': True},
            {'name': 'Rahul V.', 'rating': 5,
             'text': 'Honest pricing, patient replies, and the code actually ran on first try.',
             'approved': True},
        ]
        for r in reviews:
            Review.objects.get_or_create(name=r['name'], defaults=r)
        self.stdout.write(self.style.SUCCESS(f"Reviews: {Review.objects.count()}"))
        self.stdout.write(self.style.SUCCESS("Done."))
'''

FILES['templates/business/base.html'] = r'''{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{{ profile.name }}{% endblock %}</title>
    <meta name="description" content="{% block meta_description %}{{ profile.tagline }}{% endblock %}">
    <link rel="icon" href="data:,">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
    <a class="skip-link" href="#main">Skip to content</a>

    <header class="site-header" id="site-header">
        <div class="container header-inner">
            <a class="brand" href="{% url 'business:home' %}">
                {% if profile.logo %}
                    <img class="brand-logo" src="{{ profile.logo.url }}" alt="{{ profile.name }} logo">
                {% else %}
                    <span class="brand-mark" aria-hidden="true">{{ profile.name|slice:":1" }}</span>
                {% endif %}
                <span class="brand-text">
                    <span class="brand-name">{{ profile.name }}</span>
                    <span class="brand-tagline">{{ profile.tagline }}</span>
                </span>
            </a>

            <button class="nav-toggle" type="button" aria-expanded="false"
                    aria-controls="primary-nav" aria-label="Toggle navigation">
                <span class="nav-toggle-bar"></span>
                <span class="nav-toggle-bar"></span>
                <span class="nav-toggle-bar"></span>
            </button>

            <nav class="site-nav" id="primary-nav" aria-label="Primary">
                <ul class="nav-list">
                    <li><a class="nav-link{% if request.resolver_match.url_name == 'home' %} is-active{% endif %}" href="{% url 'business:home' %}">Home</a></li>
                    <li><a class="nav-link{% if request.resolver_match.url_name == 'about' %} is-active{% endif %}" href="{% url 'business:about' %}">About</a></li>
                    <li><a class="nav-link{% if request.resolver_match.url_name == 'services' %} is-active{% endif %}" href="{% url 'business:services' %}">Services</a></li>
                    <li><a class="nav-link{% if request.resolver_match.url_name == 'gallery' %} is-active{% endif %}" href="{% url 'business:gallery' %}">Gallery</a></li>
                    <li><a class="nav-link{% if request.resolver_match.url_name == 'reviews' %} is-active{% endif %}" href="{% url 'business:reviews' %}">Reviews</a></li>
                </ul>
                <a class="btn btn-primary btn-sm nav-cta" href="{% url 'business:booking' %}">Book a project</a>
            </nav>
        </div>
    </header>

    {% if messages %}
        <div class="container">
            <ul class="messages" role="status">
                {% for message in messages %}
                    <li class="message message-{{ message.tags|default:'info' }}">{{ message }}</li>
                {% endfor %}
            </ul>
        </div>
    {% endif %}

    <main id="main">
        {% block content %}{% endblock %}
    </main>

    <footer class="site-footer">
        <div class="container footer-grid">
            <div class="footer-brand">
                <a class="brand brand--footer" href="{% url 'business:home' %}">
                    <span class="brand-mark" aria-hidden="true">{{ profile.name|slice:":1" }}</span>
                    <span class="brand-text"><span class="brand-name">{{ profile.name }}</span></span>
                </a>
                <p class="footer-text">{{ profile.intro|truncatewords:28 }}</p>
                <ul class="social-list">
                    {% if profile.instagram_url %}<li><a href="{{ profile.instagram_url }}" target="_blank" rel="noopener">Instagram</a></li>{% endif %}
                    {% if profile.facebook_url %}<li><a href="{{ profile.facebook_url }}" target="_blank" rel="noopener">Facebook</a></li>{% endif %}
                    {% if profile.twitter_url %}<li><a href="{{ profile.twitter_url }}" target="_blank" rel="noopener">X</a></li>{% endif %}
                </ul>
            </div>

            <div class="footer-col">
                <h3 class="footer-heading">Explore</h3>
                <ul class="footer-links">
                    <li><a href="{% url 'business:home' %}">Home</a></li>
                    <li><a href="{% url 'business:about' %}">About</a></li>
                    <li><a href="{% url 'business:services' %}">Services</a></li>
                    <li><a href="{% url 'business:gallery' %}">Gallery</a></li>
                    <li><a href="{% url 'business:reviews' %}">Reviews</a></li>
                    <li><a href="{% url 'business:booking' %}">Book a project</a></li>
                </ul>
            </div>

            <div class="footer-col">
                <h3 class="footer-heading">Get in touch</h3>
                <ul class="footer-contact">
                    {% if profile.phone %}<li><a href="tel:{{ profile.phone_href|default:profile.phone }}">{{ profile.phone }}</a></li>{% endif %}
                    {% if profile.email %}<li><a href="mailto:{{ profile.email }}">{{ profile.email }}</a></li>{% endif %}
                    {% if profile.address %}<li>{{ profile.address|linebreaksbr }}</li>{% endif %}
                    {% if profile.hours %}<li>{{ profile.hours|linebreaksbr }}</li>{% endif %}
                </ul>
            </div>
        </div>

        <div class="container footer-bottom">
            <p>&copy; {% now "Y" %} {{ profile.name }}. All rights reserved.</p>
            <p class="footer-note">Built with Django.</p>
        </div>
    </footer>

    <script src="{% static 'js/script.js' %}"></script>
</body>
</html>
'''

FILES['templates/business/home.html'] = r'''{% extends "business/base.html" %}
{% block title %}{{ profile.name }} — {{ profile.tagline }}{% endblock %}

{% block content %}

<section class="hero">
    <div class="hero-bg">
        {% if profile.hero_image %}<img src="{{ profile.hero_image.url }}" alt="">{% endif %}
    </div>
    <div class="container hero-inner">
        <p class="eyebrow">{{ profile.tagline }}</p>
        <h1 class="hero-title">{{ profile.headline }}</h1>
        <p class="hero-text">{{ profile.intro }}</p>
        <div class="hero-actions">
            <a class="btn btn-primary" href="{% url 'business:booking' %}">Book a project</a>
            <a class="btn btn-ghost" href="{% url 'business:gallery' %}">View the work</a>
        </div>
    </div>
</section>

{% if profile.stats %}
<section class="strip">
    <div class="container strip-grid">
        {% for stat in profile.stats %}
            <div class="strip-item">
                <p class="strip-value">{{ stat.value }}</p>
                <p class="strip-label">{{ stat.label }}</p>
            </div>
        {% endfor %}
    </div>
</section>
{% endif %}

<section class="section">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">What we do</p>
            <h2 class="section-title">Projects built around your goal</h2>
            <p class="section-text">Every package is tailored to what you actually need — from a single mini project to a complete application with documentation.</p>
        </div>
        {% if featured_services %}
            <div class="grid grid-3">
                {% for service in featured_services %}
                    <article class="card service-card" data-reveal>
                        <div class="card-media">
                            {% if service.image %}
                                <img src="{{ service.image.url }}" alt="{{ service.title }}" loading="lazy">
                            {% else %}
                                <div class="media-placeholder">{{ service.title }}</div>
                            {% endif %}
                        </div>
                        <div class="card-body">
                            <h3 class="card-title">{{ service.title }}</h3>
                            <p class="card-text">{{ service.description|truncatewords:22 }}</p>
                            <div class="card-meta">
                                <span class="price">{{ service.price|default:"On request" }}</span>
                                {% if service.duration %}<span class="duration">{{ service.duration }}</span>{% endif %}
                            </div>
                            <a class="btn btn-outline btn-sm btn-block" href="{% url 'business:booking' %}?service={{ service.slug }}">Learn more &rarr;</a>
                        </div>
                    </article>
                {% endfor %}
            </div>
        {% else %}
            <p class="empty-state">No services published yet — run manage.py seed_data or add some in /admin/.</p>
        {% endif %}
        <div class="section-actions">
            <a class="btn btn-outline" href="{% url 'business:services' %}">See all services</a>
        </div>
    </div>
</section>

{% if featured_images %}
<section class="section section--alt">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">Recent work</p>
            <h2 class="section-title">From the portfolio</h2>
        </div>
        <div class="gallery-grid">
            {% for image in featured_images %}
                <figure class="gallery-item" data-reveal>
                    {% if image.image %}
                        <img src="{{ image.image.url }}" alt="{{ image.title|default:'Gallery image' }}" loading="lazy">
                    {% else %}
                        <div class="media-placeholder">{{ image.title|default:"Sample" }}</div>
                    {% endif %}
                    {% if image.title %}
                        <figcaption class="gallery-caption"><span class="gallery-title">{{ image.title }}</span></figcaption>
                    {% endif %}
                </figure>
            {% endfor %}
        </div>
        <div class="section-actions">
            <a class="btn btn-outline" href="{% url 'business:gallery' %}">Browse the full gallery</a>
        </div>
    </div>
</section>
{% endif %}

{% if latest_reviews %}
<section class="section">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">Kind words</p>
            <h2 class="section-title">What clients say</h2>
        </div>
        <div class="grid grid-3">
            {% for review in latest_reviews %}
                <article class="card review-card" data-reveal>
                    <div class="review-head">
                        <p class="review-name">{{ review.name }}</p>
                        <p class="review-date">{{ review.created_at|date:"M j, Y" }}</p>
                    </div>
                    <span class="stars" role="img" aria-label="Rated {{ review.rating }} out of 5">
                        <span class="stars-base" aria-hidden="true">★★★★★</span>
                        <span class="stars-fill" style="width: {% widthratio review.rating 5 100 %}%" aria-hidden="true">★★★★★</span>
                    </span>
                    <p class="review-text">{{ review.text|truncatewords:30 }}</p>
                </article>
            {% endfor %}
        </div>
        <div class="section-actions">
            <a class="btn btn-outline" href="{% url 'business:reviews' %}">Read all reviews</a>
        </div>
    </div>
</section>
{% endif %}

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Ready to start your project?</h2>
            <p class="cta-text">Tell us what you have in mind and we will get back to you within one business day.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
    </div>
</section>

{% endblock %}
'''

FILES['templates/business/about.html'] = r'''{% extends "business/base.html" %}
{% block title %}About — {{ profile.name }}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Our story</p>
        <h1 class="page-title">About {{ profile.name }}</h1>
        <p class="page-text">{{ profile.tagline }}</p>
    </div>
</section>

<section class="section">
    <div class="container split">
        <div class="split-main">
            <h2 class="section-title">How it started</h2>
            <div class="prose">{{ profile.story|linebreaks }}</div>

            <h2 class="section-title">Our mission</h2>
            <div class="prose">{{ profile.mission|linebreaks }}</div>
        </div>

        <aside class="split-aside">
            <div class="panel">
                <h3 class="panel-title">Studio details</h3>
                <ul class="info-list">
                    {% if profile.phone %}<li class="info-item"><span class="info-label">Phone</span><span class="info-value"><a href="tel:{{ profile.phone_href|default:profile.phone }}">{{ profile.phone }}</a></span></li>{% endif %}
                    {% if profile.email %}<li class="info-item"><span class="info-label">Email</span><span class="info-value"><a href="mailto:{{ profile.email }}">{{ profile.email }}</a></span></li>{% endif %}
                    {% if profile.address %}<li class="info-item"><span class="info-label">Studio</span><span class="info-value">{{ profile.address|linebreaksbr }}</span></li>{% endif %}
                    {% if profile.hours %}<li class="info-item"><span class="info-label">Hours</span><span class="info-value">{{ profile.hours|linebreaksbr }}</span></li>{% endif %}
                </ul>
                <a class="btn btn-primary btn-block" href="{% url 'business:booking' %}">Book a project</a>
            </div>
        </aside>
    </div>
</section>

<section class="section section--alt">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">What we value</p>
            <h2 class="section-title">Three things we never compromise on</h2>
        </div>
        <div class="grid grid-3">
            <article class="card value-card" data-reveal>
                <span class="value-number">01</span>
                <h3 class="card-title">Working code</h3>
                <p class="card-text">Everything we deliver runs on your machine — with a setup guide so you can reproduce it in minutes.</p>
            </article>
            <article class="card value-card" data-reveal>
                <span class="value-number">02</span>
                <h3 class="card-title">Clear scope</h3>
                <p class="card-text">You know what you are getting before we start. No hidden features, no surprise invoices.</p>
            </article>
            <article class="card value-card" data-reveal>
                <span class="value-number">03</span>
                <h3 class="card-title">Honest support</h3>
                <p class="card-text">We answer questions after delivery — viva help, tweaks, and small fixes are included.</p>
            </article>
        </div>
    </div>
</section>

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Let's work together</h2>
            <p class="cta-text">Have a project in mind? We would love to hear about it.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Request a project</a>
    </div>
</section>

{% endblock %}
'''

FILES['templates/business/services.html'] = r'''{% extends "business/base.html" %}
{% block title %}Services — {{ profile.name }}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">What we offer</p>
        <h1 class="page-title">Services &amp; pricing</h1>
        <p class="page-text">Clear packages, flexible options. Every project includes a short consultation, clean source code and a setup guide.</p>
    </div>
</section>

<section class="section">
    <div class="container">
        {% if services %}
            <div class="grid grid-3">
                {% for service in services %}
                    <article class="card service-card" data-reveal>
                        <div class="card-media">
                            {% if service.image %}
                                <img src="{{ service.image.url }}" alt="{{ service.title }}" loading="lazy">
                            {% else %}
                                <div class="media-placeholder">{{ service.title }}</div>
                            {% endif %}
                        </div>
                        <div class="card-body">
                            <h2 class="card-title">{{ service.title }}</h2>
                            <p class="card-text">{{ service.description|linebreaksbr }}</p>
                            <div class="card-meta">
                                <span class="price">{{ service.price|default:"On request" }}</span>
                                {% if service.duration %}<span class="duration">{{ service.duration }}</span>{% endif %}
                            </div>
                            <a class="btn btn-outline btn-sm btn-block" href="{% url 'business:booking' %}?service={{ service.slug }}">Book this package</a>
                        </div>
                    </article>
                {% endfor %}
            </div>
        {% else %}
            <p class="empty-state">No services are currently available.</p>
        {% endif %}
    </div>
</section>

<section class="section section--alt">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">How it works</p>
            <h2 class="section-title">Four simple steps</h2>
        </div>
        <ol class="steps">
            <li class="step"><span class="step-number">1</span><h3 class="step-title">Get in touch</h3><p class="step-text">Send a booking request with your idea, timeline and the package you have in mind.</p></li>
            <li class="step"><span class="step-number">2</span><h3 class="step-title">Plan the project</h3><p class="step-text">We confirm scope, technologies and deliverables, then lock a schedule together.</p></li>
            <li class="step"><span class="step-number">3</span><h3 class="step-title">Build</h3><p class="step-text">We build in milestones and share progress at each step so you can review early.</p></li>
            <li class="step"><span class="step-number">4</span><h3 class="step-title">Delivery</h3><p class="step-text">You receive the source code, setup guide, documentation and a walkthrough call.</p></li>
        </ol>
    </div>
</section>

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Not sure which package fits?</h2>
            <p class="cta-text">Send us a note and we will recommend the right option — no obligation.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Ask a question</a>
    </div>
</section>

{% endblock %}
'''

FILES['templates/business/gallery.html'] = r'''{% extends "business/base.html" %}
{% block title %}Gallery — {{ profile.name }}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Portfolio</p>
        <h1 class="page-title">Selected work</h1>
        <p class="page-text">A small selection of recent projects. Every build here was delivered with source code, documentation and a setup guide.</p>
    </div>
</section>

<section class="section">
    <div class="container">
        {% if categories %}
            <div class="gallery-filters" role="group" aria-label="Filter projects by category">
                <button class="chip is-active" type="button" data-filter="all" aria-pressed="true">All</button>
                {% for category in categories %}
                    <button class="chip" type="button" data-filter="{{ category }}" aria-pressed="false">{{ category }}</button>
                {% endfor %}
            </div>
        {% endif %}

        {% if images %}
            <div class="gallery-grid">
                {% for image in images %}
                    <figure class="gallery-item" data-category="{{ image.category }}" data-reveal>
                        {% if image.image %}
                            <img src="{{ image.image.url }}" alt="{{ image.title|default:'Gallery image' }}" loading="lazy">
                        {% else %}
                            <div class="media-placeholder">{{ image.title|default:"Sample" }}</div>
                        {% endif %}
                        <figcaption class="gallery-caption">
                            {% if image.title %}<span class="gallery-title">{{ image.title }}</span>{% endif %}
                            {% if image.caption %}<span class="gallery-sub">{{ image.caption }}</span>{% endif %}
                        </figcaption>
                    </figure>
                {% endfor %}
            </div>
        {% else %}
            <p class="empty-state">No images have been uploaded yet.</p>
        {% endif %}
    </div>
</section>

<section class="cta-band">
    <div class="container cta-inner">
        <div>
            <h2 class="cta-title">Like what you see?</h2>
            <p class="cta-text">Let's build something similar for you.</p>
        </div>
        <a class="btn btn-primary" href="{% url 'business:booking' %}">Book a project</a>
    </div>
</section>

{% endblock %}
'''

FILES['templates/business/booking.html'] = r'''{% extends "business/base.html" %}
{% block title %}Book a project — {{ profile.name }}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Booking</p>
        <h1 class="page-title">Request a project</h1>
        <p class="page-text">Fill in the form and we will confirm scope and availability within one business day. No payment is required at this stage.</p>
    </div>
</section>

<section class="section">
    <div class="container split split--form">
        <div class="split-main">
            <form class="form-card" method="post" novalidate>
                {% csrf_token %}

                {% if form.non_field_errors %}
                    <div class="form-errors" role="alert">
                        {% for error in form.non_field_errors %}<p>{{ error }}</p>{% endfor %}
                    </div>
                {% endif %}

                <div class="form-grid">
                    <div class="field">
                        <label for="{{ form.name.id_for_label }}">Full name</label>
                        {{ form.name }}
                        {% if form.name.errors %}<p class="field-error">{{ form.name.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field">
                        <label for="{{ form.email.id_for_label }}">Email address</label>
                        {{ form.email }}
                        {% if form.email.errors %}<p class="field-error">{{ form.email.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field">
                        <label for="{{ form.phone.id_for_label }}">Phone number</label>
                        {{ form.phone }}
                        {% if form.phone.errors %}<p class="field-error">{{ form.phone.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field">
                        <label for="{{ form.service.id_for_label }}">Project type</label>
                        {{ form.service }}
                        {% if form.service.errors %}<p class="field-error">{{ form.service.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field">
                        <label for="{{ form.preferred_date.id_for_label }}">Preferred start date</label>
                        {{ form.preferred_date }}
                        {% if form.preferred_date.errors %}<p class="field-error">{{ form.preferred_date.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field">
                        <label for="{{ form.preferred_time.id_for_label }}">Preferred contact time</label>
                        {{ form.preferred_time }}
                        {% if form.preferred_time.errors %}<p class="field-error">{{ form.preferred_time.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field field--full">
                        <label for="{{ form.message.id_for_label }}">Tell us about your project</label>
                        {{ form.message }}
                        {% if form.message.errors %}<p class="field-error">{{ form.message.errors.0 }}</p>{% endif %}
                    </div>
                </div>

                <div class="form-actions">
                    <button class="btn btn-primary" type="submit">Send project request</button>
                    <p class="form-note">We reply to every request within one business day.</p>
                </div>
            </form>
        </div>

        <aside class="split-aside">
            <div class="panel">
                <h3 class="panel-title">Studio details</h3>
                <ul class="info-list">
                    {% if profile.phone %}<li class="info-item"><span class="info-label">Phone</span><span class="info-value"><a href="tel:{{ profile.phone_href|default:profile.phone }}">{{ profile.phone }}</a></span></li>{% endif %}
                    {% if profile.email %}<li class="info-item"><span class="info-label">Email</span><span class="info-value"><a href="mailto:{{ profile.email }}">{{ profile.email }}</a></span></li>{% endif %}
                    {% if profile.address %}<li class="info-item"><span class="info-label">Studio</span><span class="info-value">{{ profile.address|linebreaksbr }}</span></li>{% endif %}
                    {% if profile.hours %}<li class="info-item"><span class="info-label">Hours</span><span class="info-value">{{ profile.hours|linebreaksbr }}</span></li>{% endif %}
                </ul>
            </div>

            {% if profile.booking_notes_list %}
                <div class="panel panel--soft">
                    <h3 class="panel-title">Good to know</h3>
                    <ul class="check-list">
                        {% for note in profile.booking_notes_list %}<li>{{ note }}</li>{% endfor %}
                    </ul>
                </div>
            {% endif %}
        </aside>
    </div>
</section>

{% endblock %}
'''

FILES['templates/business/reviews.html'] = r'''{% extends "business/base.html" %}
{% block title %}Reviews — {{ profile.name }}{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Testimonials</p>
        <h1 class="page-title">Client reviews</h1>
        <p class="page-text">We only publish reviews from real projects. If you have worked with us, we would love to hear how it went.</p>
    </div>
</section>

<section class="section">
    <div class="container">
        <div class="rating-summary">
            <p class="rating-score">{{ average_rating|floatformat:1|default:"—" }}</p>
            <span class="stars stars--lg" role="img" aria-label="Average rating {{ average_rating|floatformat:1 }} out of 5">
                <span class="stars-base" aria-hidden="true">★★★★★</span>
                <span class="stars-fill" style="width: {% widthratio average_rating 5 100 %}%" aria-hidden="true">★★★★★</span>
            </span>
            <p class="rating-count">Based on {{ review_count|default:0 }} review{{ review_count|pluralize }}</p>
        </div>

        {% if reviews %}
            <div class="grid grid-3">
                {% for review in reviews %}
                    <article class="card review-card" data-reveal>
                        <div class="review-head">
                            <p class="review-name">{{ review.name }}</p>
                            <p class="review-date">{{ review.created_at|date:"M j, Y" }}</p>
                        </div>
                        <span class="stars" role="img" aria-label="Rated {{ review.rating }} out of 5">
                            <span class="stars-base" aria-hidden="true">★★★★★</span>
                            <span class="stars-fill" style="width: {% widthratio review.rating 5 100 %}%" aria-hidden="true">★★★★★</span>
                        </span>
                        <p class="review-text">{{ review.text|linebreaksbr }}</p>
                    </article>
                {% endfor %}
            </div>
        {% else %}
            <p class="empty-state">No reviews have been published yet. Be the first!</p>
        {% endif %}
    </div>
</section>

<section class="section section--alt">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">Share your experience</p>
            <h2 class="section-title">Leave a review</h2>
            <p class="section-text">Reviews are read by a human before they appear on the site, so yours may take a day or two to show up.</p>
        </div>

        <form class="form-card form-card--narrow" method="post" novalidate>
            {% csrf_token %}

            {% if form.non_field_errors %}
                <div class="form-errors" role="alert">
                    {% for error in form.non_field_errors %}<p>{{ error }}</p>{% endfor %}
                </div>
            {% endif %}

            <div class="form-grid">
                <div class="field">
                    <label for="{{ form.name.id_for_label }}">Your name</label>
                    {{ form.name }}
                    {% if form.name.errors %}<p class="field-error">{{ form.name.errors.0 }}</p>{% endif %}
                </div>
                <div class="field">
                    <label for="{{ form.email.id_for_label }}">Email address <span class="field-hint">(not published)</span></label>
                    {{ form.email }}
                    {% if form.email.errors %}<p class="field-error">{{ form.email.errors.0 }}</p>{% endif %}
                </div>
                <fieldset class="field field--full rating-field">
                    <legend>Your rating</legend>
                    <div class="rating-options">
                        {% for radio in form.rating %}
                            <label class="rating-option" for="{{ radio.id_for_label }}">
                                {{ radio.tag }}
                                <span class="rating-star" aria-hidden="true">★</span>
                                <span class="rating-value">{{ radio.choice_label }}</span>
                            </label>
                        {% endfor %}
                    </div>
                    {% if form.rating.errors %}<p class="field-error">{{ form.rating.errors.0 }}</p>{% endif %}
                </fieldset>
                <div class="field field--full">
                    <label for="{{ form.text.id_for_label }}">Your review</label>
                    {{ form.text }}
                    {% if form.text.errors %}<p class="field-error">{{ form.text.errors.0 }}</p>{% endif %}
                </div>
            </div>

            <div class="form-actions">
                <button class="btn btn-primary" type="submit">Submit review</button>
            </div>
        </form>
    </div>
</section>

{% endblock %}
'''

# --- 4. Write all files --------------------------------------------
print("Writing files...")
for relpath, content in FILES.items():
    path = ROOT / relpath
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
    print(f"  ✓ {relpath}")

# --- 5. Copy CSS + JS from frontend --------------------------------
print("\nCopying static assets from frontend/...")
for src, dst in [('frontend/css/style.css', 'static/css/style.css'),
                 ('frontend/js/script.js',  'static/js/script.js')]:
    src_p, dst_p = ROOT / src, ROOT / dst
    if src_p.exists():
        shutil.copyfile(src_p, dst_p)
        print(f"  ✓ {src} → {dst}")
    else:
        print(f"  ! {src} missing — skipped")

print("\n" + "=" * 60)
print("DONE — all files created")
print("=" * 60)
print("\nNext commands:\n")
print('  cd "C:\\Users\\kulas\\OneDrive\\Desktop\\my_professional_site"')
print('  $py = "C:\\Users\\kulas\\AppData\\Local\\Python\\pythoncore-3.15-64\\python.exe"')
print('  & $py manage.py makemigrations business')
print('  & $py manage.py migrate')
print('  & $py manage.py seed_data')
print('  & $py manage.py createsuperuser')
print('  & $py manage.py runserver')
from django.contrib import messages
from django.db.models import Avg, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.contrib import messages
from django.db.models import Avg
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .forms import BookingForm, ContactForm, ReviewForm
from .models import GalleryImage, Post, Review, Service
from .service_content import SERVICE_CONTENT
from .notifications import (
    send_booking_notification,
    send_booking_ack_to_customer,
    send_review_notification,
    send_review_ack_to_customer,
    send_contact_notification,
    send_contact_ack_to_customer,
)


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
            # Honeypot — bots fill the hidden field, drop the submission silently
            if form.cleaned_data.get('website'):
                return redirect('business:booking_thank_you')
            obj = form.save()
            send_booking_notification(obj)
            send_booking_ack_to_customer(obj)
            request.session['last_booking_name'] = obj.name
            return redirect('business:booking_thank_you')
    else:
        initial = {}
        slug = request.GET.get('service')
        if slug:
            svc = Service.objects.filter(slug=slug, is_active=True).first()
            if svc:
                initial['service'] = svc
        form = BookingForm(initial=initial)

    return render(request, 'business/booking.html', {'form': form})


def booking_thank_you(request):
    name = request.session.pop('last_if form.is_valid_name', None)
    return render(request, 'business/thank-you.html', {
        'eyebrow': 'Booking received',
        'page_title': 'Booking received',
        'heading': f'Thank you, {name}!' if name else 'Thank you!',
        'message': 'Your booking request has been received.',
        'detail': 'We will get back to you within one business day. '
                  'A confirmation email is on its way to your inbox — '
                  'check spam if you do not see it.',
        'cta_url': reverse('business:home'),
        'cta_label': 'Back to home',
        'secondary_url': reverse('business:services'),
        'secondary_label': 'Browse services',
    })


def reviews(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            # Honeypot — bots fill the hidden field, drop the submission silently
            if form.cleaned_data.get('website'):
                return redirect('business:review_thank_you')
            review = form.save(commit=False)
            review.approved = False
            review.save()
            send_review_notification(review)
            send_review_ack_to_customer(review)
            request.session['last_review_name'] = review.name
            return redirect('business:review_thank_you')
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


def review_thank_you(request):
    name = request.session.pop('last_review_name', None)
    return render(request, 'business/thank-you.html', {
        'eyebrow': 'Review received',
        'page_title': 'Review received',
        'heading': f'Thanks, {name}!' if name else 'Thanks for your review!',
        'message': 'Your review is in our moderation queue.',
        'detail': 'We read every review before publishing, so yours will go live '
                  'within a day or two.',
        'cta_url': reverse('business:reviews'),
        'cta_label': 'Read other reviews',
        'secondary_url': reverse('business:home'),
        'secondary_label': 'Back to home',
    })


def robots_txt(request):
    """Serve /robots.txt — allows all crawling except admin + thank-you pages."""
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /booking/thank-you/",
        "Disallow: /reviews/thank-you/",
        "",
        f"Sitemap: {request.build_absolute_uri('/sitemap.xml')}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")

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
            ('contact', 'Contact', 'Send a message - general enquiries'),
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


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            if form.cleaned_data.get('website'):
                return redirect('business:contact_thank_you')
            obj = form.save()
            send_contact_notification(obj)
            send_contact_ack_to_customer(obj)
            request.session['last_contact_name'] = obj.name
            return redirect('business:contact_thank_you')
    else:
        form = ContactForm()

    return render(request, 'business/contact.html', {'form': form})


def contact_thank_you(request):
    name = request.session.pop('last_contact_name', None)
    return render(request, 'business/thank-you.html', {
        'eyebrow': 'Message received',
        'page_title': 'Message received',
        'heading': f'Thanks, {name}!' if name else 'Thanks for your message!',
        'message': 'Your message has been received.',
        'detail': 'We will reply within one business day. A confirmation email is on its way to your inbox.',
        'cta_url': reverse('business:home'),
        'cta_label': 'Back to home',
        'secondary_url': reverse('business:services'),
        'secondary_label': 'See all services',
    })


from django.http import FileResponse
from django.conf import settings as dj_settings

def favicon_ico(request):
    path = dj_settings.BASE_DIR / 'static' / 'img' / 'favicon.ico'
    return FileResponse(open(path, 'rb'), content_type='image/x-icon')

def apple_touch_icon(request):
    path = dj_settings.BASE_DIR / 'static' / 'img' / 'apple-touch-icon.png'
    return FileResponse(open(path, 'rb'), content_type='image/png')

def webmanifest(request):
    path = dj_settings.BASE_DIR / 'static' / 'site.webmanifest'
    return FileResponse(open(path, 'rb'), content_type='application/manifest+json')

from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import redirect, render
from django.urls import reverse
from django.contrib import messages
from django.db.models import Avg
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from .forms import BookingForm, ReviewForm
from .models import GalleryImage, Review, Service
from .notifications import (
    send_booking_notification,
    send_booking_ack_to_customer,
    send_review_notification,
    send_review_ack_to_customer,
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
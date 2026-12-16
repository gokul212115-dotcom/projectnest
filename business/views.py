from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import redirect, render

from .forms import BookingForm, ReviewForm
from .models import GalleryImage, Review, Service
from .notifications import (
    send_booking_notification,
    send_review_notification,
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
            obj = form.save()
            send_booking_notification(obj)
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
            send_review_notification(review)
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
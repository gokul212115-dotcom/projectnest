from django.urls import path
from . import views

app_name = 'business'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('gallery/', views.gallery, name='gallery'),
    path('booking/', views.booking, name='booking'),
    path('booking/thank-you/', views.booking_thank_you, name='booking_thank_you'),
    path('reviews/', views.reviews, name='reviews'),
    path('reviews/thank-you/', views.review_thank_you, name='review_thank_you'),
]
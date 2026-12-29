from django.urls import path
from . import views

app_name = 'business'

urlpatterns = [
    path('favicon.ico', views.favicon_ico, name='favicon_ico'),
    path('apple-touch-icon.png', views.apple_touch_icon, name='apple_touch_icon'),
    path('site.webmanifest', views.webmanifest, name='webmanifest'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('booking/', views.booking, name='booking'),
    path('booking/thank-you/', views.booking_thank_you, name='booking_thank_you'),
    path('contact/', views.contact, name='contact'),
    path('contact/thank-you/', views.contact_thank_you, name='contact_thank_you'),
    path('reviews/', views.reviews, name='reviews'),
    path('reviews/thank-you/', views.review_thank_you, name='review_thank_you'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('search/', views.search, name='search'),
    path('project-center-villianur/', views.project_center_villianur, name='project_center_villianur'),
    path('project-center-pondicherry/', views.project_center_pondicherry, name='project_center_pondicherry'),
]

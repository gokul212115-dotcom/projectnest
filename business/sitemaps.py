from django.contrib.sitemaps import Sitemap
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
            'business:contact',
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

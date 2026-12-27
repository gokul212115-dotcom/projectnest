from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.utils import timezone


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

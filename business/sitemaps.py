from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    """Sitemap for the six public static pages."""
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
        ]

    def location(self, item):
        return reverse(item)
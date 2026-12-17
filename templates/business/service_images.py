from django import template

register = template.Library()

# Map each service slug to a static mockup image.
# Service images are DIFFERENT from the gallery images — service-N.svg.
SERVICE_IMAGES = {
    'mini-project':  'img/service-1.svg',
    'full-project':  'img/service-2.svg',
    'web-app':       'img/service-3.svg',
    'mobile-app':    'img/service-4.svg',
    'backend':       'img/service-5.svg',
    'documentation': 'img/service-6.svg',
}


@register.filter
def service_image(slug):
    """Return static image path for a given service slug."""
    return SERVICE_IMAGES.get(slug, 'img/service-1.svg')
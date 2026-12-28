from django.conf import settings
from .models import BusinessProfile


def business_profile(request):
    profile = BusinessProfile.objects.first()
    if profile is None:
        profile = BusinessProfile(
            name="TechErrorClear",
            tagline="We clear tech errors.",
            headline="From idea to working project.",
            intro="Run 'python manage.py seed_data' to populate content.",
        )
    return {
        'profile': profile,
        'WHATSAPP_NUMBER': getattr(settings, 'WHATSAPP_NUMBER', '919342436256'),
    }


def analytics(request):
    return {
        'GA_MEASUREMENT_ID': getattr(settings, 'GA_MEASUREMENT_ID', ''),
        'PLAUSIBLE_DOMAIN': getattr(settings, 'PLAUSIBLE_DOMAIN', ''),
        'PLAUSIBLE_SCRIPT_URL': getattr(settings, 'PLAUSIBLE_SCRIPT_URL', ''),
    }

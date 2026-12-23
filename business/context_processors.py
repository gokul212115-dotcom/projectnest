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
    return {'profile': profile}

from django.core.management.base import BaseCommand
from business.models import BusinessProfile, Service, GalleryImage, Review


class Command(BaseCommand):
    help = "Seed initial TechErrorClear content (safe to re-run â€” uses get_or_create)"

    def handle(self, *args, **options):
        profile, created = BusinessProfile.objects.get_or_create(pk=1, defaults={
            'name': 'TechErrorClear',
            'tagline': 'We clear tech errors.',
            'headline': 'From idea to working project.',
            'intro': (
                'TechErrorClear turns your idea into working software â€” mini projects, '
                'full projects, web apps and documentation, built with clean code and honest support.'
            ),
            'story': (
                'TechErrorClear started as a home-based studio helping students and small '
                'businesses turn their ideas into working software. What began with a few '
                'mini projects for friends grew into a full project development service â€” '
                'web apps, mobile builds, databases and complete documentation.\n\n'
                'We still work the same way: one project at a time, direct communication, '
                'and code that actually runs after delivery.'
            ),
            'mission': (
                'To make project development simple, affordable and genuinely useful â€” '
                'delivering working code, clear documentation and honest support.'
            ),
            'phone': '+91 95009 41339',
            'phone_href': '+919500941339',
            'email': '',
            'address': 'Home-based studio\nRemote-first, on-site by appointment',
            'hours': 'Mon â€“ Sun, 8:00 AM â€“ 4:00 PM',
            'stats': [
                {'value': '100+', 'label': 'Projects delivered'},
                {'value': '10+',  'label': 'Tech stacks'},
                {'value': '24h',  'label': 'Average reply time'},
            ],
            'booking_notes': (
                '50% advance to start, balance on delivery.\n'
                'All projects include source code, setup guide and README.\n'
                'Free revisions within 7 days of delivery.\n'
                'Viva / demo support included on request.'
            ),
        })
        self.stdout.write(self.style.SUCCESS('Profile created') if created else 'Profile already exists')

        services = [
            {'slug': 'mini-project', 'title': 'Mini Project',
             'description': 'A compact, working project with clean source code, setup guide and a short report â€” ideal for academic submissions.',
             'price': 'From â‚¹4,500', 'duration': '2â€“3 weeks', 'featured': True, 'order': 1},
            {'slug': 'full-project', 'title': 'Full Project',
             'description': 'End-to-end project with complete documentation, report, presentation slides and viva / demo support.',
             'price': 'From â‚¹9,500', 'duration': '4â€“6 weeks', 'featured': True, 'order': 2},
            {'slug': 'web-app', 'title': 'Web Application',
             'description': 'Responsive web apps built with Django, React or plain HTML / CSS / JS â€” dashboards, portals and small business sites.',
             'price': 'From â‚¹12,000', 'duration': '3â€“5 weeks', 'featured': True, 'order': 3},
            {'slug': 'mobile-app', 'title': 'Mobile App',
             'description': 'Cross-platform Android / iOS apps with clean UI, offline support and optional backend integration.',
             'price': 'From â‚¹15,000', 'duration': '4â€“8 weeks', 'featured': False, 'order': 4},
            {'slug': 'backend', 'title': 'Database & Backend',
             'description': 'Database design, APIs and server-side logic â€” MySQL, PostgreSQL, SQLite, Firebase or REST.',
             'price': 'From â‚¹6,500', 'duration': '1â€“3 weeks', 'featured': False, 'order': 5},
            {'slug': 'documentation', 'title': 'Documentation & Report',
             'description': 'Project report, synopsis, user manual, diagrams and presentation slides â€” ready to submit.',
             'price': 'From â‚¹1,500', 'duration': '2â€“5 days', 'featured': False, 'order': 6},
        ]
        for s in services:
            Service.objects.get_or_create(slug=s['slug'], defaults=s)
        self.stdout.write(self.style.SUCCESS(f"Services: {Service.objects.count()}"))

        gallery_items = [
            {'title': 'Inventory dashboard', 'caption': 'Django + SQLite', 'category': 'Web', 'order': 1},
            {'title': 'Attendance tracker', 'caption': 'Python + Tkinter', 'category': 'Mini Project', 'order': 2},
            {'title': 'College management system', 'caption': 'Full docs + slides', 'category': 'Full Project', 'order': 3},
            {'title': 'Expense tracker', 'caption': 'React Native', 'category': 'Mobile App', 'order': 4},
            {'title': 'Booking REST API', 'caption': 'Django REST', 'category': 'Backend', 'order': 5},
            {'title': 'Salon booking site', 'caption': 'HTML Â· CSS Â· JS', 'category': 'Web', 'order': 6},
        ]
        for g in gallery_items:
            GalleryImage.objects.get_or_create(title=g['title'], defaults=g)
        self.stdout.write(self.style.SUCCESS(f"Gallery: {GalleryImage.objects.count()}"))

        reviews = [
            {'name': 'Arjun K.', 'rating': 5,
             'text': 'Delivered my full project on time with clear docs. Viva support was a bonus.',
             'approved': True},
            {'name': 'Meera S.', 'rating': 5,
             'text': 'Needed a small web app quickly â€” got it working and well-documented within two weeks.',
             'approved': True},
            {'name': 'Rahul V.', 'rating': 5,
             'text': 'Honest pricing, patient replies, and the code actually ran on first try.',
             'approved': True},
        ]
        for r in reviews:
            Review.objects.get_or_create(name=r['name'], defaults=r)
        self.stdout.write(self.style.SUCCESS(f"Reviews: {Review.objects.count()}"))
        self.stdout.write(self.style.SUCCESS("Done."))

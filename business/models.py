from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class BusinessProfile(models.Model):
    name = models.CharField(max_length=120, default="TechErrorClear")
    tagline = models.CharField(max_length=200, blank=True)
    headline = models.CharField(max_length=200, blank=True)
    intro = models.TextField(blank=True)
    story = models.TextField(blank=True)
    mission = models.TextField(blank=True)

    phone = models.CharField(max_length=40, blank=True)
    phone_href = models.CharField(max_length=40, blank=True,
        help_text="Digits only, e.g. +919500941339")
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    hours = models.CharField(max_length=120, blank=True)

    instagram_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)

    logo = models.ImageField(upload_to='brand/', blank=True, null=True)
    hero_image = models.ImageField(upload_to='brand/', blank=True, null=True)

    stats = models.JSONField(default=list, blank=True,
        help_text='List of {"value": "100+", "label": "Projects delivered"} objects')
    booking_notes = models.TextField(blank=True,
        help_text='One note per line â€” shown on the booking page sidebar')

    class Meta:
        verbose_name = "Business profile"
        verbose_name_plural = "Business profile"

    def __str__(self):
        return self.name or "Business profile"

    @property
    def booking_notes_list(self):
        return [line.strip() for line in self.booking_notes.splitlines() if line.strip()]


class Service(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.CharField(max_length=60, blank=True,
        help_text='e.g. "From 4,500" or leave blank for "On request"')
    duration = models.CharField(max_length=60, blank=True,
        help_text='e.g. "2-3 weeks"')
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    featured = models.BooleanField(default=False,
        help_text="Show on the homepage")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    title = models.CharField(max_length=120, blank=True)
    caption = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=60, blank=True,
        help_text='Used by the filter chips on the gallery page')
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title or f"Image #{self.pk}"


class Booking(models.Model):
    TIME_CHOICES = [
        ('', 'Any time'),
        ('morning', 'Morning'),
        ('afternoon', 'Afternoon'),
        ('evening', 'Evening'),
    ]
    STATUS_CHOICES = [
        ('new', 'New'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL,
        null=True, blank=True)
    preferred_date = models.DateField(null=True, blank=True)
    preferred_time = models.CharField(max_length=20, choices=TIME_CHOICES, blank=True)
    message = models.TextField(blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        svc = self.service.title if self.service else 'general enquiry'
        return f"{self.name} â€” {svc}"


class Review(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    rating = models.PositiveSmallIntegerField(
        default=5,
        choices=[(i, str(i)) for i in range(1, 6)],
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    text = models.TextField()
    approved = models.BooleanField(default=False,
        help_text="Tick to publish on the site")
    created_at = models.DateTimeField(auto_now_add=True)

    reply = models.TextField(blank=True, default="", help_text="Owner reply shown under the review on the site")
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.rating}â˜…)"

class Post(models.Model):
    """Structured guide / blog post — sections, checklist, steps, FAQs."""
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.CharField(max_length=60, blank=True)
    excerpt = models.TextField(blank=True)
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=300, blank=True)
    intro_html = models.TextField(blank=True)
    sections = models.JSONField(default=list, blank=True)
    checklist_title = models.CharField(max_length=120, blank=True)
    checklist = models.JSONField(default=list, blank=True)
    steps = models.JSONField(default=list, blank=True)
    faqs = models.JSONField(default=list, blank=True)
    cover_image = models.ImageField(upload_to='blog/', blank=True, null=True)
    published = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject or 'message'}"

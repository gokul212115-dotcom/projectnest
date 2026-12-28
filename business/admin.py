from django.contrib import admin
from .models import BusinessProfile, Service, GalleryImage, Booking, Review
from .notifications import (
    send_status_change_notification,
    send_review_approved_notification,
)


@admin.register(BusinessProfile)
class BusinessProfileAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Identity",   {'fields': ['name', 'tagline', 'headline', 'intro', 'logo']}),
        ("About page", {'fields': ['story', 'mission']}),
        ("Contact",    {'fields': ['phone', 'phone_href', 'email', 'address', 'hours']}),
        ("Socials",    {'fields': ['instagram_url', 'facebook_url', 'twitter_url']}),
        ("Homepage",   {'fields': ['hero_image', 'stats']}),
        ("Booking page", {'fields': ['booking_notes']}),
    ]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'duration', 'featured', 'is_active', 'order')
    list_editable = ('featured', 'is_active', 'order')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description')


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'category', 'order')
    list_editable = ('category', 'order')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'service', 'preferred_date',
                    'preferred_time', 'status', 'created_at')
    list_filter = ('status', 'service')
    list_editable = ('status',)
    search_fields = ('name', 'email', 'phone', 'message')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'

    def save_model(self, request, obj, form, change):
        """Detect status change and email customer."""
        old_status = None
        if change:
            try:
                old_status = Booking.objects.get(pk=obj.pk).status
            except Booking.DoesNotExist:
                pass
        super().save_model(request, obj, form, change)
        if change and old_status and old_status != obj.status:
            send_status_change_notification(obj)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'approved', 'created_at')
    list_filter = ('approved', 'rating')
    list_editable = ('approved',)
    search_fields = ('name', 'text')
    readonly_fields = ('created_at',)
    actions = ('approve_reviews', 'unapprove_reviews')

    def save_model(self, request, obj, form, change):
        """Email reviewer when their review is approved (single row edit)."""
        was_approved = False
        if change:
            try:
                was_approved = Review.objects.get(pk=obj.pk).approved
            except Review.DoesNotExist:
                pass
        super().save_model(request, obj, form, change)
        if obj.approved and not was_approved:
            send_review_approved_notification(obj)

    @admin.action(description="Approve selected reviews")
    def approve_reviews(self, request, queryset):
        """Bulk approve — email each reviewer."""
        count = 0
        for review in queryset.filter(approved=False):
            review.approved = True
            review.save()
            send_review_approved_notification(review)
            count += 1
        self.message_user(request, f"Approved {count} review(s) and notified each reviewer.")

    @admin.action(description="Unapprove selected reviews")
    def unapprove_reviews(self, request, queryset):
        updated = queryset.update(approved=False)
        self.message_user(request, f"Unapproved {updated} review(s).")


from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published', 'order', 'updated_at')
    list_editable = ('published', 'order')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'excerpt', 'intro_html')
    fieldsets = [
        ("Basics", {'fields': ['title', 'slug', 'category', 'excerpt', 'published', 'order']}),
        ("SEO", {'fields': ['meta_title', 'meta_description', 'cover_image']}),
        ("Content", {'fields': ['intro_html', 'sections', 'checklist_title', 'checklist', 'steps', 'faqs']}),
    ]


from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'

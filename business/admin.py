from django.contrib import admin
from .models import BusinessProfile, Service, GalleryImage, Booking, Review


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


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'approved', 'created_at')
    list_filter = ('approved', 'rating')
    list_editable = ('approved',)
    search_fields = ('name', 'text')
    readonly_fields = ('created_at',)
    actions = ('approve_reviews', 'unapprove_reviews')

    @admin.action(description="Approve selected reviews")
    def approve_reviews(self, request, queryset):
        updated = queryset.update(approved=True)
        self.message_user(request, f"Approved {updated} review(s).")

    @admin.action(description="Unapprove selected reviews")
    def unapprove_reviews(self, request, queryset):
        updated = queryset.update(approved=False)
        self.message_user(request, f"Unapproved {updated} review(s).")

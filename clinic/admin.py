from django.contrib import admin
from .models import Service, Testimonial, BookingRequest
from .models import ContactMessage
from .models import Specialist
from django.utils.html import format_html


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title','price','duration_minutes','is_active')
    prepopulated_fields = {'slug':('title',)}
    list_filter = ('is_active',)
    search_fields = ('title',)

@admin.register(Specialist)
class SpecialistAdmin(admin.ModelAdmin):
    list_display = ("photo_thumb", "name", "role")
    list_display_links = ("photo_thumb", "name")
    search_fields = ("name", "role")

    @admin.display(description="Фото")
    def photo_thumb(self, obj):
        # безопасно выводим миниатюру, если фото есть
        if getattr(obj, "photo", None) and hasattr(obj.photo, "url"):
            return format_html(
                '<img src="{}" style="height:50px;width:50px;object-fit:cover;border-radius:8px;" />',
                obj.photo.url,
            )
        return "—"

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author','rating','created_at','is_public')
    list_filter = ('is_public','rating')
    search_fields = ('author','text')

@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ('name','phone','service','preferred_datetime','created_at','processed')
    list_filter = ('processed',)
    search_fields = ('name','phone','email','message')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "created_at")
    search_fields = ("name", "phone")


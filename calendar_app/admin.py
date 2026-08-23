
# Register your models here.
from django.contrib import admin
from .models import Photo


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "uploaded_at")
    list_filter = ("user", "date")
    search_fields = ("user__username",)
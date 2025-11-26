from django.contrib import admin
from .models import InternshipApplication

# Register your models here.

@admin.register(InternshipApplication)
class InternshipApplicationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("full_name", "email")

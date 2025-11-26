from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = (
        'certificate_id',
        'student',
        'internship_title',
        'issue_date',
        'is_verified',
    )

    list_filter = ('is_verified', 'issue_date')

    search_fields = (
        'certificate_id',
        'student__username',
        'internship_title',
        'mentor_name',
    )

    readonly_fields = ('issue_date', 'certificate_file')

    ordering = ('-issue_date',)

    fieldsets = (
        ('Certificate Info', {
            'fields': ('certificate_id', 'student', 'application', 'internship_title', 'duration', 'mentor_name')
        }),
        ('Status & File', {
            'fields': ('issue_date', 'certificate_file', 'is_verified')
        }),
    )


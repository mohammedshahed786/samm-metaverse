from django.contrib import admin
from django.utils.html import format_html

from .models import Application, ContactMessage


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "email",
        "phone",
        "college",
        "position",
        "status_badge",
        "resume_link",
        "applied_on",
    )

    list_filter = (
        "status",
        "position",
        "applied_on",
    )

    search_fields = (
        "full_name",
        "email",
        "phone",
        "college",
        "position",
        "extracted_skills",
    )

    readonly_fields = (
        "extracted_skills",
        "ai_summary",
        "applied_on",
    )

    ordering = ("-applied_on",)

    list_per_page = 10

    date_hierarchy = "applied_on"

    save_on_top = True

    fieldsets = (

        ("Applicant Information", {
            "fields": (
                "full_name",
                "email",
                "phone",
                "college",
                "position",
                "resume",
                "status",
            )
        }),

        ("AI Resume Analysis", {
            "fields": (
                "extracted_skills",
                "ai_summary",
            )
        }),

        ("Application Details", {
            "fields": (
                "applied_on",
            )
        }),

    )

    @admin.display(description="Status")
    def status_badge(self, obj):

        colors = {
            "Pending": "#f59e0b",
            "Reviewed": "#2563eb",
            "Shortlisted": "#16a34a",
            "Rejected": "#dc2626",
        }

        color = colors.get(obj.status, "#64748b")

        return format_html(
            """
            <span style="
                background:{};
                color:white;
                padding:5px 12px;
                border-radius:999px;
                font-size:12px;
                font-weight:600;
            ">
                {}
            </span>
            """,
            color,
            obj.status,
        )

    @admin.display(description="Resume")
    def resume_link(self, obj):

        if obj.resume:

            return format_html(
                '<a href="{}" target="_blank" style="font-weight:600;">📄 View Resume</a>',
                obj.resume.url,
            )

        return "-"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "subject",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
        "message",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 10

    date_hierarchy = "created_at"

    save_on_top = True
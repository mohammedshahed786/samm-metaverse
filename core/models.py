from django.db import models


class Application(models.Model):

    STATUS_CHOICES = (
        ("Pending", "Pending"),
        ("Reviewed", "Reviewed"),
        ("Shortlisted", "Shortlisted"),
        ("Rejected", "Rejected"),
    )

    full_name = models.CharField(max_length=150)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    college = models.CharField(max_length=200)

    position = models.CharField(max_length=100)

    resume = models.FileField(upload_to="resumes/")

    extracted_skills = models.TextField(blank=True)

    ai_summary = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending",
    )

    applied_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-applied_on"]
        verbose_name = "Application"
        verbose_name_plural = "Applications"

    def __str__(self):
        return self.full_name


class ContactMessage(models.Model):

    name = models.CharField(max_length=120)

    email = models.EmailField()

    subject = models.CharField(max_length=200)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return self.name
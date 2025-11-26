from django.db import models
from django.contrib.auth.models import User
from applications.models import InternshipApplication  # Link with internship application


class Certificate(models.Model):
    certificate_id = models.CharField(max_length=100, unique=True)
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    application = models.OneToOneField(InternshipApplication, on_delete=models.CASCADE)

    issue_date = models.DateField(auto_now_add=True)
    certificate_file = models.FileField(upload_to='certificates/', blank=True, null=True)

    internship_title = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    mentor_name = models.CharField(max_length=150, blank=True, null=True)

    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"Certificate {self.certificate_id} - {self.student.username}"

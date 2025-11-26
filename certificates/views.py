from django.shortcuts import render
import os
from django.shortcuts import get_object_or_404
from django.http import FileResponse, Http404
from django.contrib.auth.decorators import login_required
from django.conf import settings
from applications.models import InternshipApplication
from .generate_certificate import generate_certificate_pdf

# Create your views here.

@login_required
def download_certificate(request, application_id):
    application = get_object_or_404(InternshipApplication, id=application_id)

    # Only owner or staff can download
    if not request.user.is_staff and application.user != request.user:
        raise Http404("You are not allowed to access this certificate.")

    relative_path = generate_certificate_pdf(application)
    file_path = os.path.join(settings.MEDIA_ROOT, relative_path)

    return FileResponse(open(file_path, "rb"), as_attachment=True, filename=os.path.basename(file_path))

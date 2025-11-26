from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse

from .models import InternshipApplication
from .forms import InternshipApplicationForm

@login_required
def application_create(request):
    if request.method == "POST":
        form = InternshipApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.user = request.user
            app.save()
            messages.success(request, "Application submitted successfully!")
            return redirect("applications:list")
    else:
        form = InternshipApplicationForm()
    return render(request, "applications/application_form.html", {"form": form})


@login_required
def application_list(request):
    if request.user.is_staff:
        applications = InternshipApplication.objects.all().order_by("-created_at")
    else:
        applications = InternshipApplication.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "applications/application_list.html", {"applications": applications})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(InternshipApplication, pk=pk)
    if not request.user.is_staff and application.user != request.user:
        messages.error(request, "You do not have permission to view this application.")
        return redirect("applications:list")
    return render(request, "applications/application_detail.html", {"application": application})


@login_required
def applications_api(request):
    """Simple JSON API for the logged-in user's applications."""
    apps = InternshipApplication.objects.filter(user=request.user).order_by("-created_at")
    data = [
        {
            "id": app.id,
            "full_name": app.full_name,
            "status": app.status,
            "created_at": app.created_at.isoformat(),
        }
        for app in apps
    ]
    return JsonResponse({"applications": data})

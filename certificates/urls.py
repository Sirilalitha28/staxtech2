from django.urls import path
from . import views

urlpatterns = [
    path("download/<int:application_id>/", views.download_certificate, name="download"),
]

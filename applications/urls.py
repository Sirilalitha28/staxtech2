from django.urls import path
from . import views

urlpatterns = [
    path("new/", views.application_create, name="new"),
    path("", views.application_list, name="list"),
    path("<int:pk>/", views.application_detail, name="detail"),
    path("api/my-applications/", views.applications_api, name="api_my_apps"),
]

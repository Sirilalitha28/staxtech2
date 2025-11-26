"""
URL configuration for InternshipManagementSystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

from .views import contact_view

urlpatterns = [
    path("admin/", admin.site.urls),

    path("accounts/", include(("accounts.urls", "accounts"), namespace="accounts")),
    path("applications/", include(("applications.urls", "applications"), namespace="applications")),
    path("certificates/", include(("certificates.urls", "certificates"), namespace="certificates")),

    path("", TemplateView.as_view(template_name="homepage.html"), name="home"),
    path("tutorials/", TemplateView.as_view(template_name="tutorials.html"), name="tutorials"),

    path("contact/", contact_view, name="contact"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


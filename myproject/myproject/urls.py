from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),

    # All API endpoints, including authentication, are now routed through myapp.urls
    # This keeps your project's URL configuration clean and organized.
    path("api/", include("myapp.urls")),

    # Redirect the root URL to the browsable API root for development convenience
    path("", RedirectView.as_view(url="api/auth/registration/", permanent=False)),
]
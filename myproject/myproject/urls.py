from django.contrib import admin
from django.urls import path, include
from dj_rest_auth.registration.views import SocialLoginView
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from allauth.socialaccount.providers.oauth2.client import OAuth2Client

# This view handles the Google OAuth2 callback
class GoogleLogin(SocialLoginView):
    adapter_class = GoogleOAuth2Adapter
    # NOTE: The `callback_url` is a dummy URL for the backend.
    # The actual redirect URI must be configured in your Google Cloud Console
    # and handled by your frontend application.
    callback_url = "http://localhost:3000/login/callback"
    client_class = OAuth2Client

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- API URLS ---
    # Includes ViewSets from myapp/urls.py
    path('api/', include('myapp.urls')),

    # --- AUTH URLS ---
    # dj-rest-auth provides endpoints for login, logout, password reset, etc.
    path('api/auth/', include('dj_rest_auth.urls')),
    # This endpoint handles user registration (email/password)
    path('api/auth/register/', include('dj_rest_auth.registration.urls')),
    # This is the endpoint your frontend will call with the Google auth code
    path('api/auth/google/', GoogleLogin.as_view(), name='google_login'),
]

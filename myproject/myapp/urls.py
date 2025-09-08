# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import (
#     SubscriptionPlanViewSet,
#     SubscriptionViewSet,
#     InvoiceViewSet,
# )
# # These imports are required to set up the Google social login endpoint
# from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
# from allauth.socialaccount.providers.oauth2.client import OAuth2Client
# from dj_rest_auth.registration.views import SocialLoginView


# class GoogleLogin(SocialLoginView):
#     """
#     This view handles the server-side logic for social authentication with Google.
#     The frontend sends a POST request with an access_token or code from Google.
#     This view verifies it, creates a new user if they don't exist, and returns
#     a JWT (access and refresh tokens) to the client for authenticating future
#     API requests.
#     """
#     adapter_class = GoogleOAuth2Adapter
#     client_class = OAuth2Client


# # DRF router for your application's ViewSets
# router = DefaultRouter()
# router.register(r'subscription-plans', SubscriptionPlanViewSet)
# router.register(r'subscriptions', SubscriptionViewSet)
# router.register(r'invoices', InvoiceViewSet)

# urlpatterns = [
#     # Include all the ViewSet routes from the router
#     path('', include(router.urls)),

#     # URLs from dj-rest-auth for JWT token handling (login, logout, token refresh)
#     # This provides standard API endpoints like /api/auth/login/, /api/auth/logout/
#     path('auth/', include('dj_rest_auth.urls')),

#     # URLs from dj-rest-auth for registration
#     # This provides the /api/auth/registration/ endpoint for standard sign-ups
#     path('auth/registration/', include('dj_rest_auth.registration.urls')),

#     # URL for Google OAuth2 login
#     # The frontend will post to this endpoint to log the user in via their Google account
#     path('auth/google/', GoogleLogin.as_view(), name='google_login'),
# ]



from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SubscriptionPlanViewSet,
    SubscriptionViewSet,
    InvoiceViewSet,
)
# These imports are required to set up the Google social login endpoint
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from allauth.socialaccount.providers.oauth2.client import OAuth2Client
from dj_rest_auth.registration.views import SocialLoginView


class GoogleLogin(SocialLoginView):
    """
    This view handles the server-side logic for social authentication with Google.
    The frontend sends a POST request with an access_token or code from Google.
    This view verifies it, creates a new user if they don't exist, and returns
    a JWT (access and refresh tokens) to the client for authenticating future
    API requests.
    """
    adapter_class = GoogleOAuth2Adapter
    client_class = OAuth2Client


# DRF router for your application's ViewSets
router = DefaultRouter()
router.register(r'subscription-plans', SubscriptionPlanViewSet)

# FIX: Added a 'basename' for viewsets that use get_queryset() instead of a
# static 'queryset' attribute. This is necessary to resolve the AssertionError.
router.register(r'subscriptions', SubscriptionViewSet, basename='subscription')
router.register(r'invoices', InvoiceViewSet, basename='invoice')


urlpatterns = [
    # Include all the ViewSet routes from the router
    path('', include(router.urls)),

    # URLs from dj-rest-auth for JWT token handling (login, logout, token refresh)
    # This provides standard API endpoints like /api/auth/login/, /api/auth/logout/
    path('auth/', include('dj_rest_auth.urls')),

    # URLs from dj-rest-auth for registration
    # This provides the /api/auth/registration/ endpoint for standard sign-ups
    path('auth/registration/', include('dj_rest_auth.registration.urls')),

    # URL for Google OAuth2 login
    # The frontend will post to this endpoint to log the user in via their Google account
    path('auth/google/', GoogleLogin.as_view(), name='google_login'),
]


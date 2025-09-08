# from rest_framework import viewsets, generics, permissions, status
# from rest_framework.response import Response
# from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.tokens import RefreshToken

# from myapp.utils import get_client_ip
# from .models import SubscriptionPlan, Subscription, Invoice, User
# from .serializers import (
#     UserSignUpSerializer,
#     SubscriptionPlanSerializer,
#     SubscriptionSerializer,
#     InvoiceSerializer,
# )


# # ------------------------
# # User Sign Up
# # ------------------------
# class UserSignUpView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSignUpSerializer
#     permission_classes = [permissions.AllowAny]


# # ------------------------
# # User Sign In (JWT)
# # ------------------------
# class UserSignInView(TokenObtainPairView):
#     permission_classes = [permissions.AllowAny]
#     # uses built-in SimpleJWT serializer (email + password)


# # ------------------------
# # User Logout (JWT Blacklist)
# # ------------------------
# class UserLogoutView(generics.GenericAPIView):
#     permission_classes = [permissions.IsAuthenticated]

#     def post(self, request, *args, **kwargs):
#         try:
#             refresh_token = request.data["refresh"]
#             token = RefreshToken(refresh_token)
#             token.blacklist()  # mark refresh token as invalid
#             return Response({"detail": "Successfully logged out."}, status=status.HTTP_205_RESET_CONTENT)
#         except Exception:
#             return Response({"detail": "Invalid token."}, status=status.HTTP_400_BAD_REQUEST)


# # ------------------------
# # Subscription Plan ViewSet
# # ------------------------
# class SubscriptionPlanViewSet(viewsets.ModelViewSet):
#     queryset = SubscriptionPlan.objects.all()
#     serializer_class = SubscriptionPlanSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):
#         ip = get_client_ip(self.request)
#         serializer.save(
#             created_by_user=self.request.user,
#             updated_by_user=self.request.user,
#             created_by_ip=ip,
#             updated_by_ip=ip,
#         )

#     def perform_update(self, serializer):
#         ip = get_client_ip(self.request)
#         serializer.save(
#             updated_by_user=self.request.user,
#             updated_by_ip=ip,
#         )


# # ------------------------
# # Subscription ViewSet
# # ------------------------
# class SubscriptionViewSet(viewsets.ModelViewSet):
#     queryset = Subscription.objects.all()
#     serializer_class = SubscriptionSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):
#         ip = get_client_ip(self.request)
#         serializer.save(
#             owner=self.request.user,  # assign logged-in user as owner
#             created_by_user=self.request.user,
#             updated_by_user=self.request.user,
#             created_by_ip=ip,
#             updated_by_ip=ip,
#         )

#     def perform_update(self, serializer):
#         ip = get_client_ip(self.request)
#         serializer.save(
#             updated_by_user=self.request.user,
#             updated_by_ip=ip,
#         )


# # ------------------------
# # Invoice ViewSet
# # ------------------------
# class InvoiceViewSet(viewsets.ModelViewSet):
#     queryset = Invoice.objects.all()
#     serializer_class = InvoiceSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):
#         ip = get_client_ip(self.request)
#         serializer.save(
#             created_by_user=self.request.user,
#             updated_by_user=self.request.user,
#             created_by_ip=ip,
#             updated_by_ip=ip,
#         )

#     def perform_update(self, serializer):
#         ip = get_client_ip(self.request)
#         serializer.save(
#             updated_by_user=self.request.user,
#             updated_by_ip=ip,
#         )




from rest_framework import viewsets, permissions
from .utils import get_client_ip
from .models import SubscriptionPlan, Subscription, Invoice
from .serializers import (
    SubscriptionPlanSerializer,
    SubscriptionSerializer,
    InvoiceSerializer,
    CustomRegisterSerializer, UserDetailSerializer
)
from dj_rest_auth.registration.views import RegisterView

class CustomRegisterView(RegisterView):
    serializer_class = CustomRegisterSerializer
# The custom authentication views (SignUp, SignIn, Logout) have been removed
# because they are now handled by the 'dj-rest-auth' library, which simplifies
# the code and provides a more secure, standard implementation. Your urls.py
# already routes to these library views.

class SubscriptionPlanViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows subscription plans to be viewed or edited.
    Only admin users can modify subscription plans.
    """
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    # Permissions are set to IsAdminUser, as typically only admins should manage plans.
    permission_classes = [permissions.IsAdminUser]

    def perform_create(self, serializer):
        ip = get_client_ip(self.request)
        # Corrected to use the 'created_by' and 'updated_by' fields from AuditBaseModel.
        serializer.save(created_by=ip, updated_by=ip)

    def perform_update(self, serializer):
        ip = get_client_ip(self.request)
        # Corrected to use the 'updated_by' field.
        serializer.save(updated_by=ip)


class SubscriptionViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to view and manage their own subscriptions.
    """
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        This is a critical security correction.
        It ensures that users can only view their own subscriptions and not anyone else's.
        """
        return Subscription.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        ip = get_client_ip(self.request)
        # The owner is automatically set to the currently logged-in user.
        serializer.save(
            owner=self.request.user,
            created_by=ip,
            updated_by=ip,
        )

    def perform_update(self, serializer):
        ip = get_client_ip(self.request)
        serializer.save(updated_by=ip)


class InvoiceViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to view invoices for their subscriptions.
    """
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        This is another critical security correction.
        It ensures users can only see invoices that belong to their subscriptions.
        """
        return Invoice.objects.filter(subscription__owner=self.request.user)

    def perform_create(self, serializer):
        ip = get_client_ip(self.request)
        serializer.save(created_by=ip, updated_by=ip)

    def perform_update(self, serializer):
        ip = get_client_ip(self.request)
        serializer.save(updated_by=ip)


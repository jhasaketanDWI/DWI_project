from rest_framework import serializers
from .models import User, SubscriptionPlan, Subscription, Invoice
from dj_rest_auth.registration.serializers import RegisterSerializer



from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class CustomRegisterSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password', 'password2', 'role')
        extra_kwargs = {'password': {'write_only': True}}

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Passwords must match.")
        return data
    def save(self, request=None):  # Accept the request argument
        user = super().save(request)  # Call parent to create user with email & password
        user.first_name = self.validated_data['first_name']
        user.last_name = self.validated_data['last_name']
        user.role = self.validated_data['role']
        user.save()
        return user
    # def save(self, request=None):  # Accept request argument
    #     user = User(
    #         email=self.validated_data['email'],
    #         first_name=self.validated_data['first_name'],
    #         last_name=self.validated_data['last_name'],
    #         role=self.validated_data['role']
    #     )
    #     user.set_password(self.validated_data['password'])
    #     user.save()
    #     return user


# --- Your other serializers remain unchanged ---

class UserDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for the User model, used when retrieving user details.
    Password field is not included for security.
    """
    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'role', 'date_joined')
        read_only_fields = ('email', 'date_joined')
# This serializer is used for the standard email/password registration endpoint
# provided by 'dj-rest-auth'. It correctly hashes the password.
class UserSignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ('email', 'password', 'first_name', 'last_name', 'role')

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            # The role defaults to 'DEVELOPER' if not provided.
            role=validated_data.get('role', User.Role.DEVELOPER)
        )
        return user

# This new serializer is crucial for safely displaying user details on endpoints
# like `/api/auth/user/` without exposing sensitive data like the password hash.
class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'role', 'date_joined')
        read_only_fields = ('date_joined',)


class SubscriptionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionPlan
        fields = '__all__'


class SubscriptionSerializer(serializers.ModelSerializer):
    # The 'owner' field is made read-only because it's automatically assigned
    # to the logged-in user in the view, not sent in the request body.
    owner = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Subscription
        fields = '__all__'  


class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'
        
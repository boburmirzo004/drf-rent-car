from django.contrib.auth.password_validation import validate_password
from django.db.models import Q
from rest_framework import serializers
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken

from apps.users.models import CustomUser


class RegisterSerializer(serializers.ModelSerializer):
    """Validates registration input: username, email, password, confirm_password."""
    password = serializers.CharField(write_only=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'phone_number', 'password', 'confirm_password']

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Passwords do not match")
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = CustomUser.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    """Validates login credentials: email, password."""
    identifier = serializers.CharField(required=True)
    password = serializers.CharField(required=True)

    def validate(self, attrs):
        identifier = attrs.get('identifier')
        password = attrs.get('password')

        try:
            user = CustomUser.objects.get(Q(username=identifier) | Q(email=identifier))
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError("User not found, please check your credentials")

        if not user.check_password(password):
            raise serializers.ValidationError("Wrong password")

        attrs['user'] = user
        return attrs


class LogoutSerializer(serializers.Serializer):
    """Accepts a refresh token for blacklisting."""
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs['refresh']
        return attrs

    def save(self):
        try:
            token = RefreshToken(self.token)
            token.blacklist()
        except TokenError:
            raise serializers.ValidationError("Token is invalid or expired")


class ProfileSerializer(serializers.ModelSerializer):
    """Serializes user profile for read and update."""
    pass


class PasswordResetRequestSerializer(serializers.Serializer):
    """Validates password reset request: email."""
    pass


class PasswordResetConfirmSerializer(serializers.Serializer):
    """Validates password reset confirmation: token, new_password, confirm_password."""
    pass

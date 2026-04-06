from rest_framework import status
from rest_framework.generics import  GenericAPIView, RetrieveUpdateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from apps.users.models import CustomUser
from apps.users.serializers import RegisterSerializer, LoginSerializer, LogoutSerializer


class RegisterAPIView(APIView):
    """POST /api/v1/users/register/ — Register a new user."""
    model = CustomUser
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response(
            data={
                'user': {'id': user.id, 'username': user.username, 'email': user.email},
                'token': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token)
                }
            },
            status=status.HTTP_200_OK
        )


class LoginAPIView(APIView):
    """POST /api/v1/users/login/ — Authenticate user and return JWT tokens."""
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response(
            data={
                'user': {'id': user.id, 'email': user.email},
                'token': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token)
                }
            },
            status=status.HTTP_200_OK
        )


class LogoutAPIView(APIView):
    """POST /api/v1/users/logout/ — Blacklist refresh token."""
    permission_classes = [IsAuthenticated]
    serializer_class = LogoutSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProfileAPIView(RetrieveUpdateAPIView):
    """GET/PUT/PATCH /api/v1/users/profile/ — Retrieve or update current user profile."""
    pass


class PasswordResetRequestAPIView(GenericAPIView):
    """POST /api/v1/users/password-reset/ — Request a password reset email."""
    pass

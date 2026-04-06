from django.urls import path

from apps.users.views import (
    RegisterAPIView,
    LoginAPIView,
    LogoutAPIView,
    ProfileAPIView,
    PasswordResetRequestAPIView,
)

app_name = "users"

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('profile/', ProfileAPIView.as_view(), name='profile'),
    path('password-reset/', PasswordResetRequestAPIView.as_view(), name='password-reset'),
]

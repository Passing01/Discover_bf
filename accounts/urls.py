from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    HomeView, UserRegistrationView, UserLoginView,
    UserLogoutView, UserProfileView, DashboardView, UserListView, UserDetailView
)

app_name = 'accounts'

urlpatterns = [
    # path('register/', UserRegistrationView.as_view(), name='user-register'),
    # path('login/', UserLoginView.as_view(), name='user-login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('users/', UserListView.as_view(), name='user-list'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
    path('', HomeView.as_view(), name='home'),
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
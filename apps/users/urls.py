from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import google_auth_success, UserViewSet, register_user

router = DefaultRouter()
router.register(r'', UserViewSet, basename='user')

urlpatterns = [
    path('register/', register_user, name='register'),
    # This path handles the final step of the OAuth flow
    path('auth/success/', google_auth_success, name='google-auth-success'),
    
    # This includes routes for /api/users/ and /api/users/<id>/
    path('', include(router.urls)),
]

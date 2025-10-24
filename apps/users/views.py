from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status, viewsets
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .serializers import UserSerializer
from django.http import JsonResponse, HttpResponseRedirect
from django.conf import settings

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new user.
    """
    data = request.data
    email = data.get('email')
    username = data.get('username')
    password = data.get('password')
    bio = data.get('bio', '')

    if not email or not username or not password:
        return Response({'error': 'email, username, and password are required'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(email=email).exists():
        return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(email=email, username=username, password=password, bio=bio)
    serializer = UserSerializer(user)
    return Response({'message': 'User registered successfully', 'user': serializer.data}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([AllowAny]) # Adjust permissions as needed
def google_auth_success(request):
    """
    Callback view after successful Google authentication.
    Generates JWT tokens for the authenticated user.
    """
    user = request.user
    if user.is_authenticated:
        # User is authenticated by social_django pipeline
        refresh = RefreshToken.for_user(user)
        
        # You can redirect to your frontend with tokens
        # Or return them as JSON
        
        # Example: Redirect to a frontend route
        # frontend_url = f"https://your-frontend.com/auth/callback?access={str(refresh.access_token)}&refresh={str(refresh)}"
        # return HttpResponseRedirect(frontend_url)

        # Example: Return JSON response
        return Response({
            'message': 'Google login successful',
            'user': UserSerializer(user).data,
            'access_token': str(refresh.access_token),
            'refresh_token': str(refresh),
        })
    else:
        # This shouldn't happen if the pipeline is correct
        return Response(
            {'error': 'Authentication failed. Please try again.'},
            status=status.HTTP_400_BAD_REQUEST
        )

# A simple ViewSet for users (e.g., to list or retrieve profiles)
class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    A viewset for viewing user profiles.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # Permission is IsAuthenticatedOrReadOnly by default (from settings.py)

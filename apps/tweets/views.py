from rest_framework import viewsets, permissions
from .models import Tweet, Media, Comment, Like
from .serializers import TweetSerializer, MediaSerializer, CommentSerializer, LikeSerializer

# Custom permission to check if user is the author
class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow authors of an object to edit it.
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the author of the post.
        return obj.user == request.user

class TweetViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows tweets to be viewed or edited.
    """
    queryset = Tweet.objects.filter(parent_tweet=None) # Only show top-level tweets
    serializer_class = TweetSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        """Sets the user of the tweet to the logged-in user."""
        serializer.save(user=self.request.user)

class CommentViewSet(viewsets.ModelViewSet):
    """
    API endpoint for comments.
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        """Sets the user of the comment to the logged-in user."""
        serializer.save(user=self.request.user)

class LikeViewSet(viewsets.ModelViewSet):
    """
    API endpoint for likes. Create-only and Delete-only.
    """
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    http_method_names = ['post', 'delete', 'get'] # Allow POST, DELETE, GET (for list/detail)

    def perform_create(self, serializer):
        """Sets the user of the like to the logged-in user."""
        serializer.save(user=self.request.user)

class MediaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for viewing media.
    (Uploads should be handled by the Tweet endpoint, e.g., using nested serializers)
    """
    queryset = Media.objects.all()
    serializer_class = MediaSerializer
    permission_classes = [permissions.AllowAny] 


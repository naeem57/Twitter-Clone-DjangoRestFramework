from rest_framework import serializers
from .models import Tweet, Media, Comment, Like
from apps.users.serializers import UserSerializer

class MediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Media
        fields = ['id', 'fileurl', 'media_type', 'tweet']

class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'content', 'created_at', 'user', 'tweet']
        read_only_fields = ['user']
    

class LikeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Like
        fields = ['id', 'created_at', 'user', 'tweet']
        read_only_fields = ['user']


class TweetSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    media = MediaSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Tweet
        fields = [
            'id', 'content', 'created_at', 'user', 
            'parent_tweet', 'media', 'comments', 'likes_count'
        ]
        read_only_fields = ['user']

    def get_likes_count(self, obj):
        return obj.likes.count()
    


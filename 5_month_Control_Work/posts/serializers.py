from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import Post

class PostListSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username')

    class Meta:
        model = Post
        fields = 'id title author is_published created_at'.split()

class PostDetailSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username')

    class Meta:
        model = Post
        fields = '__all__'

class PostValidateSerializer(serializers.Serializer):
    title = serializers.CharField(min_length=1, max_length=255)
    body = serializers.CharField()
    is_published = serializers.BooleanField(default=False)

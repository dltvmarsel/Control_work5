from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import Comment
from posts.models import Post


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username')

    class Meta:
        model = Comment
        fields = 'id author body created_at'.split()

class CommentValidateSerializer(serializers.Serializer):
    body = serializers.CharField(min_length=1)

    def validate_body(self, body):
        if len(body) < 3:
            raise ValidationError('Comment is too short!')
        return body

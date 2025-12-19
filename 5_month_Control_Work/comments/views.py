from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Comment
from .serializers import CommentSerializer, CommentValidateSerializer
from posts.models import Post

@api_view(['GET', 'POST'])
def comment_list_create_api_view(request, post_id):
    try:
        post = Post.objects.get(id=post_id)
    except Post.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        comments = Comment.objects.filter(post=post)
        return Response(
            data=CommentSerializer(comments, many=True).data,
            status=status.HTTP_200_OK
        )

    if not request.user.is_authenticated:
        return Response(status=status.HTTP_401_UNAUTHORIZED)

    serializer = CommentValidateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    comment = Comment.objects.create(
        post=post,
        author=request.user,
        body=serializer.validated_data.get('body')
    )

    return Response(
        data=CommentSerializer(comment).data,
        status=status.HTTP_201_CREATED
    )


@api_view(['PUT', 'DELETE'])
def comment_detail_api_view(request, id):
    try:
        comment = Comment.objects.get(id=id)
    except Comment.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if comment.author != request.user:
        return Response(status=status.HTTP_403_FORBIDDEN)

    if request.method == 'PUT':
        serializer = CommentValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        comment.body = serializer.validated_data.get('body')
        comment.save()

        return Response(
            data=CommentSerializer(comment).data,
            status=status.HTTP_200_OK
        )

    elif request.method == 'DELETE':
        comment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

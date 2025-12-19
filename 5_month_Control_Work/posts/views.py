from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Post
from .serializers import (
    PostListSerializer,
    PostDetailSerializer,
    PostValidateSerializer
)


@api_view(['GET', 'POST'])
def post_list_create_api_view(request):
    if request.method == 'GET':
        if request.user.is_authenticated:
            posts = Post.objects.all()
        else:
            posts = Post.objects.filter(is_published=True)

        data = PostListSerializer(posts, many=True).data
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        if not request.user.is_authenticated:
            return Response(status=status.HTTP_401_UNAUTHORIZED)

        serializer = PostValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        post = Post.objects.create(
            author=request.user,
            title=serializer.validated_data.get('title'),
            body=serializer.validated_data.get('body'),
            is_published=serializer.validated_data.get('is_published')
        )

        return Response(
            data=PostDetailSerializer(post).data,
            status=status.HTTP_201_CREATED
        )

@api_view(['GET', 'PUT', 'DELETE'])
def post_detail_api_view(request, id):
    try:
        post = Post.objects.get(id=id)
    except Post.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(
            data=PostDetailSerializer(post).data,
            status=status.HTTP_200_OK
        )

    if post.author != request.user:
        return Response(status=status.HTTP_403_FORBIDDEN)

    if request.method == 'PUT':
        serializer = PostValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        post.title = serializer.validated_data.get('title')
        post.body = serializer.validated_data.get('body')
        post.is_published = serializer.validated_data.get('is_published')
        post.save()

        return Response(
            data=PostDetailSerializer(post).data,
            status=status.HTTP_200_OK
        )

    elif request.method == 'DELETE':
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

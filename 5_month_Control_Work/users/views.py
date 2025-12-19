from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework import status


@api_view(['POST'])
def login_api_view(request):
    user = authenticate(
        username=request.data.get('username'),
        password=request.data.get('password')
    )

    if not user:
        return Response(
            status=status.HTTP_401_UNAUTHORIZED,
            data={'error': 'Invalid credentials'}
        )

    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key})



from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .models import User
from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    LoginResponseSerializer,
    UserSerializer,
    TokenRefreshSerializer
)


class RegisterView(generics.CreateAPIView):
    
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        return Response(
            {
                'user': UserSerializer(user).data,
                'message': 'User registered successfully. Please login.'
            },
            status=status.HTTP_201_CREATED
        )


class LoginView(generics.GenericAPIView):
    """
    API endpoint for user login using email and password.
    
    POST /api/auth/login/
    {
        "email": "user@example.com",
        "password": "password"
    }
    
    Returns:
    {
        "user": {
            "uuid": "...",
            "email": "user@example.com",
            "username": "username",
            "first_name": "John",
            "last_name": "Doe",
            "avatar": null
        },
        "refresh": "refresh_token_here",
        "access": "access_token_here"
    }
    """
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        
        response_data = {
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }
        
        return Response(response_data, status=status.HTTP_200_OK)


class RefreshTokenView(generics.GenericAPIView):
    """
    API endpoint for refreshing access token using refresh token.
    
    POST /api/auth/token/refresh/
    {
        "refresh": "refresh_token_here"
    }
    
    Returns:
    {
        "access": "new_access_token_here"
    }
    """
    serializer_class = TokenRefreshSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            refresh = RefreshToken(serializer.validated_data['refresh'])
            return Response({
                'access': str(refresh.access_token)
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'detail': str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )


class UserDetailView(generics.RetrieveUpdateAPIView):
    """
    API endpoint for retrieving and updating current user profile.
    
    GET /api/auth/user/
    Returns: User object
    
    PUT/PATCH /api/auth/user/
    {
        "first_name": "John",
        "last_name": "Doe",
        "avatar": "https://example.com/avatar.jpg"
    }
    """
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class LogoutView(generics.GenericAPIView):
    """
    API endpoint for user logout (blacklisting refresh token).
    
    POST /api/auth/logout/
    {
        "refresh": "refresh_token_here"
    }
    
    Returns:
    {
        "detail": "Successfully logged out."
    }
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if not refresh_token:
                return Response(
                    {'detail': 'Refresh token is required.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            return Response(
                {'detail': 'Successfully logged out.'},
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {'detail': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

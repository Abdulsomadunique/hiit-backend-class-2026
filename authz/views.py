from django.contrib import auth
from django.shortcuts import render
from rest_framework import generics, permissions, status
from authz.serializers import SignupSerializer, LoginSerializer
from django.contrib.auth import authenticate
from rest_framework.response import Response
from user.models import User

# Create your views here.

class SignupView(generics.GenericAPIView):
    serializer_class = SignupSerializer
    def post(self,request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data.get('email')
        if User.objects.filter(email=email).exists():
            return Response(data={"error": "Email already exists."}, status=status.HTTP_400_BAD_REQUEST)
        password = serializer.validated_data.pop('password')
        user = serializer.save()
        user.set_password(password)
        user.save()
        return Response(data=serializer.data, status=201)


    class LoginView(generics.GenericAPIView):
        serializer_class = LoginSerializer
        def post(self, request):
            serializer = self.serializer_class(data=request.data)
            serializer.is_valid(raise_exception=True)
            email = serializer.validated_data["email"].lower()
            password = serializer.validated_data["password"]
            user_exists = User.objects.filter(email=email).first()
            if not user_exists:
                return Response(data={"message": "invalid credentials"}, status=400)
            user = auth.authenticate(email=email, password=password)
            if not user:
                return Response(data={"message": "invalid credentials"}, status=400)
            
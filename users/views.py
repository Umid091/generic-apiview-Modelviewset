from django.shortcuts import render

from rest_framework.response import Response
from .serializers import UserSerializer
from .models import User
from rest_framework.generics import ListAPIView,CreateAPIView,DestroyAPIView,RetrieveAPIView,UpdateAPIView

class UserstList(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer



class UsersCreate(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class UsersDetail(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class UsersDelete(DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UsersUpdate(UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer



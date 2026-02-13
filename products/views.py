from django.shortcuts import render

from .serializers import ProductSerializer
from .models import Product
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

class CreateList(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class DetailUpdateDelete(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer




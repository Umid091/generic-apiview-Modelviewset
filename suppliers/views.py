from django.shortcuts import render

from .serializers import SupplierSerializer
from .models import Supplier
from rest_framework import viewsets

class SupplierView(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer




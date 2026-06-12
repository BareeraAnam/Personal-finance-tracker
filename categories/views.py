from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import ( IsAuthenticated)
from .models import Category
from .serializers import (CategorySerializer)


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()
    serializer_class = (CategorySerializer)
    permission_classes = [IsAuthenticated]
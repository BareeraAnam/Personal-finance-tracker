from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import (IsAuthenticated)

from .models import Currency
from .serializers import (CurrencySerializer)


class CurrencyViewSet(viewsets.ModelViewSet):

    queryset = Currency.objects.all()

    serializer_class = ( CurrencySerializer)

    permission_classes = [IsAuthenticated]
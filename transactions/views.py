from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import ( IsAuthenticated)
from django_filters.rest_framework import ( DjangoFilterBackend)
from .models import Transaction
from .serializers import (TransactionSerializer)
from .filters import ( TransactionFilter)
from .permissions import (TransactionPermission)


class TransactionViewSet(viewsets.ModelViewSet):

    serializer_class = (TransactionSerializer)

    permission_classes = [IsAuthenticated,TransactionPermission]

    filter_backends = [ DjangoFilterBackend]

    filterset_class = ( TransactionFilter)


    def get_queryset(self):

        return Transaction.objects.filter(

            user=self.request.user
        )


    def perform_create(
            self,
            serializer
    ):

        serializer.save(

            user=self.request.user
        )
from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import (IsAuthenticated)

from .models import ( RecurringTransaction)

from .serializers import (RecurringSerializer)


class RecurringViewSet(viewsets.ModelViewSet):

    serializer_class = (RecurringSerializer)

    permission_classes = [IsAuthenticated]


    def get_queryset(self):

        return RecurringTransaction.objects.filter(

            user=self.request.user
        )


    def perform_create(
            self,
            serializer
    ):

        serializer.save(

            user=self.request.user
        )
from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

from .services import (classify_transaction)

from .models import ( PredictionHistory)


class PredictionView(APIView):

    def post(self,request):

        text = request.data.get("description")

        category = classify_transaction(text)

        PredictionHistory.objects.create(

            user=request.user,description=text, predicted_category=category)

        return Response({

            "category":
            category
        })
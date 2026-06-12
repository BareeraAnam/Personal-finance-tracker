from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.http import HttpResponse
import csv
from .services import import_transactions
from .models import ImportHistory
from transactions.models import Transaction

class ImportCSVView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        file = request.FILES['file']

        total = import_transactions(request.user, file)

        ImportHistory.objects.create(
            user=request.user,
            file=file,
            imported_records=total
        )

        return Response({
            "message": "CSV imported",
            "records": total
        })

class DownloadCSVView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="imported_data.csv"'

        writer = csv.writer(response)
        writer.writerow(['File Name', 'Imported Records', 'Date'])

        data = ImportHistory.objects.filter(user=request.user)

        for obj in data:
            writer.writerow([
                obj.file.name,
                obj.imported_records,
                obj.created_at if hasattr(obj, 'created_at') else ''
            ])

        return response
        

class DownloadCSVView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        response = HttpResponse(content_type='text/csv')

        response['Content-Disposition'] = (
            'attachment; filename="transactions.csv"'
        )

        writer = csv.writer(response)

        writer.writerow([
            'Description',
            'Amount',
            'Category'
        ])

        transactions = Transaction.objects.filter(
            user=request.user
        )

        for transaction in transactions:

            writer.writerow([
                transaction.description,
                transaction.amount,
                transaction.category.name
            ])

        return response
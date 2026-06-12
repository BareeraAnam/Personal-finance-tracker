from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .services import create_report

class ReportView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        print("REPORT API CALLED")

        report = create_report(request.user)

        return Response({
            "report": report
        })
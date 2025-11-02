# emauth/views_business.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .authentication import JWTAuthentication
from .permissions import RequirePermission

FAKE_REPORTS = [
    {"id": 1, "title": "Weekly Metrics", "owner": "Alice"},
    {"id": 2, "title": "Q4 Forecast", "owner": "Bob"},
]

class ReportsListView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RequirePermission.as_perm("reports", "read")]

    def get(self, request):
        return Response({"reports": FAKE_REPORTS})


class ReportsUpdateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RequirePermission.as_perm("reports", "update")]

    def post(self, request, report_id: int):
        return Response({"status": "ok", "updated_report_id": report_id})

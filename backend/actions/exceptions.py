from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    resp = exception_handler(exc, context)
    if resp is None:
        return Response({"error": {"message": "Internal server error"}}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    data = resp.data if isinstance(resp.data, dict) else {"detail": str(resp.data)}
    resp.data = {"error": {"message": data.get("detail") or "Request error", "details": data}}
    return resp

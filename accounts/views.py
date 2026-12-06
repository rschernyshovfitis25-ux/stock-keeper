from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .constants import EMAIL_ALREADY_REGISTERED
from .serializers import RegisterSerializer, RegistrationResultSerializer
from .services import EmailAlreadyRegistered, issue_tokens, register_business


class RegisterView(APIView):
    """POST /api/auth/register/ – реєстрація бізнес-акаунта (US-001, FR-001)."""

    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "register"

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            user = register_business(**serializer.validated_data)
        except EmailAlreadyRegistered:
            return Response({"email": [EMAIL_ALREADY_REGISTERED]}, status=status.HTTP_400_BAD_REQUEST)
        result = RegistrationResultSerializer(user, context={"tokens": issue_tokens(user)})
        return Response(result.data, status=status.HTTP_201_CREATED)

from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .serializers import RegisterSerializer
from .services import EmailAlreadyRegistered, register_business


class RegisterView(APIView):
    """POST /api/auth/register/ – реєстрація бізнес-акаунта (US-001, FR-001)."""

    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "register"

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            user, tokens = register_business(**serializer.validated_data)
        except EmailAlreadyRegistered:
            return Response({"email": ["Цей email вже зареєстровано"]}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {
                "user": {"id": str(user.id), "email": user.email, "role": user.role},
                "business": {"id": str(user.business.id), "name": user.business.name},
                "tokens": tokens,
            },
            status=status.HTTP_201_CREATED,
        )

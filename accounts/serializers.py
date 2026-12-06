"""Серіалізатори API реєстрації (US-001)."""
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import User


class RegisterSerializer(serializers.Serializer):
    business_name = serializers.CharField(max_length=200)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    full_name = serializers.CharField(max_length=150, required=False, allow_blank=True)

    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("Цей email вже зареєстровано")
        return value

    def validate_password(self, value):
        try:
            validate_password(value)  # AUTH_PASSWORD_VALIDATORS: довжина, поширені та цифрові паролі
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages))
        return value

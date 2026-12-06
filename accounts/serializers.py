"""Серіалізатори API реєстрації (US-001)."""
from django.contrib.auth.password_validation import validate_password as django_validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .constants import (
    BUSINESS_NAME_MAX_LENGTH,
    EMAIL_ALREADY_REGISTERED,
    FULL_NAME_MAX_LENGTH,
    normalize_email,
)
from .models import User


class RegisterSerializer(serializers.Serializer):
    business_name = serializers.CharField(max_length=BUSINESS_NAME_MAX_LENGTH)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    full_name = serializers.CharField(max_length=FULL_NAME_MAX_LENGTH, required=False, allow_blank=True)

    def validate_email(self, value):
        value = normalize_email(value)
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(EMAIL_ALREADY_REGISTERED)
        return value

    def validate_password(self, value):
        try:
            django_validate_password(value)  # AUTH_PASSWORD_VALIDATORS: довжина, поширені та цифрові паролі
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages))
        return value


class RegistrationResultSerializer(serializers.Serializer):
    """Формат відповіді на успішну реєстрацію (лише представлення даних)."""

    def to_representation(self, user):
        return {
            "user": {"id": str(user.id), "email": user.email, "role": user.role},
            "business": {"id": str(user.business.id), "name": user.business.name},
            "tokens": self.context["tokens"],
        }

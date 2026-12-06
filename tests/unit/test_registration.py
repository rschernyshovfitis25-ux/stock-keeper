"""Тести RegisterSerializer і register_business (TC-001 – TC-006, TC-009, TC-010).

Початковий набір згенеровано ШІ (Claude), перевірено мутаціями та доопрацьовано вручну.
"""
from unittest import mock

import pytest
from django.db import IntegrityError

from accounts.constants import BUSINESS_NAME_MAX_LENGTH
from accounts.models import Role, User
from accounts.serializers import RegisterSerializer
from accounts.services import EmailAlreadyRegistered, register_business

VALID = {"business_name": "Кава на розі", "email": "owner@example.com", "password": "S3cure-pass!"}


@pytest.mark.django_db
class TestRegisterSerializer:
    def test_should_be_valid_when_all_fields_are_correct(self):
        # Arrange
        serializer = RegisterSerializer(data=VALID)
        # Act
        is_valid = serializer.is_valid()
        # Assert
        assert is_valid, serializer.errors

    def test_should_normalize_email_when_data_is_valid(self):
        # Arrange
        serializer = RegisterSerializer(data={**VALID, "email": " Owner@Example.com "})
        # Act
        serializer.is_valid(raise_exception=True)
        # Assert
        assert serializer.validated_data["email"] == "owner@example.com"

    def test_should_be_invalid_when_email_registered_in_other_case(self):
        # Arrange
        User.objects.create_user(email="owner@example.com", password="x")
        serializer = RegisterSerializer(data={**VALID, "email": "OWNER@example.com"})
        # Act
        is_valid = serializer.is_valid()
        # Assert
        assert not is_valid and "email" in serializer.errors

    def test_should_be_invalid_when_password_is_common(self):
        # Arrange
        serializer = RegisterSerializer(data={**VALID, "password": "password"})
        # Act
        is_valid = serializer.is_valid()
        # Assert
        assert not is_valid and "password" in serializer.errors

    def test_should_be_valid_when_business_name_has_exactly_max_length(self):
        # Arrange
        serializer = RegisterSerializer(data={**VALID, "business_name": "x" * BUSINESS_NAME_MAX_LENGTH})
        # Act
        is_valid = serializer.is_valid()
        # Assert
        assert is_valid, serializer.errors

    def test_should_be_invalid_when_business_name_exceeds_max_length(self):
        # Arrange
        serializer = RegisterSerializer(data={**VALID, "business_name": "x" * (BUSINESS_NAME_MAX_LENGTH + 1)})
        # Act
        is_valid = serializer.is_valid()
        # Assert
        assert not is_valid and "business_name" in serializer.errors

    def test_should_report_all_required_fields_when_payload_is_empty(self):
        # Arrange
        serializer = RegisterSerializer(data={})
        # Act
        serializer.is_valid()
        # Assert
        assert set(serializer.errors) == {"business_name", "email", "password"}


class TestRegisterBusinessService:
    @mock.patch("accounts.services.User.objects.create_user")
    @mock.patch("accounts.services.Business.objects.create")
    @mock.patch("accounts.services.transaction.atomic")
    def test_should_create_owner_linked_to_new_business_when_registering(self, _atomic, create_business, create_user):
        # Act
        register_business("Кава", "owner@example.com", "S3cure-pass!")
        # Assert
        kwargs = create_user.call_args.kwargs
        assert (kwargs["role"], kwargs["business"]) == (Role.OWNER, create_business.return_value)

    @mock.patch("accounts.services.User.objects.create_user")
    @mock.patch("accounts.services.Business.objects.create")
    @mock.patch("accounts.services.transaction.atomic")
    def test_should_return_created_user_when_registration_succeeds(self, _atomic, create_business, create_user):
        # Act
        result = register_business("Кава", "owner@example.com", "S3cure-pass!")
        # Assert – саме створений користувач, а не будь-який непорожній об'єкт (див. мутацію M6)
        assert result is create_user.return_value

    @mock.patch("accounts.services.User.objects.create_user", side_effect=IntegrityError)
    @mock.patch("accounts.services.Business.objects.create")
    @mock.patch("accounts.services.transaction.atomic")
    def test_should_raise_email_already_registered_when_integrity_error(self, _atomic, create_business, create_user):
        # Act & Assert
        with pytest.raises(EmailAlreadyRegistered):
            register_business("Кава", "owner@example.com", "S3cure-pass!")

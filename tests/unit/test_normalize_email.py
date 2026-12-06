"""Unit-тести accounts.constants.normalize_email (TC-007, TC-008)."""
import pytest

from accounts.constants import normalize_email

pytestmark = pytest.mark.unit


class TestNormalizeEmail:
    def test_should_lowercase_email_when_it_contains_uppercase_letters(self):
        # Arrange
        email = "Owner@Example.COM"
        # Act
        result = normalize_email(email)
        # Assert
        assert result == "owner@example.com"

    def test_should_strip_whitespace_when_email_has_surrounding_spaces(self):
        # Arrange
        email = "  owner@example.com \t"
        # Act
        result = normalize_email(email)
        # Assert
        assert result == "owner@example.com"

    def test_should_return_empty_string_when_email_is_blank(self):
        # Arrange
        email = "   "
        # Act
        result = normalize_email(email)
        # Assert
        assert result == ""

    def test_should_raise_attribute_error_when_email_is_none(self):
        # Arrange
        email = None
        # Act & Assert
        with pytest.raises(AttributeError):
            normalize_email(email)

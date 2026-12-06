"""Unit-тести допоміжних функцій config/settings.py (TC-011, TC-012)."""
import pytest

from config import settings as cfg

pytestmark = pytest.mark.unit


class TestDatabaseConfig:
    def test_should_use_sqlite_when_database_name_is_not_set(self, monkeypatch):
        # Arrange
        monkeypatch.delenv("DATABASE_NAME", raising=False)
        # Act
        db = cfg.database_config()
        # Assert
        assert db["ENGINE"] == "django.db.backends.sqlite3"

    def test_should_use_postgresql_with_default_port_when_only_database_name_is_set(self, monkeypatch):
        # Arrange
        monkeypatch.setenv("DATABASE_NAME", "stockkeeper")
        monkeypatch.delenv("DATABASE_PORT", raising=False)
        # Act
        db = cfg.database_config()
        # Assert
        assert (db["ENGINE"], db["NAME"], db["PORT"]) == ("django.db.backends.postgresql", "stockkeeper", "5432")


class TestSecretKey:
    def test_should_raise_runtime_error_when_secret_key_missing_in_production(self, monkeypatch):
        # Arrange
        monkeypatch.delenv("DJANGO_SECRET_KEY", raising=False)
        # Act & Assert
        with pytest.raises(RuntimeError):
            cfg.secret_key(debug=False)

    def test_should_return_dev_key_when_debug_and_secret_key_missing(self, monkeypatch):
        # Arrange
        monkeypatch.delenv("DJANGO_SECRET_KEY", raising=False)
        # Act
        key = cfg.secret_key(debug=True)
        # Assert
        assert key == cfg.DEV_SECRET_KEY


class TestEnvHelpers:
    def test_should_skip_empty_items_when_list_has_trailing_comma(self, monkeypatch):
        # Arrange
        monkeypatch.setenv("DJANGO_ALLOWED_HOSTS", "example.com,,api.example.com,")
        # Act
        hosts = cfg.env_list("DJANGO_ALLOWED_HOSTS")
        # Assert
        assert hosts == ["example.com", "api.example.com"]

    @pytest.mark.parametrize("raw", ["1", "true", "True", "yes", "on"])
    def test_should_return_true_when_bool_variable_has_truthy_value(self, monkeypatch, raw):
        # Arrange
        monkeypatch.setenv("DJANGO_DEBUG", raw)
        # Act
        result = cfg.env_bool("DJANGO_DEBUG", default=False)
        # Assert
        assert result is True

    def test_should_return_default_when_bool_variable_is_not_set(self, monkeypatch):
        # Arrange
        monkeypatch.delenv("DJANGO_DEBUG", raising=False)
        # Act
        result = cfg.env_bool("DJANGO_DEBUG", default=True)
        # Assert
        assert result is True

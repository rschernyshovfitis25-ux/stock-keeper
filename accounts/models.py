"""Моделі облікових записів StockKeeper (див. Class Diagram, ЛР №5)."""
import uuid

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models

from .constants import BUSINESS_NAME_MAX_LENGTH, FULL_NAME_MAX_LENGTH, normalize_email


class Business(models.Model):
    """Бізнес-акаунт (tenant) – межа ізоляції даних різних клієнтів (NFR-004)."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField("назва", max_length=BUSINESS_NAME_MAX_LENGTH)
    owner_email = models.EmailField("email власника")
    telegram_chat_id = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "бізнес"
        verbose_name_plural = "бізнеси"

    def __str__(self):
        return self.name


class Role(models.TextChoices):
    OWNER = "OWNER", "Власник"
    MANAGER = "MANAGER", "Менеджер складу"
    SELLER = "SELLER", "Продавець"
    ACCOUNTANT = "ACCOUNTANT", "Бухгалтер"


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra):
        if not email:
            raise ValueError("Email обов'язковий")
        email = normalize_email(email)
        user = self.model(email=email, **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra):
        extra.setdefault("is_staff", True)
        extra.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra)


class User(AbstractBaseUser, PermissionsMixin):
    """Працівник бізнесу; вхід за email (US-001, US-002)."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField("email", unique=True)
    full_name = models.CharField("ПІБ", max_length=FULL_NAME_MAX_LENGTH, blank=True)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="users", null=True, blank=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.SELLER)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "користувач"
        verbose_name_plural = "користувачі"

    def __str__(self):
        return self.email

    @property
    def is_owner(self):
        return self.role == Role.OWNER

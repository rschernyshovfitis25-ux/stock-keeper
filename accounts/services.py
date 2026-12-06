"""Бізнес-логіка облікових записів."""
from django.db import IntegrityError, transaction
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Business, Role, User


class EmailAlreadyRegistered(Exception):
    """Email зайнято (зокрема при одночасних реєстраціях з тим самим email)."""


def issue_tokens(user):
    refresh = RefreshToken.for_user(user)
    return {"access": str(refresh.access_token), "refresh": str(refresh)}


def register_business(business_name, email, password, full_name=""):
    """Атомарно створює бізнес-акаунт і його власника, повертає (user, tokens)."""
    try:
        with transaction.atomic():
            business = Business.objects.create(name=business_name, owner_email=email)
            user = User.objects.create_user(
                email=email,
                password=password,
                full_name=full_name,
                business=business,
                role=Role.OWNER,
            )
    except IntegrityError as exc:
        # перевірка в серіалізаторі не захищає від гонки двох одночасних запитів
        raise EmailAlreadyRegistered from exc
    return user, issue_tokens(user)

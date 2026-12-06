"""Тести US-001: критерії прийняття Given/When/Then з ЛР №2."""
from unittest import mock

from django.core.cache import cache
from django.db import IntegrityError
from django.urls import reverse
from rest_framework.test import APITestCase

from accounts.models import Business, Role, User


class RegisterBusinessTests(APITestCase):
    url = reverse("auth-register")

    def setUp(self):
        cache.clear()  # лічильник throttling не має переходити між тестами

    def payload(self, **kw):
        data = {"business_name": "Кава на розі", "email": "owner@example.com", "password": "S3cure-pass!"}
        data.update(kw)
        return data

    def test_success_creates_business_owner_and_returns_tokens(self):
        # Given: сторінка реєстрації; When: валідні дані; Then: бізнес + власник + JWT
        resp = self.client.post(self.url, self.payload(), format="json")
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(Business.objects.count(), 1)
        user = User.objects.get(email="owner@example.com")
        self.assertEqual(user.role, Role.OWNER)
        self.assertTrue(user.check_password("S3cure-pass!"))
        self.assertIn("access", resp.data["tokens"])
        self.assertIn("refresh", resp.data["tokens"])

    def test_duplicate_email_rejected(self):
        # Given: email вже використовується; When: повторна реєстрація; Then: помилка, акаунт не створено
        self.client.post(self.url, self.payload(), format="json")
        resp = self.client.post(self.url, self.payload(business_name="Інший"), format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("email", resp.data)
        self.assertEqual(Business.objects.count(), 1)

    def test_duplicate_email_in_other_case_rejected(self):
        self.client.post(self.url, self.payload(), format="json")
        resp = self.client.post(self.url, self.payload(email="  Owner@Example.COM "), format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(User.objects.count(), 1)

    def test_short_password_rejected(self):
        resp = self.client.post(self.url, self.payload(password="1234567"), format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("password", resp.data)

    def test_common_password_rejected(self):
        resp = self.client.post(self.url, self.payload(password="password"), format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("password", resp.data)

    def test_registered_owner_can_log_in(self):
        self.client.post(self.url, self.payload(), format="json")
        resp = self.client.post(reverse("auth-login"),
                                {"email": "owner@example.com", "password": "S3cure-pass!"}, format="json")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("access", resp.data)

    def test_race_on_email_leaves_no_orphan_business(self):
        # імітуємо гонку: серіалізатор пропустив email, а БД відхилила дублікат
        with mock.patch.object(User.objects, "create_user", side_effect=IntegrityError):
            resp = self.client.post(self.url, self.payload(), format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(Business.objects.count(), 0)

    def test_registration_is_throttled(self):
        with mock.patch("rest_framework.throttling.ScopedRateThrottle.THROTTLE_RATES", {"register": "2/hour"}):
            codes = [self.client.post(self.url, self.payload(email=f"u{i}@example.com"), format="json").status_code
                     for i in range(3)]
        self.assertEqual(codes, [201, 201, 429])

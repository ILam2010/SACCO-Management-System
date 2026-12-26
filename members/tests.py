
from django.test import TestCase
from django.urls import reverse
from .models import Member


class MemberManagementTests(TestCase):

    def setUp(self):
        self.member = Member.objects.create(
            full_name="Hanna Wondwosen",
            email="hanna.test@example.com",
            phone_number="0910203040",
            address="Addis Ababa"
        )

    def test_member_creation(self):
        self.assertEqual(Member.objects.count(), 1)
        self.assertEqual(self.member.full_name, "Hanna Wondwosen")

    def test_member_id_is_generated(self):
        self.assertIsNotNone(self.member.pk)

    def test_member_phone_number_is_valid(self):
        self.member.full_clean()

    def test_invalid_phone_number_is_rejected(self):
        member = Member(
            full_name="Test User",
            email="invalid@example.com",
            phone_number="091020304",
            address="Addis Ababa"
        )

        with self.assertRaises(Exception):
            member.full_clean()

    def test_registration_page_loads(self):
        response = self.client.get(reverse("member_registration"))
        self.assertEqual(response.status_code, 200)

    def test_member_list_page_loads(self):
        response = self.client.get(reverse("member_list"))
        self.assertEqual(response.status_code, 200)

    def test_member_detail_page_loads(self):
        response = self.client.get(
            reverse("member_detail", args=[self.member.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_member_update_page_loads(self):
        response = self.client.get(
            reverse("member_update", args=[self.member.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_member_can_be_updated(self):
        response = self.client.post(
            reverse("member_update", args=[self.member.pk]),
            {
                "full_name": "Hanna Wondwosen",
                "email": "hanna.test@example.com",
                "phone_number": "0910203040",
                "address": "Bole, Addis Ababa"
            }
        )

        self.member.refresh_from_db()

        self.assertEqual(self.member.address, "Bole, Addis Ababa")
        self.assertEqual(response.status_code, 302)

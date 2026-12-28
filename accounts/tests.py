from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from .roles import ADMINISTRATOR, ACCOUNTANT, CASHIER, LOAN_OFFICER, MEMBER, ROLE_NAMES, ensure_role_groups


class AuthenticationTests(TestCase):
    def setUp(self):
        ensure_role_groups()
        self.user = get_user_model().objects.create_user(
            username="samuel", password="Correct-Horse-42!"
        )

    def test_login_route_renders_the_page_content(self):
        response = self.client.get(reverse("accounts:login"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome back")
        self.assertContains(response, "Sign in")
        self.assertContains(response, "name=\"username\"")

    def test_account_home_redirects_anonymous_users_to_login(self):
        response = self.client.get(reverse("accounts:home"))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('accounts:home')}",
        )

    def test_login_and_logout_use_django_authentication(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "samuel", "password": "Correct-Horse-42!"},
        )
        self.assertRedirects(response, reverse("accounts:home"))
        self.assertTrue(self.client.session.get("_auth_user_id"))

        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("accounts:login"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_rejects_invalid_credentials(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "samuel", "password": "incorrect"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)


class RoleAccessTests(TestCase):
    def setUp(self):
        ensure_role_groups()
        self.user = get_user_model().objects.create_user(
            username="accountant", password="Correct-Horse-42!"
        )

    def test_all_sacco_roles_are_provisioned_as_groups(self):
        self.assertEqual(
            set(Group.objects.values_list("name", flat=True)),
            {ADMINISTRATOR, ACCOUNTANT, LOAN_OFFICER, CASHIER, MEMBER},
        )

    def test_only_administrators_can_create_accounts(self):
        url = reverse("accounts:create_user")
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

        self.client.force_login(self.user)
        self.assertEqual(self.client.get(url).status_code, 403)

        self.user.groups.add(Group.objects.get(name=ADMINISTRATOR))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_administrator_can_create_user_with_selected_role(self):
        self.user.groups.add(Group.objects.get(name=ADMINISTRATOR))
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("accounts:create_user"),
            {
                "username": "new-account-user",
                "first_name": "New",
                "last_name": "Account User",
                "email": "account-user@example.test",
                "role": ACCOUNTANT,
                "password1": "A-secure-passphrase-943!",
                "password2": "A-secure-passphrase-943!",
            },
        )

        self.assertRedirects(response, reverse("accounts:create_user"))
        created = get_user_model().objects.get(username="new-account-user")
        self.assertTrue(created.check_password("A-secure-passphrase-943!"))
        self.assertTrue(created.groups.filter(name=ACCOUNTANT).exists())

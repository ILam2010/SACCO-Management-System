
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Loan
from .eligibility import assess_ordinary_loan_eligibility
from members.models import Member


class LoanApplicationTests(TestCase):

    def setUp(self):
        self.member = Member.objects.create(
            full_name="Test Member",
            email="test@example.com",
            phone_number="0912345678",
            address="Addis Ababa",
        )

        self.loan = Loan.objects.create(
            member_name="Test Member",
            loan_type="ordinary",
            amount=Decimal("100000.00"),
            purpose="Business expansion",
            term=8,
        )

    def test_submit_loan_application(self):
        response = self.client.post(
            reverse("loan_application_form"),
            {
                "member": self.member.id,
                "loan_type": "emergency",
                "amount": "50000",
                "purpose": "Medical expenses",
                "term": 6,
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Loan.objects.count(), 2)

        new_loan = Loan.objects.latest("id")
        self.assertEqual(new_loan.loan_type, "emergency")
        self.assertEqual(new_loan.member, self.member)
        self.assertEqual(new_loan.member_name, "Test Member")

    def test_invalid_application_is_not_saved(self):
        response = self.client.post(
            reverse("loan_application_form"),
            {
                "member": self.member.id,
                "loan_type": "ordinary",
                "amount": "0",
                "purpose": "Business",
                "term": 6,
            }
        )

        self.assertEqual(Loan.objects.count(), 1)

    def test_approve_loan_application(self):
        self.client.post(
            reverse("loan_officer_review", args=[self.loan.id]),
            {
                "decision": "approved",
                "approved_amount": "90000",
                "decision_reason": "Approved for testing.",
            }
        )

        self.loan.refresh_from_db()

        self.assertEqual(self.loan.status, Loan.Status.APPROVED)
        self.assertEqual(self.loan.approved_amount, Decimal("90000"))
        self.assertIsNotNone(self.loan.decision_date)

    def test_reject_loan_application(self):
        self.client.post(
            reverse("loan_officer_review", args=[self.loan.id]),
            {
                "decision": "rejected",
                "approved_amount": "",
                "decision_reason": "Rejected for testing.",
            }
        )

        self.loan.refresh_from_db()

        self.assertEqual(self.loan.status, Loan.Status.REJECTED)
        self.assertIsNotNone(self.loan.decision_date)

    def test_prevent_second_decision(self):
        self.client.post(
            reverse("loan_officer_review", args=[self.loan.id]),
            {
                "decision": "approved",
                "approved_amount": "90000",
                "decision_reason": "First decision.",
            }
        )

        self.client.post(
            reverse("loan_officer_review", args=[self.loan.id]),
            {
                "decision": "rejected",
                "approved_amount": "",
                "decision_reason": "Second decision.",
            }
        )

        self.loan.refresh_from_db()

        self.assertEqual(self.loan.status, Loan.Status.APPROVED)


class LoanEligibilityTests(TestCase):

    def test_eligible_ordinary_loan(self):
        result = assess_ordinary_loan_eligibility(
            requested_amount=Decimal("100000"),
            savings_months=8,
            savings_balance=Decimal("30000"),
            share_count=12
        )

        self.assertTrue(result["eligible"])

    def test_insufficient_savings_history(self):
        result = assess_ordinary_loan_eligibility(
            requested_amount=Decimal("100000"),
            savings_months=4,
            savings_balance=Decimal("30000"),
            share_count=12
        )

        self.assertFalse(result["eligible"])

    def test_insufficient_savings_balance(self):
        result = assess_ordinary_loan_eligibility(
            requested_amount=Decimal("100000"),
            savings_months=8,
            savings_balance=Decimal("20000"),
            share_count=12
        )

        self.assertFalse(result["eligible"])

    def test_insufficient_shares(self):
        result = assess_ordinary_loan_eligibility(
            requested_amount=Decimal("100000"),
            savings_months=8,
            savings_balance=Decimal("30000"),
            share_count=8
        )

        self.assertFalse(result["eligible"])

    def test_security_required_above_500000(self):
        result = assess_ordinary_loan_eligibility(
            requested_amount=Decimal("600000"),
            savings_months=8,
            savings_balance=Decimal("200000"),
            share_count=12
        )

        self.assertFalse(result["eligible"])

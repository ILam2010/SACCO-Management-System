from decimal import Decimal

from django.test import TestCase

from accounts.models import Account
from loans.models import Loan
from members.models import Member
from repayments.models import Repayment
from savings.models import Saving
from shares.models import Share


class SaccoworkflowTests(TestCase):
    def setUp(self):
        self.member = Member.objects.create(
            member_number='M-0001',
            full_name='Test Member',
            email='member@example.com',
        )
        self.account = Account.objects.create(
            member=self.member,
            account_number='A-0001',
            account_type=Account.AccountType.SAVINGS,
            balance=Decimal('100.00'),
        )

    def test_root_route_is_available(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['status'], 'ready')

    def test_health_route_checks_database(self):
        response = self.client.get('/health/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['database'], 'available')

    def test_member_savings_and_shares_workflow(self):
        Saving.objects.create(
            account=self.account,
            transaction_type=Saving.TransactionType.DEPOSIT,
            amount=Decimal('250.00'),
        )
        share = Share.objects.create(
            member=self.member,
            quantity=4,
            unit_price=Decimal('25.00'),
        )

        self.account.refresh_from_db()
        self.assertEqual(self.account.savings_transactions.count(), 1)
        self.assertEqual(self.account.balance, Decimal('350.00'))
        self.assertEqual(share.total_value, Decimal('100.00'))

    def test_loan_repayment_workflow(self):
        loan = Loan.objects.create(
            member=self.member,
            principal=Decimal('1000.00'),
            interest_rate=Decimal('12.00'),
            term_months=12,
            status=Loan.Status.APPROVED,
        )
        repayment = Repayment.objects.create(
            loan=loan,
            amount=Decimal('100.00'),
        )

        self.assertEqual(loan.repayments.count(), 1)
        self.assertEqual(repayment.amount, Decimal('100.00'))

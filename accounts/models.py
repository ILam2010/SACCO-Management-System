from django.db import models

from members.models import Member


class Account(models.Model):
    class AccountType(models.TextChoices):
        SAVINGS = 'savings', 'Savings'
        SHARES = 'shares', 'Shares'
        LOAN = 'loan', 'Loan'
        GENERAL = 'general', 'General'

    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='accounts')
    account_number = models.CharField(max_length=30, unique=True)
    account_type = models.CharField(
        max_length=10,
        choices=AccountType.choices,
        default=AccountType.GENERAL,
    )
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['account_number']

    def __str__(self):
        return f'{self.account_number} ({self.member.full_name})'

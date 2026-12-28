from django.db import models
from django.core.exceptions import ValidationError

from accounts.models import Account


class Saving(models.Model):
    class TransactionType(models.TextChoices):
        DEPOSIT = 'deposit', 'Deposit'
        WITHDRAWAL = 'withdrawal', 'Withdrawal'

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name='savings_transactions',
    )
    transaction_type = models.CharField(
        max_length=10,
        choices=TransactionType.choices,
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    reference = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if self.amount <= 0:
            raise ValidationError({'amount': 'Savings transactions require a positive amount.'})

        if self.transaction_type == self.TransactionType.WITHDRAWAL:
            if self.account.balance < self.amount:
                raise ValidationError({'amount': 'Insufficient account balance.'})
            self.account.balance -= self.amount
        else:
            self.account.balance += self.amount

        super().save(*args, **kwargs)
        self.account.save(update_fields=['balance'])

    def __str__(self):
        return f'{self.transaction_type}: {self.amount}'

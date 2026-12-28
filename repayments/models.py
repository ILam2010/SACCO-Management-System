from django.db import models

from loans.models import Loan


class Repayment(models.Model):
    loan = models.ForeignKey(Loan, on_delete=models.CASCADE, related_name='repayments')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    paid_at = models.DateTimeField(auto_now_add=True)
    reference = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['-paid_at']

    def __str__(self):
        return f'Repayment {self.amount} for loan {self.loan_id}'

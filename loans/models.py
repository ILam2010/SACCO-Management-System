from django.db import models

from members.models import Member


class Loan(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        ACTIVE = 'active', 'Active'
        CLOSED = 'closed', 'Closed'
        REJECTED = 'rejected', 'Rejected'

    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='loans')
    principal = models.DecimalField(max_digits=12, decimal_places=2)
    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        help_text='Annual percentage rate',
    )
    term_months = models.PositiveIntegerField(default=12)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.member.member_number} loan {self.principal}'

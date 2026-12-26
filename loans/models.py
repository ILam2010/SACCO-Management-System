
from django.db import models
from django.db.models import PROTECT
from members.models import Member


class Loan(models.Model):

    class LoanType(models.TextChoices):
        ORDINARY = "ordinary", "Ordinary Loan"
        EMERGENCY = "emergency", "Emergency Loan"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
        ACTIVE = "active", "Active"
        OVERDUE = "overdue", "Overdue"
        COMPLETED = "completed", "Completed"

    # New relationship with registered members
    member = models.ForeignKey(
        Member,
        on_delete=PROTECT,
        related_name="loans",
        null=True,
        blank=True
    )

    # Retained temporarily for existing loan records
    member_name = models.CharField(max_length=150)

    loan_type = models.CharField(
        max_length=20,
        choices=LoanType.choices,
        default=LoanType.ORDINARY
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    purpose = models.TextField()

    term = models.PositiveIntegerField()

    application_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    approved_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    decision_date = models.DateTimeField(
        null=True,
        blank=True
    )

    decision_reason = models.TextField(blank=True)

    def __str__(self):
        name = self.member.full_name if self.member else self.member_name
        return f"Loan #{self.id} - {name}"

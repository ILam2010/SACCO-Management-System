from django.db import models

from members.models import Member


class Share(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='shares')
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    purchased_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-purchased_at']

    @property
    def total_value(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f'{self.member.member_number}: {self.quantity} shares'

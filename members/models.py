
from django.db import models
from django.core.validators import RegexValidator


class Member(models.Model):
    full_name = models.CharField(max_length=150)

    email = models.EmailField(unique=True)

    phone_number = models.CharField(
        max_length=10,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message="Phone number must contain exactly 10 digits."
            )
        ]
    )

    address = models.CharField(max_length=255)

    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name

from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class User(AbstractUser):
    class Role(models.TextChoices):
        MANAGER = "MANAGER", "Manager"
        DISTRIBUTOR = "DISTRIBUTOR", "Distributor"
        BENEFICIARY = "BENEFICIARY", "Beneficiary"

    role = models.CharField(
        max_length=20, choices=Role.choices, default=Role.BENEFICIARY
    )
    assigned_center = models.ForeignKey(
        "inventory.DistributionCenter",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff",
    )

    def __str__(self):
        return f"{self.username} ({self.role})"
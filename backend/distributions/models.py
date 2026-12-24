from django.db import models
import uuid
from django.conf import settings
from inventory.models import DistributionCenter

# Create your models here.
class Beneficiary(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="beneficiary_profile",
    )
    full_name = models.CharField(max_length=120)
    gov_id = models.CharField(max_length=64, unique=True)
    phone = models.CharField(max_length=20)
    family_size = models.PositiveIntegerField(default=1)
    qr_token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    center = models.ForeignKey(
        DistributionCenter, on_delete=models.CASCADE, related_name="beneficiaries"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.gov_id})"


class DistributionRecord(models.Model):
    beneficiary = models.ForeignKey(
        Beneficiary, on_delete=models.CASCADE, related_name="records"
    )
    distributor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="distributions_logged",
    )
    center = models.ForeignKey(
        DistributionCenter, on_delete=models.CASCADE, related_name="distributions"
    )
    items_given = models.JSONField(default=list)
    notes = models.TextField(blank=True)
    distributed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-distributed_at"]

    def __str__(self):
        return f"{self.beneficiary.full_name} @ {self.distributed_at:%Y-%m-%d}"
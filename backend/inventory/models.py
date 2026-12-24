from django.db import models

# Create your models here.
class DistributionCenter(models.Model):
    name = models.CharField(max_length=120)
    location = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.location}"


class RationItem(models.Model):
    center = models.ForeignKey(
        DistributionCenter, on_delete=models.CASCADE, related_name="items"
    )
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=20, default="kg")
    stock_quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    low_stock_threshold = models.DecimalField(max_digits=10, decimal_places=2, default=20)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("center", "name")
        ordering = ["center__name", "name"]

    @property
    def is_low_stock(self):
        return self.stock_quantity <= self.low_stock_threshold

    def __str__(self):
        return f"{self.name} ({self.stock_quantity} {self.unit}) @ {self.center.name}"
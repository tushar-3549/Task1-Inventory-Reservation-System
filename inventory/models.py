
from django.db import models
from django.utils import timezone
from datetime import timedelta
import uuid

class Product(models.Model):
    name = models.CharField(max_length=100)
    total_stock = models.PositiveIntegerField()
    available_stock = models.PositiveIntegerField()
    request_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)


class Reservation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    expires_at = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    @staticmethod
    def expiry_time():
        return timezone.now() + timedelta(minutes=10)

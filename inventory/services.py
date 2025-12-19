
from django.db import transaction
from django.core.exceptions import ValidationError
from .models import Product, Reservation

def create_reservation(product_id, quantity):
    with transaction.atomic():
        product = Product.objects.select_for_update().get(id=product_id)
        if product.available_stock < quantity:
            raise ValidationError("Not enough stock")

        product.available_stock -= quantity
        product.reserved_stock += quantity
        product.save()

        return Reservation.objects.create(
            product=product,
            quantity=quantity,
            expires_at=Reservation.expiry_time()
        )


from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db import transaction
from inventory.models import Reservation

class Command(BaseCommand):
    help = "Expire reservations"

    def handle(self, *args, **kwargs):
        expired = Reservation.objects.filter(is_active=True, expires_at__lt=timezone.now())
        for r in expired:
            with transaction.atomic():
                p = r.product
                p.available_stock += r.quantity
                p.reserved_stock -= r.quantity
                p.save()
                r.is_active = False
                r.save()
        self.stdout.write("Expired reservations cleaned")

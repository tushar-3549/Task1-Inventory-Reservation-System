
from django.test import TestCase
from inventory.models import Product
from inventory.services import create_reservation

class ReservationTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Test",
            total_stock=5,
            available_stock=5,
            reserved_stock=0
        )

    def test_reservation(self):
        create_reservation(self.product.id, 2)
        self.product.refresh_from_db()
        self.assertEqual(self.product.available_stock, 3)
        self.assertEqual(self.product.reserved_stock, 2)

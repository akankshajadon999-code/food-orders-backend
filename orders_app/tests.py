import json
from decimal import Decimal
from django.db import connection
from django.test import TestCase, Client
from django.utils import timezone
from .models import MenuItems, OrderItems, Orders, Users


class OrderAPITests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Temporarily mark unmanaged models as managed to create tables in the test DB
        cls.models = [Users, MenuItems, Orders, OrderItems]
        for model in cls.models:
            model._meta.managed = True
        with connection.schema_editor() as schema_editor:
            for model in cls.models:
                schema_editor.create_model(model)

    @classmethod
    def tearDownClass(cls):
        with connection.schema_editor() as schema_editor:
            for model in reversed(cls.models):
                schema_editor.delete_model(model)
        for model in cls.models:
            model._meta.managed = False
        super().tearDownClass()

    def setUp(self):
        self.client = Client()

        # Seed a user
        self.user = Users.objects.create(
            user_name="Aman",
            email="aman@example.com",
        )

        # Seed two menu items
        self.item1 = MenuItems.objects.create(
            item_name="Paneer Tikka",
            unit_price=Decimal("150.00"),
            is_available=True,
        )
        self.item2 = MenuItems.objects.create(
            item_name="Garlic Naan",
            unit_price=Decimal("90.00"),
            is_available=True,
        )

    def test_create_order_success(self):
        payload = {
            "user_id": self.user.user_id,
            "items": [
                {"item_id": self.item1.item_id, "quantity": 2},
                {"item_id": self.item2.item_id, "quantity": 1},
            ],
        }
        response = self.client.post(
            "/orders/",
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        data = response.json()["order"]
        self.assertEqual(data["total_amount"], 390.0)
        self.assertEqual(data["status"], "pending")
        self.assertEqual(len(data["items"]), 2)
        self.assertEqual(OrderItems.objects.count(), 2)

    def test_get_order_by_id_success(self):
        order = Orders.objects.create(
            user=self.user,
            total_amount=Decimal("150.00"),
            status="pending",
            order_date=timezone.now(),
        )
        OrderItems.objects.create(
            order=order,
            item=self.item1,
            qty=1,
            unit_price=self.item1.unit_price,
        )

        response = self.client.get(f"/orders/{order.order_id}/")

        self.assertEqual(response.status_code, 200)
        data = response.json()["order"]
        self.assertEqual(data["order_id"], order.order_id)
        self.assertEqual(data["total_amount"], 150.0)

    def test_get_order_not_found(self):
        response = self.client.get("/orders/9999/")

        self.assertEqual(response.status_code, 404)
        self.assertIn("error", response.json())

    def test_completed_payments_count(self):
        Orders.objects.create(
            user=self.user,
            total_amount=Decimal("200.00"),
            status="completed",
            order_date=timezone.now(),
        )
        Orders.objects.create(
            user=self.user,
            total_amount=Decimal("100.00"),
            status="pending",
            order_date=timezone.now(),
        )

        response = self.client.get("/orders/payments/completed/")

        self.assertEqual(response.status_code, 200)
        # Matches the count returned by OrderService.get_completed_payment_count()
        self.assertEqual(list(response.json().values())[0], 1)


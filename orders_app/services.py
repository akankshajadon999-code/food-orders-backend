from .repositories import MenuRepository, UserRepository, OrderRepository
from django.db import IntegrityError, transaction
from decimal import Decimal


class MenuService:
    def __init__(self):
        self.menu_repo = MenuRepository()

    def _serialize_item(self, item) -> dict:
        """Convert a MenuItems model object into a JSON-ready dictionary."""
        return {
            "id": item.item_id,
            "name": item.item_name,
            "price": float(item.unit_price),
            "is_available": item.is_available,
        }

    def item_availability(self) -> list[dict]:
        """Return all currently available menu items."""
        items = self.menu_repo.get_available_items()

        result = []
        for item in items:
            result.append(self._serialize_item(item))

        return result


    def item_details(self, item_id: int) -> dict:
        """Return details for a single menu item, or raise LookupError if missing."""
        item = self.menu_repo.get_item_by_id(item_id)
        if item is None:
            raise LookupError(f"Menu item with id {item_id} not found.")
        return self._serialize_item(item)










class UserService:
    def __init__(self):
        self.user_repo = UserRepository()

    def _serialize_user(self, user) -> dict:
        return {
            "id": user.user_id,
            "name": user.user_name,
            "email": user.email,
            "address": user.address,
            "phone_no": user.phone_no,
        }

    def list_users(self) -> list[dict]:
        users = self.user_repo.get_all_users()
        return [self._serialize_user(user) for user in users]

    def create_user(self, data: dict) -> dict:
        name = data.get("name", "").strip()
        email = data.get("email", "").strip().lower()
        address = data.get("address", "").strip()
        phone_no = data.get("phone_no", "").strip() or None

        if not name or not email or not address:
            raise ValueError("'name', 'email', and 'address' are required.")

        try:
            user = self.user_repo.create_user(
                user_name=name,
                email=email,
                address=address,
                phone_no=phone_no,
            )
        except IntegrityError:
            raise ValueError("A user with this email already exists.")

        return self._serialize_user(user)

    def update_user(self, user_id: int, data: dict) -> dict:
        user = self.user_repo.get_user_by_id(user_id)
        if user is None:
            raise LookupError(f"User with id {user_id} not found.")

        # Use the new value if provided, otherwise keep the existing one
        name = data.get("name", user.user_name).strip()
        email = data.get("email", user.email).strip().lower()
        address = data.get("address", user.address).strip()

        if "phone_no" in data:
            phone_no = (data["phone_no"] or "").strip() or None
        else:
            phone_no = user.phone_no

        if not name or not email or not address:
            raise ValueError("'name', 'email', and 'address' cannot be empty.")

        try:
            updated_user = self.user_repo.update_user(
                user,
                user_name=name,
                email=email,
                address=address,
                phone_no=phone_no,
            )
        except IntegrityError:
            raise ValueError("A user with this email already exists.")

        return self._serialize_user(updated_user)

    def delete_user(self, user_id: int) -> None:
        user = self.user_repo.get_user_by_id(user_id)
        if user is None:
            raise LookupError(f"User with id {user_id} not found.")

        self.user_repo.delete_user(user)










class OrderService:
    def __init__(self, order_repo=None, user_repo=None, menu_repo=None):
        self.order_repo = order_repo or OrderRepository()
        self.user_repo = user_repo or UserRepository()
        self.menu_repo = menu_repo or MenuRepository()

    def create_order(self, data):
        user_id = data.get("user_id")
        items = data.get("items")

        if not user_id:
            raise ValueError("'user_id' is required.")

        if not items or not isinstance(items, list):
            raise ValueError("'items' must be a non-empty list.")

        user = self.user_repo.get_user_by_id(user_id)
        if not user:
            raise LookupError(f"User with id {user_id} not found.")

        validated_items = []
        total_amount = Decimal("0.00")

        for entry in items:
            item_id = entry.get("item_id")
            quantity = entry.get("quantity")

            if not item_id or not isinstance(quantity, int) or quantity <= 0:
                raise ValueError(
                    "Each item needs a valid 'item_id' and positive integer 'quantity'."
                )

            menu_item = self.menu_repo.get_item_by_id(item_id)
            if not menu_item:
                raise LookupError(f"Menu item with id {item_id} not found.")

            if not menu_item.is_available:
                raise ValueError(f"'{menu_item.item_name}' is currently unavailable.")

            unit_price = Decimal(str(menu_item.unit_price))
            total_amount += unit_price * quantity

            validated_items.append((menu_item, quantity, unit_price))

        with transaction.atomic():
            order = self.order_repo.create_order(
                user=user,
                total_amount=total_amount,
                status="pending",
            )

            created_items = []
            for menu_item, quantity, unit_price in validated_items:
                decremented = self.menu_repo.decrement_stock(
                    item_id=menu_item.item_id,
                    quantity=quantity,
                )
                if not decremented:
                    raise ValueError(
                        f"Insufficient stock for '{menu_item.item_name}'."
                    )

                order_item = self.order_repo.create_order_item(
                    order=order,
                    menu_item=menu_item,
                    quantity=quantity,
                    unit_price=unit_price,
                )
                created_items.append(order_item)

        return self._serialize_order(order, created_items)

    def get_order_by_id(self, order_id):
        order = self.order_repo.get_order_by_id(order_id)
        if not order:
            raise LookupError(f"Order with id {order_id} not found.")

        order_items = self.order_repo.get_items_by_order(order)
        return self._serialize_order(order, order_items)

    def get_completed_payment_count(self):
        count = self.order_repo.count_completed_payments()
        return {"completed_payments": count}

    def _serialize_order(self, order, order_items):
        return {
            "order_id": order.order_id,
            "user_id": order.user.user_id,
            "user_name": order.user.user_name,
            "status": order.status,
            "total_amount": float(order.total_amount),
            "items": [
                {
                    "item_id": oi.item.item_id,
                    "item_name": oi.item.item_name,
                    "quantity": oi.qty,
                    "unit_price": float(oi.unit_price),
                    "subtotal": float(oi.unit_price * oi.qty),
                }
                for oi in order_items
            ],
        }
    
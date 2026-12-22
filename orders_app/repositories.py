from django.db.models import F
from .models import MenuItems
from .models import Users
from .models import Orders
from .models import OrderItems
from django.utils import timezone

class MenuRepository:
  def get_available_items(self):
    return MenuItems.objects.filter(is_available=True)

  def get_item_by_id(self, item_id):
    return MenuItems.objects.filter(item_id=item_id).first()

  def decrement_stock(self, item_id: int, quantity: int) -> bool:
        """
        Atomically decrement stock only if enough quantity exists.
        Returns True if the update succeeded, False if insufficient stock.
        """
        updated_rows = MenuItems.objects.filter(
            item_id=item_id,
            is_available=True,
            stock__gte=quantity,  # <-- only matches if enough stock is left
        ).update(
            stock=F("stock") - quantity  # <-- SQL does the subtraction directly
        )
        return updated_rows == 1








class OrderRepository:
    def create_order(self, user, total_amount, status="pending"):
        return Orders.objects.create(
            user=user,
            total_amount=total_amount,
            status=status,
            order_date=timezone.now(),
                
        )


    def create_order_item(self, order, menu_item, quantity, unit_price):
        return OrderItems.objects.create(
            order=order,
            item=menu_item,
            qty=quantity,
            unit_price=unit_price,
        )

    def get_order_by_id(self, order_id):
        return Orders.objects.select_related("user").filter(order_id=order_id).first()

    def get_items_by_order(self, order):
        return OrderItems.objects.select_related("item").filter(order=order)

    def count_completed_payments(self):
        return Orders.objects.filter(status="completed").count()



  


class UserRepository:
    def get_all_users(self):
        return Users.objects.all().order_by("user_id")

    def get_user_by_id(self, user_id: int):
        return Users.objects.filter(user_id=user_id).first()

    def create_user(self, user_name: str, email: str, address: str, phone_no: str | None = None):
        return Users.objects.create(
            user_name=user_name,
            email=email,
            address=address,
            phone_no=phone_no,
        )

    def update_user(self, user: Users, user_name: str, email: str, address: str, phone_no: str | None = None):
        user.user_name = user_name
        user.email = email
        user.address = address
        user.phone_no = phone_no
        user.save()
        return user

    def delete_user(self, user: Users) -> None:
        user.delete()
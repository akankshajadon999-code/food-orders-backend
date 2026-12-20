from .repositories import MenuRepository, UserRepository
from django.db import IntegrityError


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


    
    
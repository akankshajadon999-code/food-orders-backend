from .repositories import MenuRepository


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
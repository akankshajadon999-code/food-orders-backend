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


    def item_details(self, item_id: int) -> dict:
        """Return details for a single menu item, or raise LookupError if missing."""
        item = self.menu_repo.get_item_by_id(item_id)
        if item is None:
            raise LookupError(f"Menu item with id {item_id} not found.")
        return self._serialize_item(item)
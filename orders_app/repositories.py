from .models import MenuItems


class MenuRepository:
  def get_available_items(self):
    return MenuItems.objects.filter(is_available=True)

  def get_item_by_id(self, item_id):
    return MenuItems.objects.filter(item_id=item_id).first()

  
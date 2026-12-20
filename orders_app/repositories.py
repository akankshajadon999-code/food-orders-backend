from .models import MenuItems


class MenuRepository:
  def get_available_items(self):
    return MenuItems.objects.filter(is_available=True)
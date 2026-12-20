from django.urls import path
from .views import MenuView, MenuItemDetailView

urlpatterns = [
    path("menu/", MenuView.as_view(), name="menu"),
    path("menu/<int:item_id>/", MenuItemDetailView.as_view(), name="menu-detail"),
]
from django.urls import path
from .views import MenuView, MenuItemDetailView, UserView, UserDetailView

urlpatterns = [
    path("menu/", MenuView.as_view(), name="menu"),
    path("menu/<int:item_id>/", MenuItemDetailView.as_view(), name="menu-detail"),
    path("users/", UserView.as_view(), name="user-list"),
    path("users/<int:user_id>/", UserDetailView.as_view(), name="user-detail"),
]
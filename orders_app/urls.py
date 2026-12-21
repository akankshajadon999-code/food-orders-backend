from django.urls import path
from .views import (
    CompletedPaymentsView,
    MenuItemDetailView,
    MenuView,
    OrderDetailView,
    OrderView,
    UserDetailView,
    UserView,
)

urlpatterns = [
    path("menu/", MenuView.as_view(), name="menu"),
    path("menu/<int:item_id>/", MenuItemDetailView.as_view(), name="menu-detail"),
    path("users/", UserView.as_view(), name="user-list"),
    path("users/<int:user_id>/", UserDetailView.as_view(), name="user-detail"),
    path("orders/", OrderView.as_view(), name="order-create"),
    path("orders/<int:order_id>/", OrderDetailView.as_view(), name="order-detail"),
    path(
        "orders/payments/completed/",
        CompletedPaymentsView.as_view(),
        name="completed-payments",
    ),
]
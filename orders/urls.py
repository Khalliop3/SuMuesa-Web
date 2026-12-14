from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("carrito/", views.cart_detail, name="cart_detail"),
    path("carrito/agregar/<int:mueble_id>/", views.cart_add, name="cart_add"),
    path("carrito/actualizar/", views.cart_update, name="cart_update"),
    path("carrito/eliminar/", views.cart_remove, name="cart_remove"),
    path("solicitar/", views.checkout_quote, name="checkout_quote"),
    path("mis-solicitudes/", views.my_orders, name="my_orders"),
    path("solicitud/<str:folio>/", views.order_detail, name="order_detail"),
    path("solicitud/<str:folio>/cancelar/", views.cancel_order, name="cancel_order"),
]
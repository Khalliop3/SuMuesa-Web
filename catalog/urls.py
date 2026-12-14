from django.urls import path
from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.home, name="home"),
    path("catalogo/", views.catalog_list, name="catalog_list"),
    path("mueble/<slug:slug>/", views.furniture_detail, name="furniture_detail"),
    path("favoritos/", views.favorite_list, name="favorite_list"),
    path("contacto/", views.contact, name="contact"),
    path("favoritos/toggle/<int:mueble_id>/", views.toggle_favorite, name="toggle_favorite"),
]
from django.contrib import admin
from django.utils.html import format_html
from .models import Categoria, Mueble, Favorito


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "slug", "activa")
    list_filter = ("activa",)
    search_fields = ("nombre",)
    prepopulated_fields = {"slug": ("nombre",)}
    list_editable = ("activa",)


@admin.register(Mueble)
class MuebleAdmin(admin.ModelAdmin):
    list_display = (
        "vista_previa",
        "nombre",
        "categoria",
        "precio",
        "disponibilidad",
        "destacado",
        "activo",
    )
    list_filter = ("categoria", "disponibilidad", "destacado", "activo")
    search_fields = ("nombre", "descripcion", "materiales")
    prepopulated_fields = {"slug": ("nombre",)}
    list_editable = ("precio", "disponibilidad", "destacado", "activo")
    readonly_fields = ("creado_en", "actualizado_en")

    @admin.display(description="Imagen")
    def vista_previa(self, obj):
        if obj.imagen:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;" />',
                obj.imagen.url,
            )
        return "Sin imagen"


@admin.register(Favorito)
class FavoritoAdmin(admin.ModelAdmin):
    list_display = ("usuario", "mueble", "creado_en")
    list_filter = ("creado_en",)
    search_fields = ("usuario__username", "mueble__nombre")
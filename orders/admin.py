from django.contrib import admin
from .models import DetalleSolicitud, Solicitud


class DetalleSolicitudInline(admin.TabularInline):
    model = DetalleSolicitud
    extra = 0
    readonly_fields = ("mueble", "acabado_elegido", "cantidad", "precio_unitario", "subtotal")
    can_delete = False


@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = (
        "folio",
        "cliente",
        "estatus",
        "total_estimado",
        "telefono_contacto",
        "creado_en",
    )
    list_filter = ("estatus", "creado_en")
    search_fields = ("folio", "cliente__username", "cliente__email", "telefono_contacto")
    readonly_fields = ("folio", "cliente", "total_estimado", "creado_en", "actualizado_en")
    inlines = [DetalleSolicitudInline]
    list_per_page = 25

    fieldsets = (
        (
            "Seguimiento de solicitud",
            {
                "fields": ("folio", "cliente", "estatus", "total_estimado"),
            },
        ),
        (
            "Datos de entrega y notas",
            {
                "fields": ("telefono_contacto", "direccion_entrega", "notas_cliente", "nota_admin"),
            },
        ),
        (
            "Fechas de control",
            {
                "fields": ("creado_en", "actualizado_en"),
            },
        ),
    )
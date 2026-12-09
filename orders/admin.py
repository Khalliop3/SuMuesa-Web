from django.contrib import admin
from .models import Solicitud, DetalleSolicitud


class DetalleSolicitudInline(admin.TabularInline):
    model = DetalleSolicitud
    extra = 1
    fields = ("mueble", "cantidad", "acabado_elegido", "precio_unitario")


@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = (
        "folio",
        "cliente",
        "estatus",
        "telefono_contacto",
        "total_estimado",
        "creado_en",
    )
    list_filter = ("estatus", "creado_en")
    search_fields = ("folio", "cliente__username", "cliente__email", "telefono_contacto")
    list_editable = ("estatus",)
    readonly_fields = ("folio", "total_estimado", "creado_en", "actualizado_en")
    inlines = [DetalleSolicitudInline]

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        form.instance.recalcular_total()
import uuid
from decimal import Decimal
from django.conf import settings
from django.db import models
from catalog.models import Mueble


class Solicitud(models.Model):
    ESTATUS_CHOICES = [
        ("pendiente", "Pendiente"),
        ("confirmado", "Confirmado"),
        ("en_fabricacion", "En fabricación"),
        ("entregado", "Entregado"),
        ("cancelado", "Cancelado"),
    ]

    folio = models.CharField(max_length=20, unique=True, blank=True)
    cliente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="solicitudes",
    )
    estatus = models.CharField(
        max_length=20,
        choices=ESTATUS_CHOICES,
        default="pendiente",
    )
    telefono_contacto = models.CharField(max_length=20)
    direccion_entrega = models.TextField()
    notas_cliente = models.TextField(blank=True)
    nota_admin = models.TextField(blank=True)
    total_estimado = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Solicitud de pedido"
        verbose_name_plural = "Solicitudes de pedido"
        ordering = ["-creado_en"]

    def save(self, *args, **kwargs):
        if not self.folio:
            self.folio = f"SOL-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def recalcular_total(self):
        total = sum(
            (item.subtotal for item in self.detalles.all()),
            start=Decimal("0.00"),
        )
        self.total_estimado = total
        self.save(update_fields=["total_estimado"])

    def __str__(self):
        return f"{self.folio} - {self.cliente.username} ({self.get_estatus_display()})"


class DetalleSolicitud(models.Model):
    solicitud = models.ForeignKey(
        Solicitud,
        on_delete=models.CASCADE,
        related_name="detalles",
    )
    mueble = models.ForeignKey(
        Mueble,
        on_delete=models.PROTECT,
        related_name="detalles_solicitud",
    )
    cantidad = models.PositiveIntegerField(default=1)
    acabado_elegido = models.CharField(max_length=80, blank=True)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "Detalle de solicitud"
        verbose_name_plural = "Detalles de solicitud"

    def __str__(self):
        return f"{self.cantidad}x {self.mueble.nombre} ({self.solicitud.folio})"

    @property
    def subtotal(self):
        if self.cantidad is None or self.precio_unitario is None:
            return Decimal("0.00")
        return self.cantidad * self.precio_unitario
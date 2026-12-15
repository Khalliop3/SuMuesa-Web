from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase

from catalog.models import Categoria, Mueble
from .models import DetalleSolicitud, Solicitud


class DetalleSolicitudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="cliente",
            password="clave-segura",
        )
        self.categoria = Categoria.objects.create(nombre="Comedor")
        self.mueble = Mueble.objects.create(
            categoria=self.categoria,
            nombre="Mesa",
            descripcion="Mesa de prueba",
            precio=Decimal("1500.00"),
            medidas="100 x 100 cm",
            materiales="Madera",
        )
        self.solicitud = Solicitud.objects.create(
            cliente=self.user,
            telefono_contacto="4441234567",
            direccion_entrega="Centro",
        )

    def test_subtotal_uses_quantity_and_unit_price(self):
        detalle = DetalleSolicitud.objects.create(
            solicitud=self.solicitud,
            mueble=self.mueble,
            cantidad=3,
            precio_unitario=Decimal("1500.00"),
        )

        self.assertEqual(detalle.subtotal, Decimal("4500.00"))

    def test_recalcular_total_updates_request_total(self):
        DetalleSolicitud.objects.create(
            solicitud=self.solicitud,
            mueble=self.mueble,
            cantidad=2,
            precio_unitario=Decimal("1500.00"),
        )

        self.solicitud.recalcular_total()
        self.solicitud.refresh_from_db()

        self.assertEqual(self.solicitud.total_estimado, Decimal("3000.00"))

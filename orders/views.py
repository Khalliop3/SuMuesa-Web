import uuid
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import Perfil
from catalog.models import Mueble
from .cart import QuoteCart
from .forms import ConfirmarSolicitudForm
from .models import DetalleSolicitud, Solicitud


def _generar_folio():
    fecha = timezone.now().strftime("%Y%m%d")
    sufijo = uuid.uuid4().hex[:5].upper()
    return f"SM-{fecha}-{sufijo}"


def cart_detail(request):
    cart = QuoteCart(request)
    items = list(cart)
    total = cart.get_total_estimado()
    return render(request, "orders/cart_detail.html", {"items": items, "total": total})


@require_POST
def cart_add(request, mueble_id):
    mueble = get_object_or_404(Mueble, pk=mueble_id, activo=True)
    cart = QuoteCart(request)

    try:
        cantidad = max(1, int(request.POST.get("cantidad", 1)))
    except (TypeError, ValueError):
        cantidad = 1

    acabado = request.POST.get("acabado", "").strip()
    cart.add(mueble=mueble, cantidad=cantidad, acabado=acabado, override_quantity=False)
    messages.success(request, f"Se agregó «{mueble.nombre}» al carrito de cotización.")
    return redirect("orders:cart_detail")


@require_POST
def cart_update(request):
    cart = QuoteCart(request)
    key = request.POST.get("key", "")
    mueble_id = request.POST.get("mueble_id")
    acabado = request.POST.get("acabado", "")

    try:
        cantidad = int(request.POST.get("cantidad", 1))
    except (TypeError, ValueError):
        cantidad = 1

    if cantidad <= 0:
        cart.remove(key)
        messages.info(request, "Artículo eliminado del carrito.")
    elif mueble_id:
        mueble = get_object_or_404(Mueble, pk=mueble_id, activo=True)
        cart.add(mueble=mueble, cantidad=cantidad, acabado=acabado, override_quantity=True)
        messages.success(request, "Cantidad actualizada.")

    return redirect("orders:cart_detail")


@require_POST
def cart_remove(request):
    cart = QuoteCart(request)
    key = request.POST.get("key", "")
    cart.remove(key)
    messages.info(request, "Artículo eliminado del carrito.")
    return redirect("orders:cart_detail")


@login_required
def checkout_quote(request):
    cart = QuoteCart(request)
    items = list(cart)
    if not items:
        messages.warning(request, "Tu carrito de cotización está vacío.")
        return redirect("catalog:catalog_list")

    perfil, _ = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == "POST":
        form = ConfirmarSolicitudForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                total_estimado = cart.get_total_estimado()
                solicitud = Solicitud.objects.create(
                    cliente=request.user,
                    folio=_generar_folio(),
                    telefono_contacto=form.cleaned_data["telefono_contacto"],
                    direccion_entrega=form.cleaned_data["direccion_entrega"],
                    notas_cliente=form.cleaned_data.get("notas_cliente", ""),
                    total_estimado=total_estimado,
                )
                for item in items:
                    DetalleSolicitud.objects.create(
                        solicitud=solicitud,
                        mueble=item["mueble"],
                        acabado_elegido=item["acabado"],
                        cantidad=item["cantidad"],
                        precio_unitario=item["precio_unitario"],
                    )
                cart.clear()

            messages.success(
                request,
                f"¡Solicitud registrada con folio {solicitud.folio}! Nos pondremos en contacto contigo para confirmar detalles y entrega.",
            )
            return redirect("orders:order_detail", folio=solicitud.folio)
    else:
        form = ConfirmarSolicitudForm(
            initial={
                "telefono_contacto": perfil.telefono,
                "direccion_entrega": perfil.direccion_entrega,
            }
        )

    return render(
        request,
        "orders/checkout_quote.html",
        {
            "form": form,
            "items": items,
            "total": cart.get_total_estimado(),
        },
    )


@login_required
def my_orders(request):
    solicitudes = (
        Solicitud.objects.filter(cliente=request.user)
        .prefetch_related("detalles", "detalles__mueble")
        .order_by("-creado_en")
    )
    return render(request, "orders/my_orders.html", {"solicitudes": solicitudes})


@login_required
def order_detail(request, folio):
    solicitud = get_object_or_404(
        Solicitud.objects.prefetch_related("detalles", "detalles__mueble"),
        folio=folio,
        cliente=request.user,
    )
    return render(request, "orders/order_detail.html", {"solicitud": solicitud})


@login_required
@require_POST
def cancel_order(request, folio):
    solicitud = get_object_or_404(Solicitud, folio=folio, cliente=request.user)
    if solicitud.estatus == "pendiente":
        solicitud.estatus = "cancelado"
        solicitud.save(update_fields=["estatus", "actualizada_en"])
        messages.info(request, f"La solicitud {solicitud.folio} fue cancelada.")
    else:
        messages.error(request, "Solo se pueden cancelar solicitudes que aún estén en estado Pendiente.")
    return redirect("orders:order_detail", folio=solicitud.folio)

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Categoria, Favorito, Mueble
from django.shortcuts import render

def _get_user_favorite_ids(user):
    if not user.is_authenticated:
        return set()
    return set(Favorito.objects.filter(usuario=user).values_list("mueble_id", flat=True))


def home(request):
    categorias = Categoria.objects.filter(activa=True)
    destacados = Mueble.objects.filter(activo=True, destacado=True).select_related("categoria")[:6]
    recientes = Mueble.objects.filter(activo=True).select_related("categoria")[:8]

    return render(
        request,
        "catalog/home.html",
        {
            "categorias": categorias,
            "destacados": destacados,
            "recientes": recientes,
            "favoritos_ids": _get_user_favorite_ids(request.user),
        },
    )


def catalog_list(request):
    muebles = Mueble.objects.filter(activo=True).select_related("categoria")
    categorias = Categoria.objects.filter(activa=True)

    categoria_slug = request.GET.get("categoria", "").strip()
    disponibilidad = request.GET.get("disponibilidad", "").strip()
    precio_max = request.GET.get("precio_max", "").strip()
    q = request.GET.get("q", "").strip()

    if categoria_slug:
        muebles = muebles.filter(categoria__slug=categoria_slug)
    if disponibilidad:
        muebles = muebles.filter(disponibilidad=disponibilidad)
    if precio_max:
        try:
            muebles = muebles.filter(precio__lte=float(precio_max))
        except ValueError:
            pass
    if q:
        muebles = muebles.filter(
            Q(nombre__icontains=q) | Q(descripcion__icontains=q) | Q(materiales__icontains=q)
        )

    return render(
        request,
        "catalog/catalog_list.html",
        {
            "muebles": muebles,
            "categorias": categorias,
            "categoria_actual": categoria_slug,
            "disponibilidad_actual": disponibilidad,
            "precio_max_actual": precio_max,
            "query_actual": q,
            "favoritos_ids": _get_user_favorite_ids(request.user),
        },
    )


def furniture_detail(request, slug):
    mueble = get_object_or_404(Mueble.objects.select_related("categoria"), slug=slug, activo=True)
    relacionados = Mueble.objects.filter(categoria=mueble.categoria, activo=True).exclude(pk=mueble.pk)[:4]
    es_favorito = (
        request.user.is_authenticated
        and Favorito.objects.filter(usuario=request.user, mueble=mueble).exists()
    )

    return render(
        request,
        "catalog/furniture_detail.html",
        {
            "mueble": mueble,
            "relacionados": relacionados,
            "es_favorito": es_favorito,
        },
    )

def contact(request):
    contexto = {
        "telefono": "(471) 123-4567",
        "correo": "ventas@sumuebleria.com",
        "direccion": "José Ma. Morelos y Pavón 49, Centro, 79560 Santa María del Río, S.L.P.",
        "horario": "Lunes a sábado de 9:00 a 19:00 hrs",
        "latitud": "21.8004276",
        "longitud": "-100.7382788",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=21.8004276,-100.7382788",
    }
    return render(request, "catalog/contact.html", contexto)

@login_required
@require_POST
def toggle_favorite(request, mueble_id):
    mueble = get_object_or_404(Mueble, pk=mueble_id, activo=True)
    favorito, creado = Favorito.objects.get_or_create(usuario=request.user, mueble=mueble)

    if creado:
        messages.success(request, f"«{mueble.nombre}» se guardó en tus favoritos.")
    else:
        favorito.delete()
        messages.info(request, f"«{mueble.nombre}» se quitó de tus favoritos.")

    next_url = request.POST.get("next") or request.META.get("HTTP_REFERER") or "catalog:favorite_list"
    return redirect(next_url)


@login_required
def favorite_list(request):
    favoritos = (
        Favorito.objects.filter(usuario=request.user, mueble__activo=True)
        .select_related("mueble", "mueble__categoria")
        .order_by("-id")
    )
    return render(request, "catalog/favorite_list.html", {"favoritos": favoritos})
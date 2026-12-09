from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Categoria, Mueble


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
            Q(nombre__icontains=q)
            | Q(descripcion__icontains=q)
            | Q(materiales__icontains=q)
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
        },
    )


def furniture_detail(request, slug):
    mueble = get_object_or_404(Mueble.objects.select_related("categoria"), slug=slug, activo=True)
    relacionados = (
        Mueble.objects.filter(categoria=mueble.categoria, activo=True)
        .exclude(pk=mueble.pk)[:4]
    )

    return render(
        request,
        "catalog/furniture_detail.html",
        {
            "mueble": mueble,
            "relacionados": relacionados,
        },
    )
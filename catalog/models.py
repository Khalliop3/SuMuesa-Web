from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    descripcion = models.TextField(blank=True)
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Mueble(models.Model):
    DISPONIBILIDAD_CHOICES = [
        ("entrega_inmediata", "Entrega inmediata"),
        ("sobre_pedido", "Sobre pedido"),
    ]

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="muebles",
    )
    nombre = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    medidas = models.CharField(
        max_length=120,
        help_text="Ej. 180 cm largo x 90 cm ancho x 75 cm alto",
    )
    materiales = models.CharField(
        max_length=200,
        help_text="Ej. Madera de pino estufada y tela lino",
    )
    acabados_disponibles = models.CharField(
        max_length=200,
        blank=True,
        help_text="Separados por coma. Ej. Nogal, Natural, Blanco mate",
    )
    disponibilidad = models.CharField(
        max_length=25,
        choices=DISPONIBILIDAD_CHOICES,
        default="entrega_inmediata",
    )
    tiempo_entrega = models.CharField(
        max_length=80,
        default="2 a 5 días hábiles",
    )
    imagen = models.ImageField(upload_to="muebles/", blank=True, null=True)
    destacado = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mueble"
        verbose_name_plural = "Muebles"
        ordering = ["-creado_en"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nombre)
            slug = base_slug
            contador = 1
            while Mueble.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{contador}"
                contador += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def lista_acabados(self):
        if not self.acabados_disponibles:
            return []
        return [a.strip() for a in self.acabados_disponibles.split(",") if a.strip()]

    def __str__(self):
        return self.nombre


class Favorito(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="favoritos",
    )
    mueble = models.ForeignKey(
        Mueble,
        on_delete=models.CASCADE,
        related_name="favoritos_de",
    )
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Favorito"
        verbose_name_plural = "Favoritos"
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "mueble"],
                name="unique_usuario_mueble_favorito",
            )
        ]

    def __str__(self):
        return f"{self.usuario.username} -> {self.mueble.nombre}"
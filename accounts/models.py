from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class Perfil(models.Model):
    ROLES = [
        ("cliente", "Cliente"),
        ("administrador", "Administrador"),
    ]

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="perfil",
    )
    rol = models.CharField(max_length=20, choices=ROLES, default="cliente")
    telefono = models.CharField(max_length=20, blank=True)
    direccion_entrega = models.TextField(blank=True)

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfiles"

    def __str__(self):
        return f"{self.usuario.username} ({self.get_rol_display()})"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def crear_o_actualizar_perfil(sender, instance, created, **kwargs):
    if created:
        rol_inicial = "administrador" if instance.is_staff or instance.is_superuser else "cliente"
        Perfil.objects.create(usuario=instance, rol=rol_inicial)
    else:
        Perfil.objects.get_or_create(usuario=instance)
# Create your models here.

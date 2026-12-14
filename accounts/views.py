from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .forms import PerfilClienteForm, RegistroClienteForm
from .models import Perfil


def register_view(request):
    if request.user.is_authenticated:
        return redirect("catalog:home")

    if request.method == "POST":
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"¡Bienvenido(a) a SuMuesa, {user.first_name}!")
            return redirect("catalog:home")
    else:
        form = RegistroClienteForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile_view(request):
    perfil, _ = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == "POST":
        form = PerfilClienteForm(request.POST, instance=perfil, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Tus datos de perfil se actualizaron correctamente.")
            return redirect("accounts:profile")
    else:
        form = PerfilClienteForm(instance=perfil, user=request.user)

    return render(request, "accounts/profile.html", {"form": form})
from django import forms


class ConfirmarSolicitudForm(forms.Form):
    telefono_contacto = forms.CharField(
        label="Teléfono de contacto",
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={"placeholder": "Ej. 444 123 4567"}),
    )
    direccion_entrega = forms.CharField(
        label="Dirección de entrega",
        required=True,
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Calle, número, colonia, ciudad y referencias"}),
    )
    notas_cliente = forms.CharField(
        label="Notas o especificaciones adicionales (opcional)",
        required=False,
        widget=forms.Textarea(attrs={"rows": 2, "placeholder": "Color especial, horario preferente, dudas de fabricación..."}),
    )
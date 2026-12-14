from decimal import Decimal
from catalog.models import Mueble

CART_SESSION_KEY = "sumuesa_cart"


class QuoteCart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if cart is None:
            cart = self.session[CART_SESSION_KEY] = {}
        self.cart = cart

    def _build_key(self, mueble_id, acabado=""):
        acabado_clean = (acabado or "").strip()
        return f"{mueble_id}:{acabado_clean}"

    def add(self, mueble, cantidad=1, acabado="", override_quantity=False):
        key = self._build_key(mueble.id, acabado)
        if key not in self.cart:
            self.cart[key] = {
                "mueble_id": mueble.id,
                "acabado": (acabado or "").strip(),
                "cantidad": 0,
                "precio": str(mueble.precio),
            }
        if override_quantity:
            self.cart[key]["cantidad"] = max(1, int(cantidad))
        else:
            self.cart[key]["cantidad"] += max(1, int(cantidad))
        self.save()

    def remove(self, key):
        if key in self.cart:
            del self.cart[key]
            self.save()

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        mueble_ids = [item["mueble_id"] for item in self.cart.values()]
        muebles = Mueble.objects.filter(id__in=mueble_ids, activo=True).select_related("categoria")
        muebles_map = {m.id: m for m in muebles}

        for key, item in list(self.cart.items()):
            mueble = muebles_map.get(item["mueble_id"])
            if not mueble:
                continue
            precio = Decimal(str(mueble.precio))
            cantidad = int(item["cantidad"])
            yield {
                "key": key,
                "mueble": mueble,
                "acabado": item.get("acabado", ""),
                "cantidad": cantidad,
                "precio_unitario": precio,
                "subtotal": precio * cantidad,
            }

    def __len__(self):
        return sum(int(item["cantidad"]) for item in self.cart.values())

    def get_total_estimado(self):
        return sum((item["subtotal"] for item in self), Decimal("0.00"))
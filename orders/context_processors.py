from .cart import QuoteCart


def cart_summary(request):
    return {"cart_count": len(QuoteCart(request))}
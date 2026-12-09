"""Lògica de funció independent de FastAPI o del proveïdor cloud."""

# Estat en memòria només per a la demostració local.
_orders = []

def handler(event, context=None):
    body = event.get("body") or {}
    product, quantity = body.get("product"), body.get("quantity")
    if product not in {"LLIBRETA", "BOLIGRAF"} or not isinstance(quantity, int) or quantity < 1:
        return {"statusCode": 400, "body": {"ok": False, "message": "Dades no vàlides."}}
    order = {"id": len(_orders) + 1, "product": product, "quantity": quantity}
    _orders.append(order)
    return {"statusCode": 201, "body": {
        "ok": True, "message": "La funció ha processat la comanda.",
        "order": order
    }}

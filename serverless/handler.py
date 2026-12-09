"""Lògica de funció independent de FastAPI o del proveïdor cloud."""

def handler(event, context=None):
    body = event.get("body") or {}
    product, quantity = body.get("product"), body.get("quantity")
    if product not in {"LLIBRETA", "BOLIGRAF"} or not isinstance(quantity, int) or quantity < 1:
        return {"statusCode": 400, "body": {"ok": False, "message": "Dades no vàlides."}}
    return {"statusCode": 201, "body": {
        "ok": True, "message": "La funció ha processat la comanda.",
        "order": {"product": product, "quantity": quantity}
    }}

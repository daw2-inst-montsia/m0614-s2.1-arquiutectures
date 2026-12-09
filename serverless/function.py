"""Funció local de domini. No depèn d'un proveïdor serverless."""
from shared.domain import validate_order,new_order
def handle_order(payload,store):
    validate_order(payload.product_code,payload.quantity)
    order=new_order(payload.product_code,payload.quantity);store.append(order);return order

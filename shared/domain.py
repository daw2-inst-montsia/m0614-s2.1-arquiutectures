"""Regles comunes del cas: productes vàlids i dades d'una comanda."""
from uuid import uuid4

PRODUCTS = {"LLIBRETA": "Llibreta", "BOLIGRAF": "Bolígraf"}

class DomainError(Exception):
    def __init__(self, message: str, status_code: int):
        self.message = message
        self.status_code = status_code

def validate_order(product_code: str, quantity: int) -> None:
    if product_code not in PRODUCTS:
        raise DomainError("El producte no existeix al catàleg.", 404)
    if quantity <= 0:
        raise DomainError("La quantitat ha de ser un enter positiu.", 422)

def new_order(product_code: str, quantity: int) -> dict:
    return {"id": str(uuid4())[:8], "product": product_code, "quantity": quantity}

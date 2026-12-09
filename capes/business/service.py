"""Capa de negoci: valida les dades i coordina el repositori."""
from shared.domain import validate_order,new_order
from capes.data import repository
def create_order(code,quantity):
    validate_order(code,quantity)
    return repository.add(new_order(code,quantity))

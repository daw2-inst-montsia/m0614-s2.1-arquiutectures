"""Contracte únic del servei de negoci, reutilitzat pels dos consumidors."""
from shared.domain import validate_order,new_order
orders=[]
def create_order(product_code,quantity):
    validate_order(product_code,quantity)
    order=new_order(product_code,quantity);orders.append(order);return order
def list_orders():return list(orders)

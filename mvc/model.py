"""Model: manté les dades i aplica les regles del cas."""
from shared.domain import validate_order,new_order
class OrderModel:
    def __init__(self):self.orders=[]
    def create(self,code,quantity):
        validate_order(code,quantity);o=new_order(code,quantity);self.orders.append(o);return o
    def all(self):return list(self.orders)

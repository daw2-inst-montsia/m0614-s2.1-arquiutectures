"""El productor crea la comanda i, després, emet OrderCreated."""
from shared.domain import validate_order,new_order
from eda.event_bus import publish
orders=[];audit=[]
def record(event):audit.append({"event":event["type"],"order_id":event["order"]["id"]})
def create_order(code,quantity):
    validate_order(code,quantity);o=new_order(code,quantity);orders.append(o)
    publish("OrderCreated",{"type":"OrderCreated","order":o.copy()});return o

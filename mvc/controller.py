from mvc.model import add_order, all_orders

def create_order(product, quantity):
    order = add_order(product, quantity)
    if order is None:
        return None, "Producte o quantitat no vàlids."
    return order, None

def list_orders():
    return all_orders()

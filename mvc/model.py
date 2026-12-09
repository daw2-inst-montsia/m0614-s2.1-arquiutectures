_orders = []
_PRODUCTS = {"LLIBRETA", "BOLIGRAF"}

def add_order(product, quantity):
    if product not in _PRODUCTS or quantity < 1:
        return None
    order = {"id": len(_orders) + 1, "product": product, "quantity": quantity}
    _orders.append(order)
    return order

def all_orders():
    return list(_orders)

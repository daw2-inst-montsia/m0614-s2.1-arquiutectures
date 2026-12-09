class InMemoryOrderRepository:
    """Capa de dades: desa les comandes en memòria durant aquesta execució."""
    def __init__(self):
        self._orders = []

    def save(self, product, quantity):
        order = {"id": len(self._orders) + 1, "product": product, "quantity": quantity}
        self._orders.append(order)
        return order

    def list_all(self):
        return list(self._orders)

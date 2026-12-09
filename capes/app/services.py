class OrderService:
    """Capa de negoci: valida i demana al repositori que dese."""
    PRODUCTS = {"LLIBRETA", "BOLIGRAF"}

    def __init__(self, repository):
        self.repository = repository

    def create(self, product, quantity):
        if product not in self.PRODUCTS or quantity < 1:
            return None, "Producte o quantitat no vàlids."
        return self.repository.save(product, quantity), None

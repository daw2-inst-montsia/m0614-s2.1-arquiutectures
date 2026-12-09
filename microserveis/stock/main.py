from fastapi import FastAPI

app = FastAPI(title="Servei d'estoc")
stock = {"LLIBRETA": 20, "BOLIGRAF": 30}

@app.post("/reserve")
def reserve(payload: dict):
    product, quantity = payload.get("product"), payload.get("quantity")
    if product not in stock or not isinstance(quantity, int) or quantity < 1:
        return {"ok": False, "message": "Dades no vàlides."}
    if quantity > stock[product]:
        return {"ok": False, "message": "No hi ha prou estoc."}
    stock[product] -= quantity
    return {"ok": True, "remaining": stock[product]}

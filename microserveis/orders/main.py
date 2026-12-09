import os
import httpx
from fastapi import FastAPI

app = FastAPI(title="Servei de comandes")
STOCK_URL = os.getenv("STOCK_URL", "http://localhost:8002")
orders = []

@app.post("/orders")
async def create_order(payload: dict):
    product, quantity = payload.get("product"), payload.get("quantity")
    if product not in {"LLIBRETA", "BOLIGRAF"} or not isinstance(quantity, int) or quantity < 1:
        return {"message": "Dades no vàlides."}
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{STOCK_URL}/reserve", json=payload)
    stock_result = response.json()
    if not stock_result["ok"]:
        return {"message": stock_result["message"]}
    order = {"id": len(orders) + 1, "product": product, "quantity": quantity}
    orders.append(order)
    return {"message": "Comanda registrada; estoc reservat per un altre servei.", "order": order}

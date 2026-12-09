import os
import httpx
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Servei de comandes")
STOCK_URL = os.getenv("STOCK_URL", "http://localhost:8002")
orders = []

@app.post("/orders")
async def create_order(payload: dict):
    product, quantity = payload.get("product"), payload.get("quantity")
    if product not in {"LLIBRETA", "BOLIGRAF"} or not isinstance(quantity, int) or quantity < 1:
        return JSONResponse({"message": "Dades no vàlides."}, status_code=400)
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{STOCK_URL}/reserve", json=payload)
    stock_result = response.json()
    if not stock_result["ok"]:
        return JSONResponse({"message": stock_result["message"]}, status_code=409)
    order = {"id": len(orders) + 1, "product": product, "quantity": quantity}
    orders.append(order)
    return {"message": "Comanda registrada; estoc reservat per un altre servei.", "order": order}

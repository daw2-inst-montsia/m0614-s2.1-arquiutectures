from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Exemple de servei web")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")
orders = []

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "api.html", {"architecture": "Servei web: client + API"})

@app.post("/api/orders")
async def create_order(payload: dict):
    product = payload.get("product")
    quantity = payload.get("quantity")
    if product not in {"LLIBRETA", "BOLIGRAF"} or not isinstance(quantity, int) or quantity < 1:
        return {"ok": False, "message": "Producte o quantitat no vàlids."}
    order = {"id": len(orders) + 1, "product": product, "quantity": quantity}
    orders.append(order)
    return {"ok": True, "message": "L'API ha registrat la comanda.", "order": order}

@app.get("/api/orders")
async def list_orders():
    return {"orders": orders}

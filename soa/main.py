from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Exemple SOA")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")
orders = []

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "SOA · servei de negoci reutilitzable",
        "form_action": "/services/orders"
    })

@app.post("/services/orders", response_class=HTMLResponse)
def submit_order(request: Request, product: str = Form(), quantity: int = Form()):
    # El mateix contracte del servei podria ser consumit per altres aplicacions.
    result = create_order_service({"product": product, "quantity": quantity})
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "SOA · servei de negoci reutilitzable",
        "form_action": "/services/orders", "message": result["message"],
        "order": result.get("order")
    }, status_code=400 if not result["ok"] else 200)

@app.post("/api/admin/orders")
def admin_client(payload: dict):
    # Exemple d'un segon consumidor que reutilitza el mateix servei.
    return create_order_service(payload)

def create_order_service(payload):
    product, quantity = payload.get("product"), payload.get("quantity")
    if product not in {"LLIBRETA", "BOLIGRAF"} or not isinstance(quantity, int) or quantity < 1:
        return {"ok": False, "message": "Dades no vàlides."}
    order = {"id": len(orders) + 1, "product": product, "quantity": quantity}
    orders.append(order)
    return {"ok": True, "message": "Servei SOA: comanda registrada.", "order": order}

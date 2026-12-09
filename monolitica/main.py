from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Exemple monolític")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")
orders = []

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "Monolítica", "orders": orders
    })

@app.post("/orders", response_class=HTMLResponse)
def create_order(request: Request, product: str = Form(), quantity: int = Form()):
    if product not in {"LLIBRETA", "BOLIGRAF"} or quantity < 1:
        return templates.TemplateResponse(request, "index.html", {
            "architecture": "Monolítica", "message": "Dades no vàlides.", "orders": orders
        }, status_code=400)
    order = {"id": len(orders) + 1, "product": product, "quantity": quantity}
    orders.append(order)
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "Monolítica", "message": "Comanda registrada en l'aplicació.",
        "order": order, "orders": orders
    })

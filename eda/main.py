from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Exemple EDA didàctic")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")
orders = []
stock = {"LLIBRETA": 20, "BOLIGRAF": 30}
events = []

def publish(event):
    """Bus local síncron: lliura l'esdeveniment als consumidors registrats."""
    events.append(event)
    update_stock(event)

def update_stock(event):
    product = event["product"]
    stock[product] -= event["quantity"]

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "EDA · esdeveniment local", "orders": orders,
        "message": "Estoc: " + str(stock)
    })

@app.post("/orders", response_class=HTMLResponse)
def create_order(request: Request, product: str = Form(), quantity: int = Form()):
    if product not in stock or quantity < 1:
        return templates.TemplateResponse(request, "index.html", {
            "architecture": "EDA · esdeveniment local", "message": "Dades no vàlides."
        }, status_code=400)
    if quantity > stock[product]:
        return templates.TemplateResponse(request, "index.html", {
            "architecture": "EDA · esdeveniment local", "message": "No hi ha prou estoc."
        }, status_code=400)
    order = {"id": len(orders) + 1, "product": product, "quantity": quantity}
    orders.append(order)
    publish({"type": "OrderCreated", **order})
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "EDA · OrderCreated publicat",
        "message": "Comanda acceptada. El consumidor ha processat OrderCreated. Estoc: " + str(stock),
        "order": order, "orders": orders
    })

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from capes.app.services import OrderService
from capes.app.repositories import InMemoryOrderRepository

ROOT = Path(__file__).resolve().parents[1]
repository = InMemoryOrderRepository()
service = OrderService(repository)
app = FastAPI(title="Exemple en capes")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "De capes", "orders": repository.list_all()
    })

@app.post("/orders", response_class=HTMLResponse)
def create_order(request: Request, product: str = Form(), quantity: int = Form()):
    order, error = service.create(product, quantity)
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "De capes", "message": error or "Comanda registrada per les capes.",
        "order": order, "orders": repository.list_all()
    }, status_code=400 if error else 200)

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from mvc.controller import create_order, list_orders

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Exemple MVC")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "MVC", "orders": list_orders()
    })

@app.post("/orders", response_class=HTMLResponse)
def post_order(request: Request, product: str = Form(), quantity: int = Form()):
    order, error = create_order(product, quantity)
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "MVC · Vista → Controlador → Model",
        "message": error or "El controlador ha rebut el resultat del model.",
        "order": order, "orders": list_orders()
    }, status_code=400 if error else 200)

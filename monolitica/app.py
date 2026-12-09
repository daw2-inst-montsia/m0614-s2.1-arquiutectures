"""Enfoc monolític: interfície, regla i registre en una aplicació compacta."""
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from shared.domain import DomainError, new_order, validate_order
from shared.web import context, templates, ROOT

app = FastAPI(title="Monolítica")
app.mount("/static", StaticFiles(directory=str(ROOT / "shared/static")), name="static")
orders = []
class Payload(BaseModel):
    product_code: str
    quantity: int
def create(product_code, quantity):
    validate_order(product_code, quantity)
    order = new_order(product_code, quantity); orders.append(order); return order
@app.get("/", response_class=HTMLResponse)
def home(request: Request): return templates.TemplateResponse(request, "order_form.html", context(request, orders, architecture="Monolítica"))
@app.post("/orders/form", response_class=HTMLResponse)
async def form(request: Request):
    data = await request.form()
    try:
        q = int(data.get("quantity", "")); order = create(data.get("product_code", ""), q)
        return templates.TemplateResponse(request, "order_form.html", context(request, orders, f"Comanda {order['id']} creada: {order['product']} × {order['quantity']}.", architecture="Monolítica"))
    except (ValueError, DomainError) as e:
        msg = e.message if isinstance(e, DomainError) else "La quantitat ha de ser un enter positiu."
        return templates.TemplateResponse(request, "order_form.html", context(request, orders, error=msg, architecture="Monolítica"))
@app.post("/api/orders", status_code=201)
def api_create(payload: Payload):
    try: return create(payload.product_code, payload.quantity)
    except DomainError as e: return JSONResponse({"detail":e.message}, status_code=e.status_code)
@app.get("/api/orders")
def api_list(): return orders

import os
from pathlib import Path
import httpx
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Client web")
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
ORDERS_URL = os.getenv("ORDERS_URL", "http://localhost:8001")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {"architecture": "Microserveis · client web"})

@app.post("/orders", response_class=HTMLResponse)
async def create_order(request: Request, product: str = Form(), quantity: int = Form()):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{ORDERS_URL}/orders", json={"product": product, "quantity": quantity})
    result = response.json()
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "Microserveis · client → orders → stock",
        "message": result["message"], "order": result.get("order")
    }, status_code=response.status_code)

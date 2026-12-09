from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from serverless.handler import handler

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Serverless: adaptador local")
app.mount("/static", StaticFiles(directory=ROOT / "shared/static"), name="static")
templates = Jinja2Templates(directory=ROOT / "shared/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {"architecture": "Serverless · simulació local"})

@app.post("/orders", response_class=HTMLResponse)
def create_order(request: Request, product: str = Form(), quantity: int = Form()):
    result = handler({"body": {"product": product, "quantity": quantity}})
    body = result["body"]
    return templates.TemplateResponse(request, "index.html", {
        "architecture": "Serverless · handler(event, context)",
        "message": body["message"], "order": body.get("order")
    }, status_code=result["statusCode"])

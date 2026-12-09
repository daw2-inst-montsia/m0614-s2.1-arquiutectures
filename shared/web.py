"""Presentació compartida; la lògica d'arquitectura continua en cada variant."""
from pathlib import Path
from fastapi.templating import Jinja2Templates

ROOT = Path(__file__).resolve().parents[1]
templates = Jinja2Templates(directory=str(ROOT / "shared" / "templates"))
PRODUCTS = [("LLIBRETA", "Llibreta"), ("BOLIGRAF", "Bolígraf")]

def context(request, orders, message=None, error=None, architecture=None):
    return {"request": request, "products": PRODUCTS, "orders": orders, "message": message, "error": error, "architecture": architecture}

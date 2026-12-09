from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse,JSONResponse
from pydantic import BaseModel
from shared.domain import DomainError
from shared.web import context,templates
from capes.business.service import create_order
from capes.data.repository import all_orders
router=APIRouter()
class Payload(BaseModel): product_code:str; quantity:int
@router.get("/",response_class=HTMLResponse)
def home(request:Request): return templates.TemplateResponse(request,"order_form.html",context(request,all_orders(),architecture="De capes"))
@router.post("/orders/form",response_class=HTMLResponse)
async def form(request:Request):
    d=await request.form()
    try:
        q=int(d.get("quantity","")); o=create_order(d.get("product_code",""),q)
        return templates.TemplateResponse(request,"order_form.html",context(request,all_orders(),f"Comanda {o['id']} creada: {o['product']} × {o['quantity']}.",architecture="De capes"))
    except (ValueError,DomainError) as e:
        msg=e.message if isinstance(e,DomainError) else "La quantitat ha de ser un enter positiu."
        return templates.TemplateResponse(request,"order_form.html",context(request,all_orders(),error=msg,architecture="De capes"))
@router.post("/api/orders",status_code=201)
def api_create(p:Payload):
    try:return create_order(p.product_code,p.quantity)
    except DomainError as e:return JSONResponse({"detail":e.message},status_code=e.status_code)
@router.get("/api/orders")
def api_list():return all_orders()

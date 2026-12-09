"""Controlador: rep les peticions i coordina model i vista."""
from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse,JSONResponse
from pydantic import BaseModel
from shared.domain import DomainError
from shared.web import context,templates
from mvc.model import OrderModel
router=APIRouter();model=OrderModel()
class Payload(BaseModel):product_code:str;quantity:int
@router.get("/",response_class=HTMLResponse)
def home(request:Request):return templates.TemplateResponse(request,"order_form.html",context(request,model.all(),architecture="MVC"))
@router.post("/orders/form",response_class=HTMLResponse)
async def form(request:Request):
 d=await request.form()
 try:
  o=model.create(d.get("product_code",""),int(d.get("quantity","")));return templates.TemplateResponse(request,"order_form.html",context(request,model.all(),f"Comanda {o['id']} creada: {o['product']} × {o['quantity']}.",architecture="MVC"))
 except (ValueError,DomainError) as e:return templates.TemplateResponse(request,"order_form.html",context(request,model.all(),error=e.message if isinstance(e,DomainError) else "La quantitat ha de ser un enter positiu.",architecture="MVC"))
@router.post("/api/orders",status_code=201)
def api_create(p:Payload):
 try:return model.create(p.product_code,p.quantity)
 except DomainError as e:return JSONResponse({"detail":e.message},status_code=e.status_code)
@router.get("/api/orders")
def api_list():return model.all()

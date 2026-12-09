"""Adaptadors de consumidor: els dos deleguen en el mateix contracte SOA."""
from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse,JSONResponse
from pydantic import BaseModel
from shared.domain import DomainError
from shared.web import context,templates
from soa.service import create_order,list_orders
router=APIRouter()
class Payload(BaseModel):product_code:str;quantity:int
@router.get("/",response_class=HTMLResponse)
def web(request:Request):return templates.TemplateResponse(request,"order_form.html",context(request,list_orders(),architecture="SOA · consumidor web"))
@router.post("/orders/form",response_class=HTMLResponse)
async def web_create(request:Request):
 d=await request.form()
 try:
  o=create_order(d.get("product_code",""),int(d.get("quantity","")));return templates.TemplateResponse(request,"order_form.html",context(request,list_orders(),f"Comanda {o['id']} creada: {o['product']} × {o['quantity']}.",architecture="SOA · consumidor web"))
 except (ValueError,DomainError) as e:return templates.TemplateResponse(request,"order_form.html",context(request,list_orders(),error=e.message if isinstance(e,DomainError) else "La quantitat ha de ser un enter positiu.",architecture="SOA · consumidor web"))
@router.post("/api/orders",status_code=201)
def api_create(p:Payload):
 try:return create_order(p.product_code,p.quantity)
 except DomainError as e:return JSONResponse({"detail":e.message},status_code=e.status_code)
@router.get("/api/orders")
def api_list():return list_orders()

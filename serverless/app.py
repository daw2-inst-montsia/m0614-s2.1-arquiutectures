"""Adaptador HTTP local: tradueix HTTP a la crida de funció."""
from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse,JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from shared.domain import DomainError
from shared.web import ROOT,context,templates
from serverless.function import handle_order
app=FastAPI(title="Serverless local (simulació)");app.mount("/static",StaticFiles(directory=str(ROOT/"shared/static")),name="static");orders=[]
class Payload(BaseModel):product_code:str;quantity:int
@app.get("/",response_class=HTMLResponse)
def home(request:Request):return templates.TemplateResponse(request,"order_form.html",context(request,orders,architecture="Serverless local · funció + adaptador"))
@app.post("/orders/form",response_class=HTMLResponse)
async def form(request:Request):
 d=await request.form()
 try:
  o=handle_order(Payload(product_code=d.get("product_code",""),quantity=int(d.get("quantity",""))),orders)
  return templates.TemplateResponse(request,"order_form.html",context(request,orders,f"Comanda {o['id']} creada: {o['product']} × {o['quantity']}.",architecture="Serverless local"))
 except (ValueError,DomainError) as e:
  return templates.TemplateResponse(request,"order_form.html",context(request,orders,error=e.message if isinstance(e,DomainError) else "La quantitat ha de ser un enter positiu.",architecture="Serverless local"))
@app.post("/api/orders",status_code=201)
def api_create(p:Payload):
 try:return handle_order(p,orders)
 except DomainError as e:return JSONResponse({"detail":e.message},status_code=e.status_code)
@app.get("/api/orders")
def api_list():return orders

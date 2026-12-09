from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse,JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from shared.domain import DomainError
from shared.web import ROOT,context,templates
from eda.event_bus import subscribe
from eda.service import orders,audit,record,create_order
subscribe("OrderCreated",record)
app=FastAPI(title="EDA amb bus síncron en memòria");app.mount("/static",StaticFiles(directory=str(ROOT/"shared/static")),name="static")
class Payload(BaseModel):product_code:str;quantity:int
def page(request,message=None,error=None):
 c=context(request,orders,message,error,architecture="EDA · bus síncron en memòria");c["audit"]=audit
 return templates.TemplateResponse(request,"eda.html",c)
@app.get("/",response_class=HTMLResponse)
def home(request:Request):return page(request)
@app.post("/orders/form",response_class=HTMLResponse)
async def form(request:Request):
 d=await request.form()
 try:
  o=create_order(d.get("product_code",""),int(d.get("quantity","")));return page(request,f"Comanda {o['id']} creada; OrderCreated consumit.")
 except (ValueError,DomainError) as e:return page(request,error=e.message if isinstance(e,DomainError) else "La quantitat ha de ser un enter positiu.")
@app.post("/api/orders",status_code=201)
def api_create(p:Payload):
 try:return create_order(p.product_code,p.quantity)
 except DomainError as e:return JSONResponse({"detail":e.message},status_code=e.status_code)
@app.get("/api/orders")
def api_list():return orders

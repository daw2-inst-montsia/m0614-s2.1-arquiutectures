import os
import httpx
from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
app=FastAPI(title="Microserveis · client web")
t=Jinja2Templates(directory="templates");app.mount("/static",StaticFiles(directory="static"),name="static")
ORDERS=os.getenv("ORDER_SERVICE_URL","http://localhost:8001")
@app.get("/",response_class=HTMLResponse)
async def home(request:Request):
 async with httpx.AsyncClient(trust_env=False) as c:
  try: r=await c.get(ORDERS+"/orders"); orders=r.json(); error=None
  except httpx.HTTPError: orders=[];error="El servei de comandes no està disponible."
 return t.TemplateResponse(request,"index.html",{"request":request,"orders":orders,"error":error,"message":None})
@app.post("/orders/form",response_class=HTMLResponse)
async def create(request:Request):
 d=await request.form(); message=None;error=None
 try:
  q=int(d.get("quantity",""))
  async with httpx.AsyncClient(trust_env=False) as c:
   r=await c.post(ORDERS+"/orders",json={"product_code":d.get("product_code",""),"quantity":q})
  if r.is_success: o=r.json();message=f"Comanda {o['id']} creada: {o['product']} × {o['quantity']}."
  else:error=r.json().get("detail","La petició ha estat rebutjada.")
 except ValueError:error="La quantitat ha de ser un enter positiu."
 except httpx.HTTPError:error="El servei de comandes no està disponible; no s'ha confirmat cap comanda."
 return await home_with_state(request,message,error)
async def home_with_state(request,message,error):
 async with httpx.AsyncClient(trust_env=False) as c:
  try:orders=(await c.get(ORDERS+"/orders")).json()
  except httpx.HTTPError:orders=[]
 return t.TemplateResponse(request,"index.html",{"request":request,"orders":orders,"message":message,"error":error})

@app.post("/api/orders", status_code=201)
async def api_create(request: Request):
    """Proxy del client: conserva el contracte HTTP JSON del servei de comandes."""
    try:
        payload = await request.json()
        async with httpx.AsyncClient(trust_env=False) as client:
            response = await client.post(ORDERS + "/orders", json=payload)
        return JSONResponse(response.json(), status_code=response.status_code)
    except httpx.HTTPError:
        return JSONResponse({"detail": "El servei de comandes no està disponible."}, status_code=503)

@app.get("/api/orders")
async def api_list():
    try:
        async with httpx.AsyncClient(trust_env=False) as client:
            response = await client.get(ORDERS + "/orders")
        return JSONResponse(response.json(), status_code=response.status_code)
    except httpx.HTTPError:
        return JSONResponse({"detail": "El servei de comandes no està disponible."}, status_code=503)

import os
import httpx
from uuid import uuid4
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field
app=FastAPI(title="Servei de comandes");orders=[]
CATALOG=os.getenv("CATALOG_SERVICE_URL","http://localhost:8002")
class Payload(BaseModel):product_code:str;quantity:int=Field(gt=0)
@app.get("/orders")
def all_orders():return orders
@app.post("/orders",status_code=201)
async def create(p:Payload):
 try:
  async with httpx.AsyncClient(timeout=3,trust_env=False) as c:r=await c.get(CATALOG+"/products/"+p.product_code)
 except httpx.HTTPError:return JSONResponse({"detail":"El servei de catàleg no està disponible; no s'ha creat la comanda."},status_code=503)
 if r.status_code==404:return JSONResponse({"detail":"El producte no existeix al catàleg."},status_code=404)
 if r.is_error:return JSONResponse({"detail":"No s'ha pogut validar el producte."},status_code=503)
 o={"id":str(uuid4())[:8],"product":p.product_code,"quantity":p.quantity};orders.append(o);return o

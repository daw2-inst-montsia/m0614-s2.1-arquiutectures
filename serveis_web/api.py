from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from shared.domain import DomainError,validate_order,new_order
router=APIRouter(); orders=[]
class Payload(BaseModel): product_code:str; quantity:int
@router.post("/orders",status_code=201)
def create(p:Payload):
    try:
        validate_order(p.product_code,p.quantity); o=new_order(p.product_code,p.quantity); orders.append(o); return o
    except DomainError as e:return JSONResponse({"detail":e.message},status_code=e.status_code)
@router.get("/orders")
def all_orders():return orders

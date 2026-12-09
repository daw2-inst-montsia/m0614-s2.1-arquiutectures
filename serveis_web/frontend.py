from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from shared.web import context,templates
from serveis_web.api import orders
router=APIRouter()
@router.get("/",response_class=HTMLResponse)
def home(request:Request):return templates.TemplateResponse(request,"web_client.html",context(request,orders,architecture="Serveis web"))

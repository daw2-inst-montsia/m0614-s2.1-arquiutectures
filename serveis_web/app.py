"""La interfície és client HTTP de l'API JSON de la mateixa aplicació."""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from shared.web import ROOT
from serveis_web.api import router as api_router
from serveis_web.frontend import router as web_router
app=FastAPI(title="Serveis web: client i API")
app.mount("/static",StaticFiles(directory=str(ROOT/"shared/static")),name="static")
app.include_router(api_router,prefix="/api")
app.include_router(web_router)

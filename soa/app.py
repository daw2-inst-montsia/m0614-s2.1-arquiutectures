from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from shared.web import ROOT
from soa.consumers import router
app=FastAPI(title="SOA: servei reutilitzable");app.mount("/static",StaticFiles(directory=str(ROOT/"shared/static")),name="static");app.include_router(router)

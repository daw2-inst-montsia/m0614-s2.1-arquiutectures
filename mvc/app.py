from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from shared.web import ROOT
from mvc.controller import router
app=FastAPI(title="MVC");app.mount("/static",StaticFiles(directory=str(ROOT/"shared/static")),name="static");app.include_router(router)

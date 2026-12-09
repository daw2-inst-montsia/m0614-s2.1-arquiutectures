from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from shared.web import ROOT, context, templates
from capes.presentation.routes import router
app=FastAPI(title="Arquitectura de capes")
app.mount("/static",StaticFiles(directory=str(ROOT/"shared/static")),name="static")
app.include_router(router)

"""Arrenca una variant des de l'arrel: python run.py monolitica"""
import sys
import uvicorn

APPS = {
    "monolitica": "monolitica.app:app", "capes": "capes.app:app",
    "serveis_web": "serveis_web.app:app", "serverless": "serverless.app:app",
    "soa": "soa.app:app", "eda": "eda.app:app", "mvc": "mvc.app:app",
}
if len(sys.argv) != 2 or sys.argv[1] not in APPS:
    print("Ús: python run.py " + "|".join(APPS))
    raise SystemExit(2)
uvicorn.run(APPS[sys.argv[1]], host="127.0.0.1", port=8000)

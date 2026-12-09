# M0614 · Arquitectures web

Repo demostratiu per seguir una mateixa acció —crear una comanda— amb diferents arquitectures.

> **Objectiu didàctic:** observar on es processen les dades, quins components intervenen i com es comuniquen. Els exemples són deliberadament petits; no són aplicacions preparades per a producció.

## Requisits

- Python 3.11 o superior
- pip
- Navegador web

## Preparació

Des de l'arrel del repo:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

A Windows, activa l'entorn amb `.venv\\Scripts\\activate`.

## Executar els exemples

En una terminal, des de l'arrel del repo:

```bash
uvicorn monolitica.main:app --reload --port 8001
uvicorn capes.main:app --reload --port 8002
uvicorn serveis_web.main:app --reload --port 8003
uvicorn mvc.main:app --reload --port 8004
uvicorn soa.main:app --reload --port 8005
uvicorn eda.main:app --reload --port 8006
uvicorn serverless.local_app:app --reload --port 8007
```

Executa **un exemple cada vegada** i obri al navegador l'adreça indicada per Uvicorn, per exemple http://127.0.0.1:8001. Per a veure la documentació automàtica de les APIs, visita `/docs`.

El microservei és l'exemple distribuït i s'executa amb Docker Compose:

```bash
docker compose -f microserveis/compose.yaml up --build
```

Després, obri http://127.0.0.1:8080. Atura'l amb `Ctrl+C` i elimina els contenidors amb:

```bash
docker compose -f microserveis/compose.yaml down
```

## Recorregut recomanat

1. Llig [el cas i les regles](docs/cas.md).
2. Segueix els [diagrames de flux](docs/fluxos.md).
3. Executa la variant monolítica i crea una comanda.
4. Repeteix l'acció en capes, serveis web i MVC; compara quins fitxers han participat.
5. Observa microserveis, serverless, SOA i EDA.
6. Completa o revisa la [comparació](docs/comparativa.md), indicant les hipòtesis que utilitzes.

## Exemples inclosos

- Monolítica
- De capes
- Serveis web (API HTTP)
- Microserveis (tres aplicacions separades en contenidors)
- Serverless (funció de domini i adaptador local)
- SOA (servei de comandes reutilitzable per més d'un client)
- EDA (publicació i consum d'un esdeveniment)
- MVC (patró d'organització interna)

Client-servidor s'explica com a model general en els diagrames. MVC es presenta com un patró que pot conviure amb altres arquitectures. Les implementacions serverless i EDA són simulacions didàctiques locals; no representen totes les característiques d'un proveïdor cloud ni d'un broker de missatges de producció.

## Estructura

```text
monolitica/       aplicació concentrada en un mòdul
capes/            presentació, negoci i accés a dades separats
serveis_web/      API HTTP consumida per una interfície web
microserveis/     client web, servei de comandes i servei d'estoc
serverless/       funció independent i adaptador local
soa/              servei de negoci reutilitzable
eda/              esdeveniment i consumidor
mvc/              vista, controlador i model
shared/           plantilla i estils compartits
docs/             cas, diagrames i comparació
```

## Referència

El plantejament pren com a referència el capítol [03-arquitecturas.md](https://github.com/joseluisgs/DespliegueAplicacionesWeb-03-2025-2026/blob/master/03-arquitecturas.md) de José Luis González Sánchez.

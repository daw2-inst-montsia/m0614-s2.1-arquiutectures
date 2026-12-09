# M0614 · Arquitectures web en un cas comú

Repositori didàctic per observar com canvia el recorregut d'una mateixa acció quan organitzem el programari de maneres diferents. Les aplicacions ja estan implementades: l'alumnat les executa, les explora i segueix el flux; no les ha de construir des de zero.

**Cas:** crear una comanda d'una `LLIBRETA` o un `BOLIGRAF`, indicant una quantitat positiva. No hi ha estoc, reserves ni pagaments. Cada variant manté les seues comandes només en memòria.

## Requisits

- Python 3.11 o posterior.
- Docker amb el plugin `docker compose` per a la variant de microserveis.
- Connexió a Internet només per instal·lar dependències Python o descarregar imatges base de Docker.

## Instal·lació de les variants ordinàries

Des de l'arrel del repositori:

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\\Scripts\\activate
python -m pip install -r requirements.txt
```

Arrenca **una variant cada vegada**; totes escolten al port 8000:

```bash
python run.py monolitica
python run.py capes
python run.py serveis_web
python run.py serverless
python run.py soa
python run.py eda
python run.py mvc
```

Obri <http://127.0.0.1:8000/>. Per aturar-la, prem `Ctrl+C`. La documentació interactiva de l'API és a <http://127.0.0.1:8000/docs>.

## Provar la creació i la consulta

La interfície de cada exemple permet crear una comanda i mostra les comandes del procés. Els endpoints HTTP comuns són:

```bash
# Creació correcta: HTTP 201
curl -i -X POST http://127.0.0.1:8000/api/orders \
  -H 'Content-Type: application/json' \
  -d '{"product_code":"LLIBRETA","quantity":2}'

# Producte desconegut: HTTP 404
curl -i -X POST http://127.0.0.1:8000/api/orders \
  -H 'Content-Type: application/json' \
  -d '{"product_code":"GOMA","quantity":1}'

# Quantitat no positiva: HTTP 422
curl -i -X POST http://127.0.0.1:8000/api/orders \
  -H 'Content-Type: application/json' \
  -d '{"product_code":"BOLIGRAF","quantity":0}'

# Consulta: HTTP 200; retorna una llista JSON
curl -i http://127.0.0.1:8000/api/orders
```

Una quantitat no entera o absent també és rebutjada amb HTTP 422. Els errors no creen comandes. En els formularis, els errors es mostren en la pàgina; els endpoints d'API retornen JSON amb `detail`. En `serveis_web`, el navegador envia la petició JSON a l'API i mostra la resposta.

Les comandes desapareixen quan es reinicia el procés que les guarda. En microserveis, la llista està al procés del servei de comandes; `docker compose down` elimina els contenidors i, amb ells, les dades en memòria.

## Executar microserveis

Des de l'arrel:

```bash
docker compose -f microserveis/docker-compose.yml up --build
```

Obri <http://127.0.0.1:8000/>. El client web usa el servei de comandes, que consulta el servei de catàleg per xarxa. Per provar la API directament:

```bash
curl -i -X POST http://127.0.0.1:8000/api/orders \
  -H 'Content-Type: application/json' \
  -d '{"product_code":"LLIBRETA","quantity":2}'
curl -i http://127.0.0.1:8000/api/orders
```

Atura i elimina els contenidors amb:

```bash
docker compose -f microserveis/docker-compose.yml down
```

El servei web és al port 8000; comandes i catàleg només són accessibles dins de la xarxa Compose als ports 8001 i 8002.

## Mapa del repositori

- `monolitica/`: ruta, negoci i dades junts.
- `capes/`: presentació, servei de negoci i repositori.
- `serveis_web/`: client navegador que consumeix una API JSON.
- `microserveis/`: client web, servei de comandes i servei de catàleg independents.
- `serverless/`: funció de domini cridada per un adaptador HTTP local.
- `soa/`: contracte de servei compartit per consumidor web i API.
- `eda/`: publicació i consum local síncron de `OrderCreated`.
- `mvc/`: model, vista i controlador com a organització interna.
- `shared/`: regles comunes i elements de presentació compartits.
- `docs/`: cas, diagrames i comparació guiada.

## Recórrer el projecte

1. Crea una comanda vàlida i observa la confirmació i la llista.
2. Prova producte desconegut i quantitat no vàlida; verifica que no s'afigen comandes.
3. Reinicia l'aplicació i observa que la memòria torna a estar buida.
4. Segueix en `docs/fluxos.md` els fitxers i components que participen.
5. Compara les quatre arquitectures de la taula principal a `docs/comparativa.md`; la resta de conceptes s'analitzen a banda.
6. Executa microserveis i identifica la petició de xarxa cap al catàleg.

## Límit de les simulacions

Serverless és una funció local amb adaptador HTTP; no il·lustra escalat, facturació ni persistència gestionada d'un proveïdor cloud. EDA usa un bus síncron en memòria, no un broker asíncron de producció. Els prototips no implementen alta disponibilitat ni persistència. La comparació és didàctica i depén de les hipòtesis indicades en `docs/comparativa.md`.

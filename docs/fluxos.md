# Diagrames i fitxers del flux

Tots els diagrames segueixen la mateixa acció: crear una comanda amb producte i quantitat; validar; guardar en memòria; respondre. En els fluxos d'API, els codis són 201 (creada), 404 (producte desconegut) i 422 (quantitat invàlida). Els formularis presenten missatges equivalents.

## Client-servidor (model general)

```mermaid
flowchart LR
  C["Navegador"] -->|"HTTP: producte i quantitat"| S["Servidor"]
  S --> V["Validar producte i quantitat"]
  V -->|"vàlid"| M["Registrar en memòria"]
  M --> R["Confirmació HTTP"]
  V -->|"invàlid"| E["Error HTTP / missatge"]
  R --> C
  E --> C
```

## Monolítica

```mermaid
flowchart LR
  C["Navegador / API"] --> A["monolitica/app.py: ruta"]
  A --> V["Validació i regla"]
  V --> D["Llista orders del procés"]
  D --> R["HTML o JSON"]
  R --> C
```

**Fitxer clau:** `monolitica/app.py` conté ruta, validació/coordinació i llista local.

## De capes

```mermaid
flowchart LR
  C["Navegador / API"] --> P["presentation/routes.py"]
  P --> B["business/service.py"]
  B --> D["data/repository.py"]
  D --> R["Resposta HTML / JSON"]
  R --> C
```

La capa de presentació no desa directament; delega en el servei de negoci, que valida i usa el repositori.

## Serveis web

```mermaid
flowchart LR
  C["Navegador"] -->|"fetch JSON"| A["FastAPI /api/orders"]
  A --> V["Validar producte i quantitat"]
  V --> D["Memòria de l'API"]
  D -->|"JSON"| C
```

**Fitxers clau:** `serveis_web/frontend.py` serveix el client; `shared/templates/web_client.html` envia JSON; `serveis_web/api.py` valida, crea i llista.

## Microserveis

```mermaid
flowchart LR
  C["Client web"] -->|"HTTP"| O["Servei de comandes"]
  O -->|"GET producte"| K["Servei de catàleg"]
  K -->|"200 / 404"| O
  O -->|"si producte vàlid i quantitat positiva"| D["Memòria de comandes"]
  D -->|"201 / error"| C
```

La comunicació client–comandes i comandes–catàleg és per xarxa dins de Compose. La llista d'ordres només existeix al procés de comandes. Si el catàleg no respon, no es crea la comanda i el servei de comandes retorna 503.

## Serverless local

```mermaid
flowchart LR
  C["Navegador / API"] --> H["serverless/app.py: adaptador HTTP"]
  H --> F["serverless/function.py: funció"]
  F --> V["Validar i crear"]
  V --> D["Memòria del procés local"]
  D --> H
  H --> C
```

És una funció Python cridada pel servidor web local. No hi ha plataforma cloud ni demostració d'escalat o facturació.

## SOA

```mermaid
flowchart LR
  W["Consumidor formulari web"] --> S["soa/service.py: contracte de negoci"]
  A["Consumidor API JSON"] --> S
  S --> V["Validar i crear"]
  V --> D["Memòria del servei"]
  D --> S
```

Els dos adaptadors criden el mateix servei de negoci; el contracte de servei és el punt de reutilització del prototip.

## EDA (bus síncron en memòria)

```mermaid
flowchart LR
  C["Navegador / API"] --> P["Productor: eda/service.py"]
  P --> V["Validar i crear"]
  V --> D["Memòria de comandes"]
  D --> E["Publicar OrderCreated"]
  E --> H["Consumidor d'auditoria"]
  H -->|"retorna abans de respondre"| P
  P --> C
```

El bus de `eda/event_bus.py` crida els consumidors directament. És síncron: el productor espera que s'execute el consumidor d'auditoria abans de respondre.

## MVC

```mermaid
flowchart LR
  C["Navegador / API"] --> K["mvc/controller.py"]
  K --> M["mvc/model.py: regla i memòria"]
  K --> V["shared/templates/order_form.html: vista"]
  V --> C
```

MVC organitza responsabilitats dins de l'aplicació; no implica que els components siguen processos o serveis independents.

# Fluxos de la mateixa acció

L'acció és sempre **crear una comanda**. Els diagrames mostren el camí principal; no tots els detalls interns.

## Client-servidor (model general)

```mermaid
sequenceDiagram
    actor U as Usuari
    participant N as Navegador
    participant S as Servidor
    participant D as Dades
    U->>N: Envia producte i quantitat
    N->>S: Petició HTTP
    S->>D: Valida i registra
    D-->>S: Resultat
    S-->>N: Resposta
    N-->>U: Mostra confirmació
```

## Monolítica

```mermaid
sequenceDiagram
    participant B as Navegador
    participant A as Aplicació única
    participant D as Dades en memòria
    B->>A: POST /orders
    A->>A: Valida i aplica la regla
    A->>D: Afegeix la comanda
    D-->>A: Comanda registrada
    A-->>B: HTML de confirmació
```

## De capes

```mermaid
sequenceDiagram
    participant B as Navegador
    participant P as Presentació / ruta
    participant N as Servei de negoci
    participant D as Repositori
    B->>P: POST /orders
    P->>N: create_order(product, quantity)
    N->>N: Valida la petició
    N->>D: save(order)
    D-->>N: order
    N-->>P: Resultat
    P-->>B: HTML de confirmació
```

## Serveis web

```mermaid
sequenceDiagram
    participant B as Navegador
    participant UI as Interfície
    participant API as API HTTP
    participant D as Dades
    B->>UI: Envia formulari
    UI->>API: POST /api/orders (JSON)
    API->>D: Registra la comanda
    D-->>API: Resultat
    API-->>UI: JSON
    UI-->>B: Mostra confirmació
```

## Microserveis

```mermaid
sequenceDiagram
    participant B as Navegador
    participant W as Web client
    participant O as Servei de comandes
    participant S as Servei d'estoc
    B->>W: Envia formulari
    W->>O: POST /orders
    O->>S: POST /reserve
    S-->>O: Reserva acceptada o rebutjada
    O-->>W: Resultat JSON
    W-->>B: Mostra resposta
```

## Serverless

```mermaid
sequenceDiagram
    participant B as Navegador
    participant A as Adaptador HTTP local
    participant F as Funció
    participant D as Estat en memòria didàctic
    B->>A: POST /orders
    A->>F: Invoca handler(event, context)
    F->>F: Valida
    F->>D: Afegeix comanda
    D-->>F: Resultat
    F-->>A: Resposta estructurada
    A-->>B: HTML de confirmació
```

## SOA

```mermaid
sequenceDiagram
    participant C as Client web o admin
    participant S as Servei de comandes
    participant D as Dades
    C->>S: POST /services/orders
    S->>S: Aplica la regla de negoci
    S->>D: Registra la comanda
    D-->>S: Resultat
    S-->>C: Resposta del servei
```

## EDA

La implementació local usa un bus síncron en memòria: el consumidor s'executa abans de retornar la resposta. Un broker real podria processar l'esdeveniment de manera asíncrona.

```mermaid
sequenceDiagram
    participant B as Navegador
    participant O as Servei de comandes
    participant E as Bus didàctic síncron
    participant S as Consumidor d'estoc
    B->>O: POST /orders
    O->>O: Registra comanda
    O->>E: Publica OrderCreated
    E->>S: Entrega esdeveniment
    S->>S: Actualitza estoc
    S-->>E: Processament acabat
    E-->>O: Retorna
    O-->>B: Comanda acceptada
```

## MVC

```mermaid
sequenceDiagram
    actor U as Usuari
    participant V as Vista Jinja
    participant C as Controlador / ruta
    participant M as Model
    U->>V: Envia formulari
    V->>C: POST /orders
    C->>M: create_order(...)
    M-->>C: Resultat
    C-->>V: Plantilla amb confirmació
    V-->>U: Mostra resultat
```

MVC és una separació interna del codi. La vista, el controlador i el model encara poden formar part d'un únic procés servidor.

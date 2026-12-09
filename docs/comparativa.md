# Comparació guiada

## Hipòtesis

La valoració considera aquest cas concret: aplicació petita, un equip, càrrega moderada, un desplegament local/didàctic i sense alta disponibilitat. Les categories són estimacions qualitatives, no garanties inherents a cada arquitectura. Els prototips no implementen escalat, tolerància a fallades ni operació de producció.

**Lectura de la escala:** per a complexitat, cost i temps, Baixa indica menys esforç/càrrega en les hipòtesis declarades; per escalabilitat, resiliència, manteniment i flexibilitat, Alta indica més capacitat potencial, condicionada per una implementació adequada. “Comunicació” descriu la complexitat del mecanisme necessari entre components, no la seua qualitat.

## Taula principal

| Criteri | Monolítica | De capes | Microserveis | Serverless |
|---|---|---|---|---|
| Complexitat inicial | Baixa: un únic procés | Mitjana: cal separar i coordinar capes | Alta: xarxa, serveis i Compose | Mitjana: funció més adaptador local |
| Escalabilitat | Baixa: habitualment s'escala l'aplicació sencera | Baixa–mitjana: les capes no són processos independents ací | Alta potencial: serveis es poden escalar separadament, però aquest prototip no ho implementa | Alta potencial segons plataforma i model d'execució; no provat localment |
| Resiliència | Baixa: un procés concentra el cas | Baixa: separació interna sense aïllament de fallades | Mitjana potencial: aïllament possible, però dependència de catàleg i cap gestió avançada de fallades | Mitjana potencial: depén de la plataforma, límits i dependències |
| Manteniment | Mitjà: senzill al principi, creix acoblat | Alt potencial: responsabilitats delimitades | Mitjà: límits clars però més peces i operació | Mitjà: funció petita, però cal entendre adaptador i entorn |
| Flexibilitat tecnològica | Baixa: aplicació i pila comunes | Baixa–mitjana: separació de codi sense desplegaments independents | Alta potencial: tecnologies diferents per servei, amb cost d'integració | Mitjana–alta segons runtime i serveis del proveïdor |
| Cost d'infraestructura | Baix: un procés | Baix: un procés | Mitjà–alt: diversos serveis en execució | Variable: pot ser baix en ús intermitent, depén de proveïdor i volum |
| Cost de desenvolupament i operació | Baix inicial; pot augmentar amb acoblament | Mitjà: disciplina de capes | Alt: desplegament, observabilitat i coordinació | Mitjà: menys infraestructura gestionada, amb dependència de plataforma |
| Temps de desplegament d'un canvi | Baix: desplegament unitari | Baix: continua sent una aplicació | Mitjà–alt: pot ser selectiu, però requereix pipeline i coordinació | Baix potencial per funció; subjecte a eines i límits de plataforma |
| Comunicació entre components | Baixa: crides internes | Baixa: crides internes entre capes | Alta: crides HTTP per xarxa | Baixa localment; en producció depén dels serveis gestionats |

## Com llegir-la

- Les qualificacions no mesuren el temps de resposta HTTP.
- Una arquitectura de capes separa responsabilitats però no crea per si sola processos escalables separadament.
- Microserveis poden permetre escalat i desplegament independents, però exigeixen operació distribuïda; el repositori només mostra una crida de xarxa entre comandes i catàleg.
- Serverless és una funció local, no una plataforma serverless: no es poden inferir facturació, escalat automàtic o resiliència real del codi d'exemple.
- “Cost” es divideix en infraestructura i esforç de desenvolupament/operació perquè poden evolucionar en sentits diferents.

## Altres conceptes del repositori

- **Client-servidor** és un model general de comunicació.
- **Serveis web** mostren una interfície HTTP/API; no són sinònim de microserveis.
- **SOA** posa l'accent didàctic en el contracte i la reutilització del servei de negoci. No hi ha una frontera universal que per si sola el distingisca de microserveis.
- **EDA** mostra un esdeveniment i consumidor, però el bus és una crida síncrona en memòria, no un broker asíncron.
- **MVC** és un patró d'organització interna i pot conviure amb altres formes d'arquitectura.

Aquests conceptes no es puntuen en la mateixa taula perquè no representen alternatives del mateix nivell.

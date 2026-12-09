# Especificacions per al repo demostratiu d'arquitectures web

## 1. Propòsit

Crear un repo didàctic per a M0614 que permeta seguir **la mateixa acció** en diferents organitzacions de programari i comparar-ne les conseqüències en un cas senzill.

El repo ha de quedar preparat per executar i explorar: inclourà el codi font, una interfície mínima, instruccions, diagrames de flux i una comparació guiada. L'alumnat no ha de construir les implementacions des de zero.

**Repo:** [daw2-inst-montsia/m0614-s2.1-arquiutectures](https://github.com/daw2-inst-montsia/m0614-s2.1-arquiutectures)

## 2. Decisions tècniques

- Llenguatge: **Python**.
- Framework web: **FastAPI**.
- Plantilles HTML: **Jinja2**.
- Interfície: HTML senzill i estils CSS mínims compartits. No cal Tailwind ni JavaScript, excepte quan siga necessari per mostrar el consum d'una API.
- Dades: **en memòria**, sense SQLite ni cap altra base de dades. Les dades es perden en reiniciar cada aplicació o procés. Aquesta és una simplificació deliberada del repo.
- Versió mínima: Python 3.11.
- Les variants ordinàries s'han d'executar des de l'arrel amb instruccions clares. La variant de microserveis s'ha d'executar amb Docker Compose.

## 3. Cas comú i comportament obligatori

### Cas

Una botiga molt simple permet crear una comanda seleccionant un producte i indicant-ne la quantitat.

Productes vàlids:

- `LLIBRETA`
- `BOLIGRAF`

### Regles comunes

Totes les variants han d'aplicar **les mateixes regles i el mateix resultat funcional**:

1. Rebre el codi del producte i la quantitat.
2. Comprovar que el producte existeix en el catàleg.
3. Comprovar que la quantitat és un enter positiu.
4. Si les dades són vàlides, crear una comanda amb identificador, producte i quantitat.
5. Mostrar o retornar la confirmació de la comanda.

No s'implementen ni es simulen existències, reserves d'estoc, pagaments, notificacions de negoci o altres funcionalitats. Així, la comparació se centra en l'arquitectura i no en regles diferents entre exemples.

Els canals de resposta poden variar segons l'exemple: les interfícies de formulari mostren HTML; les APIs retornen JSON. El resultat i els casos d'error han de ser equivalents. Cal documentar els codis HTTP utilitzats.

### Casos mínims a comprovar

- Producte vàlid i quantitat positiva: es crea una comanda.
- Producte desconegut: no es crea la comanda i s'informa de l'error.
- Quantitat zero o negativa: no es crea la comanda i s'informa de l'error.
- La llista de comandes es manté mentre viu el procés i es reinicia quan l'aplicació es reinicia.

## 4. Abast conceptual

El capítol de referència presenta conceptes de nivells diferents. El repo ha de conservar aquesta distinció en els títols, els diagrames i la comparació:

| Concepte | Tractament al repo |
|---|---|
| Client-servidor | Model general de referència; diagrama introductori, no una arquitectura alternativa equivalent a les següents. |
| Monolítica | Exemple executable. |
| De capes | Exemple executable amb presentació, negoci i accés a dades separats. |
| Serveis web | Exemple executable d'una interfície que consumeix una API HTTP. És un mecanisme/patró de comunicació; no s'ha de presentar com a sinònim de microserveis. |
| Microserveis | Exemple executable amb serveis independents i comunicació per xarxa. |
| Serverless | Exemple local de funció i adaptador HTTP; no es desplega en un proveïdor cloud. |
| SOA | Exemple didàctic d'un servei de negoci reutilitzable i el seu contracte/consumidors. Cal explicar què el diferencia del cas de microserveis sense afirmar que les fronteres són universals. |
| EDA | Exemple d'emissió i consum d'un esdeveniment. El bus local és una simulació, no un broker de producció. |
| MVC | Exemple executable del patró Model-Vista-Controlador, presentat com a organització interna que pot conviure amb altres arquitectures. |

No s'han de col·locar tots aquests conceptes en una única escala de “millor a pitjor”: no són alternatives del mateix nivell.

## 5. Requisits dels exemples

Cada exemple ha d'incloure:

- codi curt, llegible i comentat només on ajude a entendre el flux;
- ruta per veure la interfície o l'API;
- instruccions pròpies d'execució o una instrucció comuna inequívoca;
- identificació dels fitxers i components que participen en «Crear una comanda»;
- cap dependència de serveis externs, excepte Docker per a la variant de microserveis.

### Requisits particulars

- **Monolítica:** la ruta, les regles i l'accés a les dades conviuen en una aplicació compacta.
- **De capes:** la ruta/presentació crida un servei de negoci, que utilitza un repositori en memòria.
- **Serveis web:** el navegador envia una petició JSON a una API FastAPI i mostra la resposta.
- **Microserveis:** el client web i almenys dos serveis desplegables de manera separada. Per a mantenir les regles comunes, el servei de comandes pot consultar un servei de catàleg que comprova si el producte existeix. No s'ha d'afegir reserva d'estoc.
- **Serverless:** separar la funció de domini/adaptador del servidor HTTP local. Indicar que la funció local no demostra l'escalat, la facturació ni la persistència gestionada d'un proveïdor.
- **SOA:** mostrar un contracte de servei de negoci i més d'un tipus de consumidor o explicar clarament com es reutilitza. No basar la diferència només en el nom d'una ruta.
- **EDA:** publicar un esdeveniment `OrderCreated` després de crear la comanda i mostrar un consumidor senzill, per exemple un registre d'auditoria didàctic. El consumidor no ha d'alterar les regles ni l'èxit de la creació.
- **MVC:** separar les responsabilitats de vista, controlador i model. Explicar que MVC no implica per si mateix desplegament distribuït.

Si una simulació és síncrona en memòria, el diagrama ho ha de dir. No s'ha de dibuixar com a comunicació asíncrona real si el codi espera que el consumidor acabe abans de respondre.

## 6. Diagrames de flux

Incloure un diagrama visual per a cada exemple, tots sobre la mateixa acció. Cada diagrama ha de mostrar, segons pertoque:

1. navegador o client;
2. petició i dades enviades;
3. validació del producte i la quantitat;
4. components que processen la petició i com es comuniquen;
5. registre en memòria;
6. resultat i resposta a l'usuari;
7. en EDA, publicació i recepció de `OrderCreated`, indicant si el bus és síncron o asíncron.

Els diagrames han de coincidir amb el codi. Si canvia el comportament del codi, s'han d'actualitzar els diagrames i el cas.

## 7. Comparació

La taula quantitativa principal ha de comparar les quatre arquitectures que el capítol posa en la seua taula: **monolítica, de capes, microserveis i serverless**. MVC, serveis web, SOA i EDA es poden analitzar a banda, però no s'han de puntuar com si foren alternatives equivalents.

Criteris requerits:

- Complexitat inicial
- Escalabilitat
- Resiliència
- Manteniment
- Flexibilitat tecnològica
- Cost
- Temps de desplegament d'un canvi
- Comunicació entre components

Per evitar afirmacions absolutes:

- definir cada criteri en una llegenda;
- declarar les hipòtesis del cas (aplicació petita, un equip, càrrega moderada, sense alta disponibilitat);
- usar valors qualitatius com Baixa/Mitjana/Alta, sempre amb justificació;
- diferenciar cost d'infraestructura, desenvolupament i operació quan siga rellevant;
- entendre “temps de desplegament” com el procés de publicar un canvi, no com el temps de resposta HTTP;
- marcar com a estimacions els criteris que depenen de la plataforma, la configuració o l'experiència de l'equip;
- no atribuir a serverless o microserveis capacitats que el prototip local no implementa.

## 8. Estructura orientativa

```text
README.md
requirements.txt
.gitignore
docs/
  cas.md
  fluxos.md
  comparativa.md
  especificacions-repo.md
shared/
  templates/
  static/
monolitica/
capes/
serveis_web/
microserveis/
serverless/
soa/
eda/
mvc/
```

El README ha d'explicar l'objectiu, els requisits, la instal·lació, com executar cada variant, els ports, com provar la creació vàlida i com netejar els contenidors.

## 9. Validació d'acceptació

Abans de considerar el repo complet:

- instal·lar les dependències seguint només el README;
- comprovar que tots els mòduls Python es poden importar i compilar;
- obrir la interfície de cada exemple;
- executar els casos vàlid i invàlids de l'apartat 3;
- comprovar que els diagrames i les instruccions corresponen al codi;
- validar el fitxer Compose amb `docker compose config`;
- construir i iniciar els microserveis amb `docker compose up --build`;
- comprovar una comanda vàlida i una petició invàlida/rebutjada;
- aturar i eliminar els contenidors amb `docker compose down`.

Si Docker no està disponible durant la validació, s'ha de dir explícitament: revisar el YAML no equival a haver construït i executat el Compose.

## 10. Referència i atribució

El capítol de referència és [03-arquitecturas.md](https://github.com/joseluisgs/DespliegueAplicacionesWeb-03-2025-2026/blob/master/03-arquitecturas.md), de José Luis González Sánchez. El repo d'origen indica llicència **CC BY-NC-SA 4.0**. Cal mantindre l'atribució i revisar les condicions de la llicència abans de redistribuir adaptacions del seu contingut.

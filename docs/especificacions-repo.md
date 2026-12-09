# Especificacions per al repo demostratiu d'arquitectures web

## 1. Propòsit

Crear un repositori didàctic per a M0614 que permeta seguir **la mateixa acció** en diferents formes d'organitzar el programari i comparar-ne les conseqüències en un cas senzill.

El repositori ha de quedar preparat per executar i explorar: inclourà el codi font, una interfície mínima, instruccions, diagrames de flux i una comparació guiada. L'alumnat no ha de construir les implementacions des de zero.

**Repo:** [daw2-inst-montsia/m0614-s2.1-arquiutectures](https://github.com/daw2-inst-montsia/m0614-s2.1-arquiutectures)

## 2. Decisions tècniques i d'execució

- Llenguatge: **Python**.
- Framework web: **FastAPI**.
- Plantilles HTML: **Jinja2**.
- Interfície: HTML senzill i estils CSS mínims compartits. No cal Tailwind ni JavaScript, excepte quan siga necessari per mostrar el consum d'una API.
- Dades: **en memòria**, sense SQLite ni cap altra base de dades. Les dades es perden en reiniciar el procés que les conté. Aquesta és una simplificació deliberada del repositori.
- Versió mínima: Python 3.11.
- En aquest document, **variant ordinària** vol dir qualsevol exemple excepte el de microserveis. Cada variant ordinària s'executa com un procés independent, des de l'arrel del repositori, amb les dependències instal·lades una sola vegada segons el README. No s'han d'executar simultàniament si comparteixen port; el README ha d'indicar com triar la variant i quin port utilitza.
- La variant de microserveis s'executa amb Docker Compose. Les dades de cada servei són locals al seu procés i no persisteixen en reiniciar el contenidor.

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
6. Permetre consultar les comandes creades durant la vida del procés que les emmagatzema.

No s'implementen ni se simulen existències, reserves d'estoc, pagaments, notificacions de negoci o altres funcionalitats. Així, la comparació se centra en l'arquitectura i no en regles diferents entre exemples.

### Resultats, errors i codis HTTP

- Una creació correcta retorna **HTTP 201** en els endpoints HTTP i inclou l'identificador, el producte i la quantitat. En formularis HTML, es mostra una confirmació equivalent amb aquestes dades.
- Un producte no existent retorna **HTTP 404** en els endpoints HTTP. En HTML, es mostra un missatge equivalent i no es crea cap comanda.
- Una quantitat absent, no entera, igual a zero o negativa retorna **HTTP 422** en els endpoints HTTP. En HTML, es mostra un missatge equivalent i no es crea cap comanda.
- El cos d'error JSON ha d'identificar el problema amb un camp `detail` llegible. Els formularis HTML han de mostrar un missatge llegible equivalent.
- La consulta de comandes retorna **HTTP 200** i una llista JSON; la pàgina HTML corresponent mostra la mateixa llista. Si encara no hi ha comandes, la resposta és una llista buida o un estat buit explícit.
- No cal que les pàgines HTML retornen els mateixos codis d'error que l'API en el navegador; sí que han d'informar de l'error sense presentar una comanda com a creada. Els codis anteriors són obligatoris per als endpoints HTTP d'API.

### Casos mínims a comprovar

- Producte vàlid i quantitat positiva: es crea una comanda i es pot consultar.
- Producte desconegut: no es crea la comanda i s'informa de l'error.
- Quantitat zero o negativa: no es crea la comanda i s'informa de l'error.
- Quantitat absent o no entera: no es crea la comanda i s'informa de l'error.
- La llista de comandes es manté mentre viu el procés que la guarda i queda buida quan aquest procés es reinicia.

## 4. Abast conceptual

El capítol de referència presenta conceptes de nivells diferents. El repositori ha de conservar aquesta distinció en els títols, els diagrames i la comparació:

| Concepte | Tractament al repositori |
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
- almenys una ruta de navegador per veure i provar la creació de comandes i consultar-ne la llista; en exemples centrats en API, la pàgina pot ser un client HTML senzill de l'API;
- documentació de les rutes HTTP i dels codis de resposta, inclosa la ruta per consultar comandes;
- instruccions pròpies d'execució o una instrucció comuna inequívoca al README;
- identificació dels fitxers i components que participen en «Crear una comanda»;
- cap dependència de serveis externs, excepte Docker per a la variant de microserveis.

### Requisits particulars

- **Monolítica:** la ruta, les regles i l'accés a les dades conviuen en una aplicació compacta.
- **De capes:** la ruta/presentació crida un servei de negoci, que utilitza un repositori en memòria.
- **Serveis web:** el navegador envia una petició JSON a una API FastAPI i mostra la resposta. El codi del client ha de fer visible que envia JSON i llegeix la resposta de l'API.
- **Microserveis:** Compose ha d'arrencar tres serveis desplegables separadament: client web, servei de comandes i servei de catàleg. El client web envia la petició al servei de comandes; aquest valida la quantitat, consulta per xarxa el servei de catàleg per validar el producte i, si tot és correcte, registra la comanda en la seua memòria. El servei de catàleg només manté el catàleg fix dels dos productes. No s'afegeix reserva d'estoc. Si un servei necessari no està disponible, no s'ha de crear cap comanda i cal informar de l'error de manera comprensible.
- **Serverless:** separar la funció de domini/adaptador del servidor HTTP local. Indicar que la funció local no demostra l'escalat, la facturació ni la persistència gestionada d'un proveïdor.
- **SOA:** mostrar un contracte de servei de negoci reutilitzable per **dos consumidors diferenciats**, per exemple un formulari web i un client API. Tots dos han de cridar el mateix servei/contracte; no compta com a reutilització canviar només el nom d'una ruta. Explicar que aquest exemple il·lustra reutilització i contracte, sense presentar una frontera única com a definició universal de SOA.
- **EDA:** publicar un esdeveniment `OrderCreated` després de crear la comanda i mostrar un consumidor senzill, per exemple un registre d'auditoria didàctic. El consumidor no ha d'alterar les regles ni l'èxit de la creació. En aquesta implementació local, la publicació i el consum són **síncrons en memòria**: el productor espera que el consumidor acabe abans de respondre. Cal dir-ho en la interfície o documentació i al diagrama; no s'ha de descriure com a comunicació asíncrona.
- **MVC:** separar les responsabilitats de vista, controlador i model. Explicar que MVC no implica per si mateix desplegament distribuït.

## 6. Diagrames de flux

Incloure un diagrama visual per a cada exemple, tots sobre la mateixa acció. Cada diagrama ha de mostrar, segons pertoque:

1. navegador o client;
2. petició i dades enviades;
3. validació del producte i la quantitat;
4. components que processen la petició i com es comuniquen;
5. registre en memòria i quin procés el manté;
6. resultat i resposta a l'usuari;
7. en EDA, publicació i recepció de `OrderCreated`, indicant que el bus és una simulació síncrona en memòria.

Els diagrames han de coincidir amb el codi. Si canvia el comportament del codi, s'han d'actualitzar els diagrames i la documentació del cas. No s'ha de dibuixar com a comunicació per xarxa una crida que és una crida interna, ni com a asíncrona una crida síncrona.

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

- definir cada criteri en una llegenda amb el significat de **Baixa/Mitjana/Alta**;
- declarar les hipòtesis del cas: aplicació petita, un equip, càrrega moderada, sense alta disponibilitat;
- indicar que l'escala descriu l'esforç o capacitat relativa en aquest cas didàctic, no una propietat garantida de qualsevol sistema amb aquella arquitectura;
- justificar cada valor de la taula amb una frase breu o una nota vinculada a la cel·la;
- diferenciar cost d'infraestructura, desenvolupament i operació quan siga rellevant. No resumir-los en una sola qualificació si apunten en direccions diferents;
- entendre “temps de desplegament” com el procés de publicar un canvi, no com el temps de resposta HTTP;
- marcar explícitament com a estimacions els criteris que depenen de la plataforma, la configuració o l'experiència de l'equip;
- no atribuir a serverless o microserveis capacitats que el prototip local no implementa. La comparació tracta propietats potencials de l'enfocament sota les hipòtesis declarades; el codi local només les il·lustra parcialment.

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

L'estructura és orientativa, però tots els exemples i documents requerits han d'estar presents. El README ha d'explicar l'objectiu, els requisits, la instal·lació, com executar cada variant, els ports, les rutes de creació i consulta, com provar els casos vàlids i invàlids i com netejar els contenidors.

## 9. Validació d'acceptació

Abans de considerar el repositori complet:

- instal·lar les dependències seguint només el README;
- comprovar que tots els mòduls Python es poden importar i compilar;
- obrir la interfície de cada exemple i provar la creació i la consulta de comandes; en els exemples centrats en API, provar també l'API documentada;
- executar els casos vàlids i invàlids de l'apartat 3 i comprovar que els errors no creen comandes;
- reiniciar el procés que guarda les dades i comprovar que la llista queda buida;
- comprovar que els diagrames i les instruccions corresponen al codi;
- validar el fitxer Compose amb `docker compose config`;
- construir i iniciar els microserveis amb `docker compose up --build`;
- comprovar una comanda vàlida, les validacions invàlides i el comportament si no està disponible el servei de catàleg;
- aturar i eliminar els contenidors amb `docker compose down`.

Si Docker no està disponible durant la validació, s'ha de dir explícitament: revisar el YAML no equival a haver construït i executat el Compose. No s'ha de marcar l'acceptació dels microserveis com a completada en aquest cas.

## 10. Referència i atribució

El capítol de referència és [03-arquitecturas.md](https://github.com/joseluisgs/DespliegueAplicacionesWeb-03-2025-2026/blob/master/03-arquitecturas.md), de José Luis González Sánchez. El repositori d'origen indica llicència **CC BY-NC-SA 4.0**. Cal mantindre l'atribució i revisar les condicions de la llicència abans de redistribuir adaptacions del seu contingut.

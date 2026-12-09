# Cas comú: crear una comanda

Una botiga accepta comandes de dos productes: `LLIBRETA` i `BOLIGRAF`. L'usuari indica el codi i una quantitat entera positiva. Si les dades són correctes, l'aplicació crea un identificador i registra `{id, product, quantity}` en memòria.

## Regles i respostes

| Situació | Comportament | HTTP API |
|---|---|---:|
| Producte existent i quantitat positiva | Crea i retorna la comanda | 201 |
| Producte desconegut | Error; no crea comanda | 404 |
| Quantitat absent, no entera, zero o negativa | Error; no crea comanda | 422 |
| Consulta de comandes | Retorna les comandes del procés | 200 |

Els endpoints d'API usen JSON i el camp `detail` en els errors. Els formularis HTML mostren un missatge equivalent. La consulta és `GET /api/orders`; la creació per API és `POST /api/orders`. Les dades són només en memòria i s'esborren quan es reinicia el procés que les guarda.

## Fora d'abast

No hi ha existències, reserva d'estoc, pagaments, enviament, notificacions ni persistència en base de dades. El servei de catàleg dels microserveis només respon si el codi existeix; no gestiona unitats disponibles.

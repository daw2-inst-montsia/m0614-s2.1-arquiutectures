# Cas: crear una comanda

## Situació

Una botiga senzilla ven dos productes: **Llibreta** i **Bolígraf**. L'usuari indica el producte i la quantitat i prem «Crear comanda».

Totes les variants parteixen de la mateixa acció:

1. Rebre el producte i la quantitat.
2. Comprovar que el producte existeix i que la quantitat és positiva.
3. Registrar la comanda.
4. Confirmar el resultat a l'usuari.

En les variants distribuïdes, el servei d'estoc també comprova i descompta unitats. En la resta, l'exemple se centra en el registre i la resposta.

## Dades inicials

- LLIBRETA: 20 unitats
- BOLIGRAF: 30 unitats
- Cada execució comença amb dades en memòria, llevat que el codi indique una base SQLite.

## Hipòtesis per a la comparació

- Aplicació petita, un equip de desenvolupament i càrrega moderada.
- No hi ha requisit real d'alta disponibilitat.
- Compararem la complexitat i el comportament del codi demostratiu, no una plataforma empresarial completa.
- No es desplega serverless en un proveïdor ni es configura un broker EDA real.
- Cost i temps de desplegament són estimacions qualitatives, dependents de la infraestructura i l'experiència de l'equip.

## Què observar

En cada arquitectura, localitza:

- qui rep la petició;
- on s'apliquen les regles;
- on es guarden o s'actualitzen les dades;
- com es comuniquen els components;
- quin resultat rep el navegador.

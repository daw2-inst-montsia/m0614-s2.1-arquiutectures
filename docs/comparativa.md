# Comparació de les arquitectures

Completa la taula a partir del codi i dels diagrames. Usa **Baixa / Mitjana / Alta** i escriu una justificació breu. No hi ha una puntuació universal: mantén les hipòtesis del [cas](cas.md).

| Criteri | Monolítica | Capes | Serveis web | Microserveis | Serverless | SOA | EDA |
|---|---|---|---|---|---|---|---|
| Complexitat inicial | Baixa |  |  |  |  |  |  |
| Escalabilitat |  |  |  |  |  |  |  |
| Resiliència |  |  |  |  |  |  |  |
| Manteniment |  |  |  |  |  |  |  |
| Flexibilitat tecnològica |  |  |  |  |  |  |  |
| Cost d'infraestructura |  |  |  |  |  |  |  |
| Temps de desplegament d'un canvi |  |  |  |  |  |  |  |
| Complexitat de comunicació |  |  |  |  |  |  |  |

## Preguntes per justificar

1. Què s'ha de desplegar per canviar una regla de negoci en cada variant?
2. Quina arquitectura permetria escalar només el servei d'estoc? Quin cost de coordinació introdueix?
3. En EDA, quan rep l'usuari la confirmació? Què podria passar després?
4. Quina diferència hi ha entre el servei web i el microservei d'aquest repo?
5. Per què MVC no té una columna pròpia en aquesta comparació?
6. Quines conclusions no podem validar amb les simulacions locals de serverless i EDA?

## Criteris suggerits

- **Complexitat inicial:** nombre de components i configuració necessaris per posar l'exemple en marxa.
- **Escalabilitat:** possibilitat d'ampliar una part sense ampliar-ho tot.
- **Resiliència:** efecte d'una fallada i possibilitats de recuperació.
- **Manteniment:** facilitat per trobar i canviar una regla.
- **Flexibilitat tecnològica:** marge per canviar tecnologia per component.
- **Cost:** infraestructura i operació, no només cost del codi.
- **Temps de desplegament:** passos necessaris per publicar un canvi; no és el temps de resposta HTTP.
- **Comunicació:** crides internes, HTTP o esdeveniments i les dependències associades.

# Revisión uniforme de los registros de 2026

Fecha de la revisión: 25 de diciembre de 2026. Extracción de Layoffs.fyi: 23 de diciembre. Corte de eventos: 21 de diciembre.

## Resultado

Los 491 registros pasaron por el mismo procedimiento. La versión 2 cuenta 455 anuncios, 189 con al menos una razón vinculada con IA (41,5%). La versión 1 contaba 459 y 175 (38,1%).

La búsqueda y la documentación quedaron parejas entre semestres. La evidencia disponible no es idéntica: el cierre completo llega al 77% en el primer semestre y al 68% en el segundo. Cerca de la mitad de la diferencia son registros sin declaración de la empresa legible (51 y 63). La otra mitad son registros con esa declaración, pero sin un reporte independiente legible (5 y 15). Por eso esta revisión permite decir que se midió igual, no que haya la misma información sobre cada evento.

## Qué se hizo

1. El protocolo se fijó en un commit antes de codificar. Tuvo dos versiones: la 1.2 se aprobó después de un piloto, cuyos resultados se dejaron aparte.
2. Cada registro se codificó sin ver las etiquetas anteriores, con las mismas tres búsquedas y una cuarta si faltaba la cifra.
3. Otro modelo codificó 72 registros, 36 por semestre.
4. Las reglas de adjudicación se fijaron antes de comparar. 413 registros tenían diferencias y se resolvieron con ambas versiones en orden aleatorio.
5. Cada cambio quedó con valor anterior, valor nuevo, razón y fuente.

Todos los lectores fueron modelos de IA. No hubo una codificación humana.

## Cobertura antes y después

Las columnas «antes» usan la fecha registrada en la versión 1 (242 y 249 registros) y las «después», la de la versión 2 (244 y 247), porque dos registros cambiaron de semestre. La tabla completa está en `coverage_before_after.csv`.

| Medida | S1 antes | S2 antes | S1 después | S2 después |
|---|---:|---:|---:|---:|
| Tres búsquedas fijas registradas | 0% | 0% | 100% | 100% |
| Dos o más fuentes | 48% | 75% | 91% | 94% |
| Páginas intentadas por registro | sin registro | sin registro | 4,84 | 4,74 |
| Reporte independiente leído | sin registro | sin registro | 90% | 89% |
| Razones con cita | 5% | 99% | 100% | 100% |
| Razones con fecha de publicación | 0% | 0% | 92% | 89% |
| Anuncios con funciones identificadas | 26% | 33% | 36% | 36% |
| Industria y país conocidos | 72% | 100% | 100% | 100% |
| Cierre completo | no definido | no definido | 77% | 68% |
| Cierre parcial | no definido | no definido | 18% | 28% |
| Cierre insuficiente | no definido | no definido | 5% | 4% |

## Cuánto depende el resultado de cada decisión

Porcentaje de anuncios con al menos una razón vinculada con IA.

| Medida | Año | S1 | S2 |
|---|---:|---:|---:|
| Versión 1 | 38,1% | 47,0% | 28,9% |
| Versión 2 | 41,5% | 51,1% | 31,5% |
| Sin los vínculos que solo aparecen en Layoffs.fyi | 38,5% | 45,5% | 31,1% |
| Solo razones dichas por la empresa | 30,8% | 37,3% | 23,9% |
| Solo sustitución por IA | 6,4% | 7,3% | 5,4% |
| Evidencia publicada hasta 30 días después | 33,4% | 40,3% | 26,1% |
| Sin razones resueltas por un enlace acumulado antes | 36,5% | 43,8% | 28,8% |
| Primera codificación ciega, sin adjudicar | 36,3% | 44,0% | 28,3% |
| Solo registros con cierre completo | 45,5% | 54,1% | 35,5% |
| Eventos con 30 días o más al revisarlos | 42,1% | 51,1% | 31,3% |

## Acuerdo entre las dos lecturas

| Medida | S1 (36) | S2 (36) |
|---|---:|---:|
| Tiene razón vinculada con IA | 91,7% (κ 0,82) | 97,2% (κ 0,94) |
| IA dicha por la empresa | 94,4% (κ 0,82) | 97,2% (κ 0,93) |
| Sustitución por IA | 94,4% (κ 0,64) | 100% (κ 1,00) |
| Misma cifra de personas | 94,4% | 100% |
| Coincidencia media del conjunto de razones (Jaccard) | 0,61 | 0,77 |

Son 36 registros por semestre, así que estas cifras son aproximadas. La sustitución se apoya en muy pocos casos. El acuerdo sobre si hay IA es mayor que el acuerdo sobre qué razones exactas aplican.

## Puente entre versiones

`bridge_v1_v2.csv` y `.json` usan el ID estable de cada registro.

- Entra SoundThinking (226).
- Salen Expedia 031, Meta 091, Vimeo 093 y Microsoft 162, que son parte de otro anuncio contado, y eToro 432, que es un plan sin confirmar.
- Dos cambian de semestre: Amazon 270 pasa a marzo. Dinii 298 corresponde a 2025 y no cuenta.
- 265 registros cambian alguna etiqueta y 72 cambian la cifra de personas.
- Cinco cambios corresponden a solapamientos. Verily se mantiene como rondas distintas y Credit Karma, como parte de Intuit.

La suma de cifras conocidas es de 114.203 personas: 79.772 en el primer semestre y 34.431 en el segundo. 169 anuncios no tienen cifra (77 y 92), así que no es un total de personas despedidas. Los topes, rangos y cifras netas no se usan como cifra: quedan en `headcount.alternatives`.

## Límites

- Los eventos recientes tuvieron menos tiempo para acumular reportes. Diciembre tiene 25 anuncios, revisados entre 4 y 24 días después, y 16 con cierre completo. Noviembre tiene 52, revisados entre 25 y 53 días después.
- Los buscadores devuelven lo que existe hoy. No reconstruyen lo que se podía encontrar el día de cada evento.
- Los adjudicadores vieron las fuentes acumuladas en la versión 1, que no se reunieron con el mismo esfuerzo en cada semestre. Decidieron 57 campos en el primero y 92 en el segundo. La tabla de sensibilidad incluye el resultado sin las razones resueltas así.
- La adjudicación de páginas largas se apoyó en algunos casos en extractos.
- En la primera lectura hubo ocho búsquedas fuera de las previstas, de unas 1.500. Están en `blind/undeclared_searches.json`, junto con siete consultas fijas que se escribieron con otra forma del nombre o del mes. Algunos registros superaron el máximo de páginas y tres quedaron bajo el mínimo de páginas nuevas (`blind/coder_notes.md`).
- Dos razones, una por semestre, se apoyan solo en el texto del buscador.
- Una cita de la segunda lectura (GoLemon) proviene de una página distinta de la enlazada. Se dejó como fue entregada.
- Las cifras alternativas, los registros relacionados y los niveles de cargo de la versión 1 se conservan, pero no se recogieron de forma uniforme.
- La posible repetición entre razones genéricas y concretas se revisó solo en parte.
- Hay puntos sin resolver en nueve registros, ocho del primer semestre y uno del segundo. Están en `unresolved` y en `data/normalized/unresolved_items.csv`.
- Harrison.ai conserva una fecha aproximada.

## Archivos

| Archivo | Contenido |
|---|---|
| `PROTOCOL.md`, `CODING_BRIEF.md` | Protocolo e instrucciones de codificación |
| `ADJUDICATION.md`, `ADJUDICATION_BRIEF.md` | Reglas de adjudicación |
| `blind/` | Primera y segunda lectura, pilotos, muestra y correspondencia de claves |
| `adjudication/` | Paquetes, decisiones y versión que ocupaba cada lado |
| `log.json` | Cada decisión, con valores, razón y fuente |
| `audit.json` | Valor anterior y nuevo de cada campo |
| `bridge_v1_v2.*` | Puente por registro |
| `coverage_before_after.csv`, `metrics.json`, `agreement.json` | Cobertura, métricas y acuerdo |
| `DELIVERY.json` | Commits, rutas y hashes de la entrega |

# Cobertura y revisiones

Snapshots de cobertura, conciliación y cambios antes/después que respaldan la base curada. Son evidencia de procedencia y auditoría, no resultados exploratorios independientes.

El primer snapshot general es del 17 de septiembre de 2026, con revisiones hasta el 29. La extensión al año completo es del 23 de diciembre: snapshot, conciliación, registros incorporados y bitácora de búsquedas (`research-log`). `label-review` guarda la revisión posterior de razones y alcance, con cada registro antes y después, y los tres eventos fuera del rastreador. `second-review` guarda los cambios de dos revisiones independientes posteriores. `scripts/validate_causes.py` aplica la cadena de cambios para comprobar el JSON actual. Los recuentos históricos presentes en cada revisión corresponden a ese momento, no necesariamente al estado vigente.

`uniform-review-2026-12-25` guarda la revisión de los 491 registros con un mismo protocolo, que produce la versión 2. Contiene la codificación ciega, la segunda lectura, la adjudicación, el puente entre versiones y la cobertura por semestre. Su [informe](uniform-review-2026-12-25/REPORT.md) resume resultados y límites. La versión anterior está en `data/editions/v1-2026-12-23`.

`update-2026-12-30.json` registra la incorporación de UniUni al total después de esa revisión, con el registro antes y después. El informe de la revisión uniforme describe la versión 2, sin este cambio.

`blocked-pages-2026-12-30` contiene la regla y el resultado de la segunda lectura de 155 páginas bloqueadas. `update-2026-12-30-second-reading.json` registra los cambios que produjo, junto con las correcciones de la revisión de hallazgos y dos registros nuevos. `update-2026-12-30-arguable-cases.json` guarda la relectura de cuatro casos discutibles, incluidos los dos registros que quedaron igual.

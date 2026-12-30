# Despidos tecnológicos de 2026

Datos curados y análisis exploratorio de **457 anuncios de despidos de 2026**, con cobertura hasta el 21 de diciembre, recopilados a partir de Layoffs.fyi y ampliados con fuentes empresariales y periodísticas. Se clasifican explicaciones atribuidas, no causas demostradas ni puestos sustituidos por IA.

## Por dónde empezar

| Etapa | Qué contiene | Archivo |
|---|---|---|
| Datos curados | 491 registros con fuentes, clasificaciones y decisiones de revisión | [2026-categorized.json](2026-categorized.json) |
| Datos para analizar | Vistas del año completo (457 anuncios), en CSV y SQLite | [data/normalized](data/normalized/README.md) |
| Versión anterior | Copia sin cambios de la versión 1, con las etiquetas de la edición enero-junio publicada | [data/editions/v1-2026-12-23](data/editions/v1-2026-12-23) |
| Versión 2 | Copia de la base tal como quedó en la revisión uniforme, sin actualizaciones posteriores | [data/editions/v2-2026-12-25](data/editions/v2-2026-12-25) |
| Revisión uniforme | Protocolo, codificación ciega, adjudicación, puente entre versiones, cobertura y métricas | [REPORT.md](coverage/uniform-review-2026-12-25/REPORT.md) |
| Insumos complementarios | Historiales de plantilla, clasificación de industrias, snapshot del tracker y taxonomías | [research](research/README.md) |
| Año completo | Anuncios, razones, vínculos con IA y calidad de la evidencia en 2026 | [despidos_2026.ipynb](notebooks/despidos_2026.ipynb) |
| Exploración enero-junio | Recuentos, razones, evidencia, cobertura, crecimiento y comparación con el tracker | [explorar_despidos.ipynb](notebooks/explorar_despidos.ipynb) |
| Comparaciones exploratorias | Cruces por razones, funciones, plantilla e industria; incluye resultados que no justifican un hallazgo | [exploracion_hallazgos.ipynb](notebooks/exploracion_hallazgos.ipynb) |
| Resultados para leer | Copias HTML ejecutadas de los tres notebooks | [Año completo](notebooks/despidos_2026.html) · [Enero-junio](notebooks/explorar_despidos.html) · [Comparaciones](notebooks/exploracion_hallazgos.html) |

**Los resultados publicados en este repositorio son los notebooks ejecutados y sus HTML.** Los artículos, PDF, diseños y gráficos editoriales se mantienen fuera de Git. No hay un sitio `report/` que deba consultarse para entender o ejecutar el análisis.

## Alcance

**Año completo.** De 493 registros se cuentan 457 anuncios: **188 con al menos una razón vinculada con IA, 247 solo con otras razones y 22 sin explicación clasificable**. Diez de los 188 vínculos con IA aparecen solo en Layoffs.fyi (`tracker_only`). Los otros 36 registros se conservan con su motivo de exclusión. Cobertura: Layoffs.fyi, consultado el 23 de diciembre, con eventos hasta el 21. Diciembre está incompleto.

El 25 de diciembre se revisaron los 491 registros con el mismo procedimiento, sin mostrar las etiquetas anteriores. Esa revisión, la versión 2, dejó 455 anuncios y 189 con IA. La versión 1 contaba 459 y 175. [Qué cambió y por qué](coverage/uniform-review-2026-12-25/REPORT.md).

El 30 de diciembre se incorporó UniUni, que estaba excluida porque sus despidos no estaban confirmados. El administrador judicial los fecha el 24 de diciembre, después del corte general. Layoffs.fyi mantenía los mismos eventos de 2026 que el día 23. [Registro del cambio](coverage/update-2026-12-30.json).

Ese mismo día se intentó leer por segunda vez las páginas que habían quedado bloqueadas en registros sin cierre completo, con la misma regla para los dos semestres, y se corrigieron errores detectados al revisar los hallazgos. [Regla y resultados](coverage/blocked-pages-2026-12-30/AMENDMENT.md) · [Registro de los cambios](coverage/update-2026-12-30-second-reading.json). Después se releyeron cuatro casos discutibles, lo que cambió la atribución en dos registros y una cita en otro, sin mover los totales. [Detalle](coverage/update-2026-12-30-arguable-cases.json).

**Edición enero-junio.** Conserva sus 228 anuncios: **108 con razones vinculadas con IA, 98 solo con otras razones y 22 sin explicación clasificable**. Su cobertura se concilió el 17 de septiembre y su evidencia se revisó hasta el 29. Estas cifras se reproducen con la copia de la versión 1, que usan los dos notebooks de enero-junio. Las tablas actuales marcan esos 228 registros con `in_report`, pero con las etiquetas nuevas.

Las razones pueden solaparse. Ejecutar el código no actualiza las fuentes externas.

- [Método y límites](methodology.md) · [Esquema y categorías](schema.md).
- [Diferencias frente a Layoffs.fyi y su justificación](research/ai-tracker-comparison/README.md).
- [Cadena de auditoría](data/audit/README.md): se conserva para validar cómo se llegó a las clasificaciones actuales; no es otro análisis vigente.

## Reproducir

```sh
python3 -m pip install -r notebooks/requirements.txt
python3 scripts/validate_causes.py
python3 scripts/build_normalized.py
python3 scripts/build_notebooks.py
```

El último comando ejecuta los tres notebooks en una carpeta temporal que contiene únicamente los insumos necesarios y actualiza sus resultados y HTML. No requiere `report/`, credenciales ni acceso a fuentes externas. Detalles en [notebooks/README.md](notebooks/README.md).

El JSON es la fuente de verdad. Su [CSV de compatibilidad](2026-categorized.csv) conserva objetos anidados como texto; para pandas, R o SQL, usar las tablas normalizadas. No editar las exportaciones a mano. Los cambios de clasificación deben tener evidencia y una entrada en la cadena de auditoría.

## Qué se conserva y qué se retira

Se conservan datos, evidencia necesaria, definiciones, tres análisis reproducibles y sus resultados. Se retiraron del árbol publicado los artículos, cachés de descarga, prototipos, resultados intermedios y scripts de curación de una sola ejecución. Los archivos retirados siguen recuperables en el historial de Git y pueden mantenerse en local mediante `.gitignore`.

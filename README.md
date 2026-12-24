# Despidos tecnológicos de 2026

Datos curados y análisis exploratorio de **459 anuncios de despidos de 2026**, publicados hasta el 21 de diciembre y recopilados a partir de Layoffs.fyi y ampliados con fuentes empresariales y periodísticas. Se clasifican explicaciones atribuidas, no causas demostradas ni puestos sustituidos por IA.

## Por dónde empezar

| Etapa | Qué contiene | Archivo |
|---|---|---|
| Datos curados | 491 registros con fuentes, clasificaciones y decisiones de revisión | [2026-categorized.json](2026-categorized.json) |
| Datos para analizar | Vistas del año completo (459 anuncios) y de la edición enero-junio (228), en CSV y SQLite | [data/normalized](data/normalized/README.md) |
| Insumos complementarios | Historiales de plantilla, clasificación de industrias, snapshot del tracker y taxonomías | [research](research/README.md) |
| Año completo | Anuncios, razones, vínculos con IA y calidad de la evidencia en 2026 | [despidos_2026.ipynb](notebooks/despidos_2026.ipynb) |
| Exploración enero-junio | Recuentos, razones, evidencia, cobertura, crecimiento y comparación con el tracker | [explorar_despidos.ipynb](notebooks/explorar_despidos.ipynb) |
| Comparaciones exploratorias | Cruces por razones, funciones, plantilla e industria; incluye resultados que no justifican un hallazgo | [exploracion_hallazgos.ipynb](notebooks/exploracion_hallazgos.ipynb) |
| Resultados para leer | Copias HTML ejecutadas de los tres notebooks | [Año completo](notebooks/despidos_2026.html) · [Enero-junio](notebooks/explorar_despidos.html) · [Comparaciones](notebooks/exploracion_hallazgos.html) |

**Los resultados publicados en este repositorio son los notebooks ejecutados y sus HTML.** Los artículos, PDF, diseños y gráficos editoriales se mantienen fuera de Git. No hay un sitio `report/` que deba consultarse para entender o ejecutar el análisis.

## Alcance

**Año completo.** De 491 registros se cuentan 459 anuncios. Los otros 32 se conservan con su motivo de exclusión: tramos de un plan ya contado, cambios anuales y acumulados que se superponen con otros registros, eventos sin despidos informados, un plan sin confirmar, un caso de 2025 y tres recortes verificados que no figuran en Layoffs.fyi, que se muestran aparte. El total incluye dos programas de salida voluntaria (410 puestos), identificados en `headcount_scope`. También incluye cuatro cifras de varios meses que no se superponen por completo con otro anuncio (`multi_round_period`). Cobertura: Layoffs.fyi, consultado el 23 de diciembre. Diciembre está incompleto.

**Edición enero-junio.** Conserva sus 228 anuncios: **108 con razones vinculadas con IA, 98 solo con otras razones y 22 sin explicación clasificable**. Su cobertura se concilió el 17 de septiembre y su evidencia se revisó hasta el 29. Siete anuncios del primer semestre incorporados después cuentan solo en el año completo.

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

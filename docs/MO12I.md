# ARE MO-12I — Evidence & Lifecycle MVP v0.1.1

## Identidad
MO-12I es un componente del ecosistema ARE orientado a evidencia, procedencia, comparabilidad, cambios a nivel de archivo y evolución/lifecycle. No es por sí mismo un sistema completo de poda.

## Funcionalidad descrita en el baseline
- Ingesta de reportes con preservación del contenido raw.
- Identificación de familias de reportes conocidas; la detección por nombre no equivale a validación de esquema.
- Hash SHA-256 y referencia de procedencia.
- Gate de comparabilidad basado en metadatos.
- Comparación conservadora de archivos.
- Proyección de eventos y estados de lifecycle.
- CLI con comando de ingesta (`ingest`).

## Comparabilidad
El gate utiliza metadatos como:
- repository_id
- scope_fingerprint
- scanner_name
- scanner_version
- scan_config_fingerprint

Los resultados pueden ser MATCH, UNKNOWN o MISMATCH. La comparación no debe ejecutarse si los insumos no son comparables.

## Delta de archivos
Las categorías conservadoras contempladas incluyen:
- added
- modified
- unchanged
- possibly_removed
- unknown

Una ausencia de archivo debe tratarse como POSSIBLY_REMOVED, no como eliminación confirmada, cuando la evidencia o comparabilidad no permite certeza.

## Lifecycle
Estados mencionados en el baseline:
- OBSERVED
- ACTIVE
- DEGRADED
- POTENTIALLY_MISSING
- MISSING_CONFIRMED
- RECOVERED
- UNVERIFIED
- SUPERSEDED
- FROZEN
- DISPUTED

Las transiciones deben estar limitadas y respaldadas por evidencia. Las acciones de alto riesgo requieren autorización explícita.

## Tests y evidencia histórica
En una revisión anterior se documentó una suite histórica de 10/10 pruebas para gates, anomalías, validación del registro de evidencia, autorización de freeze, IDs de eventos y preservación de timestamps. Estos resultados son **históricos y no se han reejecutado durante la creación de este documento**.

## Limitaciones conocidas del baseline
- README y metadatos de paquete reportaban versiones diferentes (pendiente de alinear).
- Riesgo de ordenar timestamps naive y timezone-aware juntos.
- Validación del registro de evidencia era opcional en ciertos flujos.
- El adaptador MO-12G estaba pendiente de validación contra esquemas reales.
- Robustez de normalización de rutas, alcance, symlinks y duplicados requiere pruebas adversariales.
- CLI no orquesta aún una pipeline completa de análisis/pruning/recovery.

## Qué NO hace MO-12I
- No realiza pruning.
- No elimina ni modifica repositorios.
- No hace merge, transplant ni operaciones destructivas de Git.
- No reemplaza la inteligencia del grafo MO-12G.
- No convierte un ingest correcto en una validación integral de ARE.

## Próxima hardening propuesta
MO-12I v0.1.2 debe tratarse como una etapa controlada, con baseline y regresiones:
1. Normalización temporal y tests adversariales.
2. Evidencia registrada obligatoria para transiciones críticas.
3. Alineación de versión y documentación.
4. Adaptador explícito MO-12G con preservación raw y validación de esquema.
5. Tests adversariales de rutas, scope, hashes y duplicados.
6. Integración verificable con el flujo ARE, evitando duplicar funciones de MO-12G.

Esta lista es un plan, no un registro de trabajo completado.

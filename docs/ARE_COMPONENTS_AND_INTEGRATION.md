# ARE — Componentes y cómo se relacionan

## MO-12G — Unified Capability / Evidence Graph Intelligence
MO-12G es el componente de inteligencia de grafo: representa entidades, nodos, evidencia y relaciones para consultas y análisis de conexiones. Debe mantenerse como autoridad de graph intelligence; otros módulos consumen sus datos o adaptadores, sin duplicar el motor.

Los números que aparecen en informes históricos (nodos, edges, evidence refs, relationship records) son snapshots y no deben citarse como estado actual sin una nueva ejecución. Los registros DIRECT y los INFERRED_FROM_ENDPOINTS tienen distinto nivel probatorio: una inferencia por endpoints no debe tratarse como prueba de dependencia semántica directa.

## MO-12I — Evidence & Lifecycle
MO-12I preserva y administra evidencia y evolución temporal: ingesta, hashes, comparabilidad, deltas conservadores y estados/eventos de lifecycle. Su función es aportar un registro verificable para cambios y decisiones.

## Integración conceptual
```
MO-12G: grafo / relaciones / consultas
       │
       │ evidencia y entidades referenciadas
       ▼
MO-12I: procedencia / comparabilidad / delta / lifecycle
       │
       ▼
ARE: inteligencia universal multi-repo y workflow
       │
       ▼
File intelligence → impacto → pruning plan
       │
       ▼
Human approval → reversible change → post-verification
```

## Regla de integración
La integración debe consumir capacidades existentes. Antes de crear un indexador, motor de relaciones o lifecycle nuevo, demostrar que la capacidad no existe, documentar la brecha y evitar duplicación.

## Estado de implementación
- MO-12G: componente histórico de graph intelligence; adapter/normalización con MO-12I todavía no se considera plenamente validado.
- MO-12I: MVP v0.1.1 baseline; validación histórica documentada, pero no producción ni integración completa.
- ARE end-to-end: la pipeline universal completa de ingestion → intelligence → planner → reversible pruning → verification no está demostrada como integrada.

## Terminología
Use el nombre **ARE** para el producto universal. Use **MO-12G** y **MO-12I** como identificadores de módulos/etapas. No inventar siglas adicionales (p. ej., MO-12L) sin confirmar que existan en el roadmap o repositorio.

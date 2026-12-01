# ARE — Arquitectura, propósito y alcance

## Propósito
ARE es una herramienta independiente y general de inteligencia sobre repositorios: inspecciona uno o varios repositorios, reúne evidencia, ayuda a entender estructura, relaciones, dependencias, redundancias y posibles elementos obsoletos, y prepara decisiones de poda o recuperación controladas.

ARE **no está diseñado para ARKI**. ARKI/SICL puede servir como conjunto de repositorios de prueba o ejemplo, pero no define el producto, su arquitectura ni sus reglas universales.

## Objetivo operativo
ARE debe poder trabajar sobre repositorios arbitrarios, distintos lenguajes y frameworks, y sobre uno o varios repositorios relacionados, con el objetivo de:

1. Ingestar evidencia sin destruir ni reinterpretar datos desconocidos.
2. Construir y consultar un modelo de evidencia y relaciones.
3. Comprender archivos, símbolos, entradas, configuración y posibles dependencias.
4. Detectar candidatos a duplicación, consolidación, obsolescencia o eliminación.
5. Analizar impactos antes de modificar.
6. Proponer acciones trazables y reversibles.
7. Ejecutar poda controlada, con autorización explícita.
8. Verificar el estado posterior y documentar resultados.

## Doctrina de evidencia
- **No Evidence = No Green**: no se declara validado aquello que no tenga evidencia verificable.
- La falta de referencias no prueba que un archivo esté muerto: puede ser entrypoint dinámico, plugin, API pública, configuración, migración u otro uso indirecto.
- La evidencia directa debe distinguirse de inferencias.
- Los datos originales se preservan; lo desconocido se marca como UNKNOWN / REVIEW REQUIRED.
- Las decisiones de poda deben ser reversibles y tener registro de qué se cambió, por qué, con qué evidencia y cómo se puede recuperar.

## Clases de decisión previstas
- KEEP — conservar.
- CONSOLIDATE — posible consolidación, requiere análisis y decisión.
- PRUNE CANDIDATE — candidato a poda; no significa autorización para eliminar.
- QUARANTINE — retirar de uso o aislar temporalmente para evaluar, sin destrucción.

## Flujo conceptual
```
Repositorios / fuentes
        ↓
Ingesta + procedencia + hashes
        ↓
Evidence Graph / consultas
        ↓
File & Repository Intelligence
        ↓
Dependencias / redundancia / impacto
        ↓
Pruning Planner (decisiones y plan)
        ↓
Autorización humana
        ↓
Ejecución reversible / cuarentena
        ↓
Verificación post-cambio + reporte
```

## Límites actuales
Este documento describe el objetivo y la arquitectura conceptual. No implica que todas las etapas estén implementadas o integradas. Las capacidades existentes deben identificarse con evidencia de código, tests y ejecuciones; las capacidades propuestas deben etiquetarse como FUTURE / NOT IMPLEMENTED.

## Relación con ARKI
ARKI es únicamente un posible caso de prueba multi-repositorio. ARE debe permanecer neutral y no incluir reglas, nombres de fases, motores geométricos o convenciones específicas de ARKI en su núcleo universal.

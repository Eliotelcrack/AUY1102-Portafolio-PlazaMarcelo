# Métricas DORA calculadas

Usé el historial del pipeline de la EP3: 7 corridas del workflow y 5 despliegues al entorno
`github-pages`, todos del 27 de noviembre de 2026. Los datos crudos están en `runs.json` y
`deployments.json`, en esta misma carpeta.

| Métrica | Cómo la calculé | Dato del historial | Resultado | Nivel |
|---|---|---|---|---|
| **Frecuencia de despliegue** | Despliegues a producción por período | 5 despliegues, 2 cambios distintos, en 13 minutos | 2 cambios en una sesión | Élite (a demanda) |
| **Lead time** | Tiempo desde el merge hasta el despliegue | merge `909f07f` 21:56:54 → deploy 21:57:42 | 46 s y 48 s | Élite (menos de 1 hora) |
| **Tasa de fallo de cambios (CFR)** | Despliegues que fallaron / despliegues totales | 0 de 2 cambios desplegados fallaron | 0 % | Élite (menos de 5 %) |
| **Tiempo de recuperación (MTTR)** | Desde la corrida roja hasta el primer verde del arreglo | roja 21:53:07 → verde 21:56:32 | 3 min 25 s | Élite (menos de 1 hora) |

El nivel del equipo queda en élite en las cuatro. El 0 % de CFR no es suerte: las dos corridas rojas
fueron del pipeline y no de producción, y frenaron el merge antes de que el error llegara al sitio.

La muestra es de una sola sesión y DORA pide 30 días, así que el número todavía es frágil. Con los
datos que hay, el nivel es élite, pero no me lo creo del todo hasta medir el mes completo.

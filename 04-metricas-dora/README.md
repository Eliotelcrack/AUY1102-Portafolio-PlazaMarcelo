# Práctica 4 · Métricas DORA

Medí las cuatro métricas sobre el historial real del pipeline de `AUY1102-EP3-Eliotelcrack`
(27 de noviembre: 7 corridas del workflow y 5 despliegues al entorno `github-pages`).

| Métrica | Cómo la calculé | Dato del historial | Resultado | Nivel |
|---|---|---|---|---|
| **Frecuencia de despliegue** | Despliegues a producción por período | 5 despliegues, 2 cambios distintos, en 13 minutos | 2 cambios en una sesión | Élite (a demanda) |
| **Lead time** | Tiempo desde el merge hasta el despliegue | merge `909f07f` 21:56:54 → deploy 21:57:42 | 46 s y 48 s | Élite (menos de 1 hora) |
| **Tasa de fallo de cambios (CFR)** | Despliegues que fallaron / despliegues totales | 0 de 2 cambios desplegados fallaron | 0 % | Élite (menos de 5 %) |
| **Tiempo de recuperación (MTTR)** | Desde la corrida roja hasta el primer verde del arreglo | roja 21:53:07 → verde 21:56:32 | 3 min 25 s | Élite (menos de 1 hora) |

**Nivel del equipo: élite en las cuatro métricas.** El CFR de 0 % no es suerte: las dos corridas
rojas fueron del pipeline, no de producción, y bloquearon el merge antes de que el error llegara al
sitio publicado.

**Salvedad:** la muestra es de una sola sesión de trabajo y DORA pide una ventana de 30 días, así
que el dato todavía es frágil. La acción para la métrica más débil es medir 30 días seguidos y
agregar pruebas de integración al sitio, porque hoy el pipeline solo prueba la calculadora.

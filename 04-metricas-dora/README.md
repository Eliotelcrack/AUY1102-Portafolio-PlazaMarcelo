# Práctica 4 · Métricas DORA

Medí las cuatro métricas sobre el historial real del pipeline de `AUY1102-EP3-Eliotelcrack`: 7
corridas del workflow y 5 despliegues al entorno `github-pages` del 27 de noviembre. La frecuencia
de despliegue, el lead time, la tasa de fallo de cambios y el tiempo de recuperación quedaron en
nivel élite, con una muestra de una sola sesión como principal salvedad. La acción concreta para
la métrica más débil es medir 30 días seguidos y agregar pruebas de integración al sitio, porque
hoy el pipeline solo prueba la calculadora.

Tabla e interpretación: [`evidencias/metricas.md`](evidencias/metricas.md)

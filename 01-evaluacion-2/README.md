# Práctica 1 · Evaluación 2: pruebas unitarias

Sobre el repositorio AUY1102-Pipeline (librería de objetos de valor en TypeScript) escribí la
primera prueba unitaria de `DateValueObject`, la única primitiva que no tenía ninguna. La prueba
tiene tres casos: aceptar una fecha válida, guardarla en formato ISO y rechazar una fecha que no
existe. La primera corrida salió en rojo las tres veces: el repositorio validaba las fechas al
revés, lanzaba error con toda fecha válida y dejaba pasar las inválidas hasta `toISOString()`.
Corregí esa condición invertida y la suite quedó en 21 de 21 pruebas.

Repositorio: <https://github.com/Eliotelcrack/AUY1102-Pipeline> — rama `practica/01-evaluacion-2`, pull request #1.

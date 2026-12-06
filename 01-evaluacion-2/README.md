# Práctica 1 · Evaluación 2: pruebas unitarias

En la Evaluación 2 trabajamos sobre AUY1102-Pipeline, la librería de objetos de valor en TypeScript
de la asignatura. Yo le hice la primera prueba a DateValueObject, que era la única primitiva sin
ninguna. Escribí tres casos: una fecha válida, el formato ISO y una fecha que no existe. La primera
corrida salió toda en rojo, porque la clase rechazaba cualquier fecha correcta y dejaba pasar las
malas hasta que reventaba en toISOString(). Arreglé la condición que estaba invertida y la suite
quedó en 21 de 21.

Repositorio: <https://github.com/Eliotelcrack/AUY1102-Pipeline>, rama `practica/01-evaluacion-2`.

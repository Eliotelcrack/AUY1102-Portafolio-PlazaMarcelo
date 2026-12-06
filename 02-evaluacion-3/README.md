# Práctica 2 · Evaluación 3: servicio de reservas

En la Evaluación Parcial 3 construí un servicio de reservas del laboratorio: una calculadora y un
sitio publicado con GitHub Pages, más un pipeline que prueba y despliega en cada cambio.

Elegí Python con pytest porque el código queda corto y legible. El pipeline corre las cinco pruebas
y, si pasan, publica el sitio. Me trabé con la función `sumar`, que devolvía `a - b`: el pipeline se
puso rojo dos veces y no me dejó fusionar el pull request hasta corregirla. El commit `97f4531`
arregla esa línea y desde ahí todo quedó en verde.

- **Herramientas:** Python 3.12, pytest, GitHub Actions, GitHub Pages, GitHub CLI.
- **Cómic:** [`comic/comic-02.png`](comic/comic-02.png) (también en PDF).
- **Evidencias:** [`evidencias/`](evidencias/) con el código, las pruebas, el workflow, el historial de corridas y las capturas del sitio publicado.
- **Resultado en vivo:** <https://eliotelcrack.github.io/AUY1102-EP3-Eliotelcrack/>
- **Repositorio:** <https://github.com/Eliotelcrack/AUY1102-EP3-Eliotelcrack>

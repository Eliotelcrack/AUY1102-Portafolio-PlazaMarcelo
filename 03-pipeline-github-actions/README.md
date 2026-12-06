# Práctica 3 · Pipeline con GitHub Actions

El workflow está en `.github/workflows/pipeline.yml` del repositorio de la EP3: se activa con cada
`push` a `main`, con cada `pull_request` y también a mano (`workflow_dispatch`).

Tiene tres jobs en cadena: pruebas con pytest, análisis de seguridad con CodeQL y despliegue a
GitHub Pages. El despliegue solo corre si los dos anteriores salieron bien y no se trata de un
pull request. Para comprobar que el guardia servía, dejé la suma restando a propósito: el pipeline
se puso rojo, bloqueó el merge, y después de corregir volvió a verde con las cinco pruebas pasando.

- **Herramientas:** GitHub Actions, pytest, CodeQL, GitHub Pages.
- **Cómic:** [`comic/comic-03.png`](comic/comic-03.png) (también en PDF).
- **Evidencias:** [`evidencias/`](evidencias/) con el `.yml`, la captura de la ejecución en rojo y en verde y el historial de corridas en JSON.
- **Dónde corre:** <https://github.com/Eliotelcrack/AUY1102-EP3-Eliotelcrack/actions>

Además, este mismo repositorio trae un workflow propio (`.github/workflows/validar-portafolio.yml`)
que en cada push revisa que las cinco carpetas estén completas: README, cómic y al menos tres
evidencias por práctica.

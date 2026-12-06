# Práctica 3 · Pipeline con GitHub Actions

El workflow vive en `.github/workflows/pipeline.yml` del repositorio de la EP3 y se activa con cada
`push` a `main`, con cada `pull_request` y también a mano. Tiene tres jobs en cadena: pruebas con
pytest, análisis con CodeQL y despliegue a GitHub Pages, que solo corre si los dos anteriores
salieron bien y no se trata de un pull request. Para comprobar que el guardia servía dejé la suma
restando a propósito: el pipeline se puso rojo, bloqueó el merge, y después de corregir volvió a
verde con las cinco pruebas pasando.

Workflow: <https://github.com/Eliotelcrack/AUY1102-EP3-Eliotelcrack/actions>

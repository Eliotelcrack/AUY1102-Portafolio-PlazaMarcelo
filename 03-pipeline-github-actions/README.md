# Práctica 3 · Pipeline con GitHub Actions

El workflow está en `.github/workflows/pipeline.yml` del repositorio de la EP3 y arranca con cada
push a main, con cada pull request y también a mano. Tiene tres jobs: pruebas con pytest, análisis
con CodeQL y despliegue a Pages, que corre solo si los dos anteriores pasaron y no es un pull
request. Para ver si servía, dejé la suma mala a propósito: el pipeline se puso rojo y frenó el
merge. Después corregí y volvió a verde con las cinco pruebas pasando.

Workflow: <https://github.com/Eliotelcrack/AUY1102-EP3-Eliotelcrack/actions>

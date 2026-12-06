# Portafolio del semestre — AUY1102

**Marcelo Plaza** · Ciclo de Vida del Software (AUY1102) · DuocUC · diciembre de 2026

Reuní en este repositorio las cinco prácticas del semestre y conté cada una como un cómic.
La idea no es mostrar solo el resultado: cada viñeta cuenta el problema, lo que hice, la
herramienta que usé y qué pasó, incluido lo que salió mal y cómo lo resolví. Cada carpeta
trae su cómic, sus evidencias reales y un README corto con el resumen de la práctica.

| N° | Práctica | Cómic | Evidencias |
|----|----------|-------|------------|
| 1 | [Evaluación 2: pruebas unitarias](01-evaluacion-2/) | [<img src="01-evaluacion-2/comic/miniatura.png" width="240" alt="Cómic 1">](01-evaluacion-2/comic/comic-01.png) | [evidencias](01-evaluacion-2/evidencias/) |
| 2 | [Evaluación 3: servicio de reservas](02-evaluacion-3/) | [<img src="02-evaluacion-3/comic/miniatura.png" width="240" alt="Cómic 2">](02-evaluacion-3/comic/comic-02.png) | [evidencias](02-evaluacion-3/evidencias/) |
| 3 | [Pipeline con GitHub Actions](03-pipeline-github-actions/) | [<img src="03-pipeline-github-actions/comic/miniatura.png" width="240" alt="Cómic 3">](03-pipeline-github-actions/comic/comic-03.png) | [evidencias](03-pipeline-github-actions/evidencias/) |
| 4 | [Métricas DORA](04-metricas-dora/) | [<img src="04-metricas-dora/comic/miniatura.png" width="240" alt="Cómic 4">](04-metricas-dora/comic/comic-04.png) | [evidencias](04-metricas-dora/evidencias/) |
| 5 | [Seguridad en el pipeline](05-seguridad/) | [<img src="05-seguridad/comic/miniatura.png" width="240" alt="Cómic 5">](05-seguridad/comic/comic-05.png) | [evidencias](05-seguridad/evidencias/) |

Los cinco cómics juntos, en un solo PDF: [comics-completos.pdf](comics-completos.pdf).

## Repositorios de donde salió el trabajo

- **Prácticas 1 y 5:** <https://github.com/Eliotelcrack/AUY1102-Pipeline> (fork del repositorio de la asignatura). La prueba unitaria y los arreglos de seguridad entraron por pull request a `master`.
- **Prácticas 2 y 3:** <https://github.com/Eliotelcrack/AUY1102-EP3-Eliotelcrack>. Ahí corre el pipeline con los tres jobs y el sitio publicado en <https://eliotelcrack.github.io/AUY1102-EP3-Eliotelcrack/>.
- **Práctica 3 (práctica guiada):** <https://github.com/Eliotelcrack/practica-cicd>.

## Cómo se trabajó el historial

Una rama por práctica (`practica/01-evaluacion-2` … `practica/05-seguridad`), cada una fusionada
a `main` con su pull request, commits pequeños con prefijo (`feat:`, `fix:`, `docs:`) y la versión
final marcada con el tag `v1.0.0`.

## Declaración de uso de IA

Las ilustraciones de los cómics (personajes e íconos) y la maqueta de las viñetas se armaron con
ayuda de inteligencia artificial a partir de capturas y salidas reales de mi trabajo. Las capturas
de terminal y de GitHub que aparecen en las viñetas son de ejecuciones y páginas reales; el código,
las pruebas y los datos son de mi repositorio.

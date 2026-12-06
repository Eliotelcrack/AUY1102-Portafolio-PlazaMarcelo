# Alertas de seguridad y su corrección

Repositorio: <https://github.com/Eliotelcrack/AUY1102-Pipeline> — rama `practica/05-seguridad`,
pull request #2.

| # | Regla | Archivo | Qué pasaba y cómo se corrigió |
|---|-------|---------|-------------------------------|
| 1 | `js/code-injection` | `src/quality/insecure-1-object.ts` | El `username` del formulario se concatenaba dentro del código de la plantilla Pug, así que un input podía inyectar plantilla. Ahora se pasa como variable a `pug.render()` y Pug lo escapa. Estado: `fixed`. |
| 2 | `js/clear-text-logging` | `src/quality/insecure-2-object.ts` | Un `console.log` imprimía la contraseña de la base en texto plano. Se quita la contraseña del log y las credenciales pasan a `process.env`. Estado: `fixed`. |

Además, en `src/index.ts` se sacaron una `apiKey` y un token de GitHub escritos a mano, y se quitó
la llamada a `fetch` que se ejecutaba al importar el paquete (rompía 6 suites del pipeline en Node 14).

**Dependabot:** 67 alertas abiertas en dependencias transitivas del lockfile (37 altas y 5 críticas:
`tar`, `handlebars`, `js-yaml`). No se actualizaron porque regenerar el lockfile cambia el build
completo; queda como deuda técnica pendiente.

**Secret scanning:** activo con *push protection* (por defecto en repositorios públicos). Sin
alertas: el token que estaba en el código está truncado y no corresponde a una credencial válida.

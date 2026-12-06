# Alertas de seguridad y su corrección

Todo está en <https://github.com/Eliotelcrack/AUY1102-Pipeline>, rama `practica/05-seguridad`, pull
request #2.

| # | Regla | Archivo | Qué pasaba y cómo se corrigió |
|---|-------|---------|-------------------------------|
| 1 | `js/code-injection` | `src/quality/insecure-1-object.ts` | El username del formulario se armaba dentro del código de la plantilla Pug, así que un input podía inyectar plantilla. Ahora se pasa como variable a `pug.render()` y Pug lo escapa. Quedó en `fixed`. |
| 2 | `js/clear-text-logging` | `src/quality/insecure-2-object.ts` | Un `console.log` imprimía la contraseña de la base en texto plano. La saqué del log y las credenciales pasaron a `process.env`. Quedó en `fixed`. |

En el mismo pull request saqué una `apiKey` y un token de GitHub que estaban escritos a mano en
`src/index.ts`, y quité la llamada a `fetch` que se ejecutaba al importar el paquete. Esa llamada
rompía 6 suites del pipeline en Node 14.

Dependabot quedó con 67 alertas abiertas en dependencias transitivas del lockfile (37 altas y 5
críticas: `tar`, `handlebars`, `js-yaml`). No las actualicé porque regenerar el lockfile cambia el
build completo, y con la entrega encima preferí no romperlo. Queda pendiente.

Secret scanning está activo con push protection, que viene por defecto en repositorios públicos. No
hay alertas porque el token que estaba en el código está truncado y no corresponde a una credencial
válida.

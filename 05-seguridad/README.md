# Práctica 5 · Seguridad en el pipeline (Guía 3.2.4)

Activé las tres capas sobre el repositorio `AUY1102-Pipeline` y dejé CodeQL corriendo en cada push
y en cada pull request.

**CodeQL encontró dos alertas reales, ambas de severidad `error`, y las dos quedaron en `fixed`:**

| # | Regla | Archivo | Qué pasaba |
|---|-------|---------|------------|
| 1 | `js/code-injection` | `src/quality/insecure-1-object.ts` | El `username` del formulario se concatenaba dentro del código de la plantilla Pug, así que un input podía inyectar plantilla. Ahora se pasa como variable a `pug.render()` y Pug lo escapa. |
| 2 | `js/clear-text-logging` | `src/quality/insecure-2-object.ts` | Un `console.log` imprimía `dbPassword` en texto plano. Se quita la contraseña del log y las credenciales pasan a `process.env`. |

En el mismo trabajo saqué del código una `apiKey` y un token de GitHub que estaban escritos a mano en
`src/index.ts`, y quité la llamada a `fetch` que se ejecutaba al importar el paquete (rompía 6 suites
del pipeline en Node 14). Todo entró por el pull request #2, con los checks en verde.

- **Dependabot:** hay **67 alertas abiertas** en dependencias transitivas del lockfile (37 altas y 5 críticas: `tar`, `handlebars`, `js-yaml`). No las actualicé porque regenerar el lockfile cambia el build completo; queda documentado como deuda técnica pendiente.
- **Secret scanning:** está activo con *push protection* (viene por defecto en repositorios públicos). No hay alertas: el token que estaba en el código está truncado y no corresponde a una credencial válida.
- **Cómic:** [`comic/comic-05.png`](comic/comic-05.png) (también en PDF).
- **Evidencias:** [`evidencias/`](evidencias/) con el `codeql.yml`, las alertas en JSON, los archivos corregidos, el diff de los tres commits y las capturas del pull request.

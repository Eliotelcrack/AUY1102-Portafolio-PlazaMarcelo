# Práctica 5 · Seguridad en el pipeline (Guía 3.2.4)

Activé CodeQL, Dependabot y Secret scanning en el repositorio `AUY1102-Pipeline`, con CodeQL
corriendo en cada push y en cada pull request. CodeQL encontró dos alertas de severidad `error`
—una inyección de código en una plantilla Pug y una contraseña impresa en el log— y las dos
quedaron en `fixed` con su commit de corrección. En el mismo pull request #2 salieron del código
las credenciales escritas a mano. Dependabot mantiene 67 alertas abiertas de dependencias
transitivas (deuda pendiente) y Secret scanning no tiene alertas porque el token está truncado.

Detalle de cada alerta: [`evidencias/alertas.md`](evidencias/alertas.md)

# Práctica 5 · Seguridad en el pipeline (Guía 3.2.4)

Activé CodeQL, Dependabot y Secret scanning en AUY1102-Pipeline, con CodeQL corriendo en cada push
y en cada pull request. Aparecieron dos alertas de severidad error: una inyección de código en una
plantilla Pug y una contraseña que se imprimía en el log. Las dos quedaron en fixed en el pull
request #2, donde también saqué las credenciales que estaban escritas en el código. Dependabot
sigue con 67 alertas abiertas de dependencias transitivas; Secret scanning no tiene ninguna.

Detalle de cada alerta: [`evidencias/alertas.md`](evidencias/alertas.md)

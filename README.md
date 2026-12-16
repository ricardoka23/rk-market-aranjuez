# RK Market Aranjuez

Web del locutorio latino RK Market (Calle Stuart 152, Local 5, Aranjuez).

Web estática: HTML, CSS y JavaScript, sin servidor. Se puede publicar tal cual en GitHub Pages o en cualquier hosting.

## Qué editar a mano
- `cambio.js`: cambios y comisiones de Western Union, Ria y MoneyGram (el cambio solo se muestra el mismo día de la fecha `actualizado`).
- `data.js`: productos, países, bonos de recarga (`RK.bonos` y `RK.bonosFecha`) y configuración de la recarga online.
- Páginas legales (`aviso-legal.html`, `privacidad.html`, `cookies.html`, `condiciones.html`): completar los datos marcados como pendientes.

## Regenerar las páginas
Las páginas de servicios se generan con `python3 _build.py`.

## Recarga online
Está en modo demostración (`RK.recarga.demo = true`): el pago es simulado. Para cobrar de verdad hace falta el TPV virtual del banco (Redsys) y un pequeño servidor que firme los pagos; la clave del TPV no debe subirse nunca a este repositorio.

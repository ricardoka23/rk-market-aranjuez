# Pago online de las recargas (DESACTIVADO)

Desde el lanzamiento (diciembre de 2026) la recarga online **no cobra en la web**:
el cliente rellena el formulario, se abre WhatsApp con su solicitud y RK Market le
pide el pago por Bizum a mano. Hace la recarga cuando recibe el Bizum y le avisa.

En esta carpeta está guardada la versión **con pago online** (Bizum, tarjeta,
Apple Pay y Google Pay a través del TPV virtual del banco), que funcionaba en
modo demostración. No se carga en la web: solo está guardada para reactivarla.

## Qué hay aquí
- `recarga-con-pago.js.txt`: lógica del formulario con pago (resumen, pasarela, aviso a la tienda y al cliente).
- `recargas-seccion-con-pago.py.txt`: el bloque de la página de recargas de `_build.py` con la pasarela, el diálogo de pago y los logotipos de pago.
- `condiciones-con-pago.html.txt`: condiciones de venta con pago por tarjeta/Bizum en la web.
- `privacidad-con-pago.html.txt`: política de privacidad con el banco y Redsys como destinatarios.

## Qué hace falta para activarlo
1. **TPV virtual del banco** (Redsys), de BBVA o CaixaBank, con **Bizum** activado en el comercio.
   El banco da: número de comercio (FUC), terminal y **clave secreta SHA-256**.
2. **Un pequeño servidor** (por ejemplo una función en Cloudflare Workers, Netlify o Vercel). GitHub Pages es solo estático, así que no sirve para esto:
   - firmar cada pago con la clave secreta (HMAC SHA-256 de Redsys); **la clave no puede ir nunca en la web ni en este repositorio**;
   - recibir la notificación de Redsys (URL de notificación) y comprobar la firma;
   - avisar a la tienda (WhatsApp/correo) solo cuando el pago esté confirmado.
3. Probar en el **entorno de pruebas de Redsys** con sus tarjetas de prueba antes de pasar a real.

## Cómo volver a ponerlo
1. Sustituir en `_build.py` el bloque de recargas actual por el de `recargas-seccion-con-pago.py.txt`.
2. Sustituir `recarga.js` por `recarga-con-pago.js.txt`, quitar el modo demostración y cambiar
   la simulación del diálogo por la llamada al servidor que firma el pago y redirige a Redsys.
3. Restaurar los textos de pago en `condiciones.html` y `privacidad.html` (copias en esta carpeta, con extensión .txt para que no se publiquen como páginas) y poner el nombre real del banco.
4. `python3 _build.py`, probar y subir.

## Legal (resumen)
- Mantener las dos casillas: aceptar condiciones y la renuncia al desistimiento al pedir la recarga inmediata (art. 103 a LGDCU).
- La autenticación reforzada (PSD2 / 3-D Secure) la hace la pasarela del banco.
- Conservar los datos de las recargas pagadas 6 años (contabilidad).

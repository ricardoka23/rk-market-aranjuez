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
Se pide por WhatsApp (o por teléfono) y se paga por Bizum a mano: la web no cobra nada.
La versión con pago online (TPV virtual Redsys con Bizum y tarjeta) está guardada y desactivada en `pago-online-desactivado/`. Lee `pago-online-desactivado/NOTAS.md` para activarla cuando haya TPV virtual. La clave del TPV no debe subirse nunca a este repositorio.

## Dominio propio
1. Compra el dominio (por ejemplo en DonDominio, IONOS o Arsys).
2. En GitHub: Settings → Pages → Custom domain, escribe el dominio y guarda (se crea el archivo `CNAME`).
3. En el panel del dominio crea estos registros DNS:
   - `A` para `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153 y 185.199.111.153
   - `CNAME` para `www` → `ricardoka23.github.io`
4. Cuando GitHub lo verifique, marca **Enforce HTTPS**.

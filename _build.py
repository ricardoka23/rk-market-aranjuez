# Genera las páginas de la web de RK Market a partir de plantillas comunes.
# Uso: python3 _build.py   (se ejecuta en esta carpeta)
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
WA = "34653407966"
MAPS = "https://www.google.com/maps/search/?api=1&query=RK+Market+Locutorio+Calle+Stuart+152+Aranjuez"
DIR = "https://www.google.com/maps/dir/?api=1&destination=RK+Market+Locutorio+Calle+Stuart+152+Aranjuez"

NAV = [("index.html", "Inicio"), ("envios-de-dinero.html", "Envío de dinero"), ("paqueteria.html", "Paquetería"),
       ("productos.html", "Productos"), ("cafeteria.html", "Cafetería"), ("copisteria.html", "Copistería"), ("recargas.html", "Recargas y SIM")]

I = {
 "cart": '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.6 12.4a1 1 0 0 0 1 .8h9.7a1 1 0 0 0 1-.8L21 7H6"/>',
 "pin": '<path d="M12 22s7-7.6 7-13a7 7 0 0 0-14 0c0 5.4 7 13 7 13Z"/><circle cx="12" cy="9" r="2.5"/>',
 "money": '<path d="M3 7h18v10H3z"/><circle cx="12" cy="12" r="2.5"/><path d="M6 10v4M18 10v4"/>',
 "box": '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
 "locker": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 9h16M4 15h16"/>',
 "print": '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="1"/><path d="M6 14h12v7H6z"/>',
 "sim": '<path d="M7 2h7l5 5v15H7z"/><rect x="10" y="11" width="6" height="7" rx="1"/>',
 "cup": '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 10h2a2 2 0 0 1 0 4h-2M8 3v3M12 3v3"/>',
 "id": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c1-2 5-2 6 0M14 10h4M14 13h3"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "doc": '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h7M9 17h7"/>',
 "scan": '<path d="M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4M4 12h16"/>',
 "gift": '<rect x="3" y="8" width="18" height="13" rx="1"/><path d="M3 12h18M12 8v13M12 8c-2-4-6-4-6-1s6 1 6 1 6 2 6-1-4-3-6 1"/>',
 "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 "truck": '<path d="M2 6h11v10H2zM13 10h4l4 4v2h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
}
def ic(k): return f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">{I[k]}</svg></div>'

WA_SYM = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3Z"/></symbol></svg>'

def page(fname, title, desc, search, body):
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<link rel="icon" href="img/favicon.png">
<link rel="stylesheet" href="site.css">
</head>
<body>
<script>document.documentElement.classList.add('js')</script>
{WA_SYM}
<header>
  <div class="bar">
    <a class="brand" href="index.html"><img src="img/logo.png" alt="Logo de RK Market">RK Market</a>
    <nav class="mainnav" aria-label="Menú principal">{nav}</nav>
    <button class="menubtn" id="menuBtn" aria-label="Abrir menú" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    <a class="btn b-dark" href="tel:+34653407966">Llamar</a>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/logo.png" alt="" width="36" height="36">RK Market Aranjuez</a>
    <span>Calle Stuart 152, Local 5 · 653 40 79 66 · <a href="mailto:rkmarket28300@gmail.com">rkmarket28300@gmail.com</a> · <span class="status">L–S 9:30–22:00 · D 15:00–22:00</span></span>
    <nav class="lg" aria-label="Información legal"><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a><a href="condiciones.html">Condiciones de venta</a><a href="#" id="cfg">Configurar cookies</a></nav>
    <p class="credit">Algunas fotos de producto: <a href="https://world.openfoodfacts.org" rel="noopener">Open Food Facts</a>, licencia <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.es" rel="noopener">CC BY-SA</a>.</p>
  </div>
</footer>
<script src="data.js"></script>
<script src="cambio.js"></script>
<script src="site.js"></script>
</body>
</html>
'''
    open(fname, "w").write(html)

def phero(crumb, h1, lead, img, alt, ctas):
    return f'''<section class="phero"><i class="aura a1"></i>
  <div class="wrap">
    <div><div class="crumbs"><a href="index.html">Inicio</a> / {crumb}</div><h1>{h1}</h1><p class="lead">{lead}</p><div class="ctas">{ctas}</div></div>
    <figure><img src="img/{img}" alt="{alt}"></figure>
  </div>
</section>'''

def wabtn(text, label="Escríbenos por WhatsApp"):
    from urllib.parse import quote
    return f'<a class="btn b-wa" href="https://wa.me/{WA}?text={quote(text)}"><svg><use href="#wa"/></svg>{label}</a>'

CALC = '''<div class="card calc" id="cambio">
      <div class="top"><h2>¿Cuánto llega?</h2><span class="tag" id="live">Cambio del día</span></div>
      <div class="ctry" id="ctry" role="group" aria-label="País de destino"></div>
      <div class="plat" id="plat" role="group" aria-label="Plataforma de envío"></div>
      <div class="seg" id="seg" data-m="send" role="group" aria-label="Tipo de cálculo"><i></i><button id="mSend" aria-pressed="true">Yo envío</button><button id="mGet" aria-pressed="false">Quiero que reciban</button></div>
      <label class="amt" for="amt"><input id="amt" type="number" inputmode="decimal" min="0" step="any" value="100" aria-label="Cantidad"><b id="amtCur">€</b></label>
      <input type="range" id="rng" min="10" max="1000" step="10" value="100" aria-label="Deslizar cantidad">
      <div class="quick" id="quick"></div>
      <div class="res" aria-live="polite"><small id="outLbl">Reciben aprox.</small><strong id="outVal">—</strong><div class="alt" id="outAlt"></div></div>
      <div class="cmp" id="cmp"></div>
      <div class="rate"><span id="rateTxt">—</span><span id="rateDate"></span></div>
      <a class="btn b-wa" id="calcWa" href="https://wa.me/34653407966"><svg><use href="#wa"/></svg>Pedir el cambio exacto</a>
      <p class="note">Cifras solo orientativas, no son una oferta. Cada plataforma tiene su propio cambio y una comisión fija. El importe que vale es el que te damos en tienda y aparece en tu recibo antes de enviar.</p>
    </div>'''

TICKER = '<div class="ticker" aria-label="Cambio del euro hoy"><div class="track" id="track"></div></div>'

VISIT = f'''<section id="visitanos">
  <div class="wrap">
    <h2 class="rv">Ven a <span class="g">vernos.</span></h2>
    <div class="visit">
      <div class="card rv">
        <table class="hours" id="hours"></table>
        <p class="left" id="left"></p>
        <div class="info">
          <a href="{MAPS}"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/></svg>Calle de Stuart, 152, Local 5, Aranjuez</a>
          <a href="tel:+34653407966"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2Z"/></svg>653 40 79 66 · llamadas y WhatsApp</a>
          <a href="https://www.instagram.com/rkmarket_aranjuez/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>@rkmarket_aranjuez</a>
        </div>
        <div class="ctas"><a class="btn b-dark" href="{DIR}">Cómo llegar</a><a class="btn b-line" href="{MAPS}">Ver en Google</a></div>
      </div>
      <div class="card ph rv"><img src="img/fachada.jpg" alt="Fachada de RK Market en la Calle Stuart 152"></div>
    </div>
  </div>
</section>'''

def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

# ---------- INICIO ----------
SVCS = [
 ("envios-de-dinero.html", "fachada-vertical.jpg", "Envío de dinero", "Western Union, MoneyGram y Ria. Calcula cuánto llega antes de venir."),
 ("paqueteria.html", "inpost.jpg", "Paquetería", "Envíos a Latinoamérica y punto de recogida Amazon, InPost, GLS y Wallapop."),
 ("productos.html", "estanteria2.jpg", "Productos latinos", "Más de 80 productos de Venezuela, Colombia, Perú, Paraguay, Ecuador y más."),
 ("cafeteria.html", "cafe-1.jpg", "Cafetería", "Café recién hecho y algo rico mientras haces tus gestiones."),
 ("copisteria.html", "copisteria.jpg", "Copistería", "Imprime desde tu móvil, fotocopias, escaneos, plastificados y currículums."),
 ("recargas.html", "fachada.jpg", "Recargas y SIM", "Recarga online con bono de internet, SIM DIGI y tarjetas regalo."),
]
svc_cards = "".join(f'<a class="card svc spot rv" href="{h}"><div class="ph"><img src="img/{img}" alt="" loading="lazy"></div><div class="tx"><h3>{t}</h3><p>{d}</p><span class="go">Ver {t.lower()} →</span></div></a>' for h, img, t, d in SVCS)

page("index.html", "RK Market Aranjuez · Locutorio y productos latinos",
 "RK Market Aranjuez: envío de dinero (Western Union, MoneyGram, Ria), paquetería a Latinoamérica, productos latinos, cafetería, copistería y recargas. Calle Stuart 152.",
 "Página de inicio de RK Market, locutorio y tienda latina en Aranjuez, con calculadora de envío de dinero, cambio del día, escaparate de productos, accesos a cada servicio, opiniones y horario. Diseño claro y moderno.",
f'''<section class="hero tienda" id="inicio">
  <i class="aura a1"></i><i class="aura a2"></i>
  <div class="wrap sf-wrap"><figure class="storefront"><img src="img/fachada.jpg" alt="Fachada de RK Market Locutorio en la Calle Stuart 152, Aranjuez" fetchpriority="high"><figcaption><a href="{DIR}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="10" r="2.5" fill="currentColor"/></svg>Calle Stuart 152, Local 5 · Aranjuez</a></figcaption></figure></div>
  <div class="wrap">
    <div>
      <div class="chips"><span class="chip"><span class="pulse"></span><span class="status">L–S 9:30–22:00 · D 15:00–22:00</span></span><span class="chip"><span class="stars">★★★★★</span>5,0 · 169 opiniones</span></div>
      <h1>Envía, compra y conecta con <span class="g">tu tierra</span>.</h1>
      <p class="lead">El locutorio latino de Aranjuez. Envíos de dinero y paquetes, productos de tu país, cafetería, copistería y recargas, todo en un mismo sitio.</p>
      <div class="ctas"><a class="btn b-dark" href="productos.html">Ver productos</a><a class="btn b-line" href="#visitanos">Cómo llegar</a></div>
    </div>
    {CALC}
  </div>
</section>
{TICKER}
<nav class="quick-actions wrap" aria-label="Accesos rápidos">
  <a href="paqueteria.html#amazon">{ic("box")}¿Ya llegó mi paquete?</a>
  <a href="envios-de-dinero.html#calculadora">{ic("money")}Cambio de hoy</a>
  <a href="copisteria.html#encargo">{ic("print")}Imprimir un documento</a>
  <a href="productos.html">{ic("cart")}¿Tenéis este producto?</a>
  <a href="recargas.html#online">{ic("phone")}Recargar el móvil</a>
  <a href="{DIR}">{ic("pin")}Cómo llegar</a>
</nav>
<div class="showw"><div class="show" id="showS" aria-label="Escaparate de productos"><div class="rowp" id="show"></div></div><button class="sh-nav prev" id="shPrev" aria-label="Productos anteriores">‹</button><button class="sh-nav next" id="shNext" aria-label="Más productos">›</button></div>
<section>
  <div class="wrap">
    <h2 class="rv">¿Qué necesitas <span class="g">hoy?</span></h2>
    <div class="svcs">{svc_cards}</div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="chead rv"><h2>Lo más pedido</h2><a class="btn b-line" href="productos.html">Ver todo el catálogo</a></div>
    <div class="cat" id="featured" style="margin-top:28px"></div>
  </div>
</section>
<section id="tu-pais" style="padding-top:0">
  <div class="wrap">
    <h2 class="rv">Hora y cambio <span class="g">en tu país.</span></h2>
    <div class="ctabs" id="ctabs" role="tablist"></div>
    <div class="cgrid"><div class="card now" id="now"></div><div class="card prods"><div class="ptop"><h3 id="ptitle">Productos</h3><a class="btn b-line sm" id="seeAll" href="productos.html">Ver todo</a></div><div class="mini" id="mini"></div></div></div>
  </div>
</section>
<section id="opiniones" style="padding-top:0">
  <div class="wrap">
    <div class="revhead rv"><div class="score"><b>5,0</b><div><div class="stars" style="font-size:24px">★★★★★</div><span style="color:var(--mut)">169 opiniones en Google · datos del 15 dic 2026</span></div></div>
    <div class="ctas"><a class="btn b-line" href="{MAPS}">Ver todas en Google</a><a class="btn b-line" href="{MAPS}">Déjanos tu opinión</a></div></div>
    <div class="qs grid3" style="margin-top:30px">
      <blockquote class="card box"><span class="stars">★★★★★</span><p style="font-size:20px;margin:10px 0">“Excelente atención, súper amables las chicas, los envíos los recomiendo 100x100.”</p><cite>Opinión en Google</cite></blockquote>
      <blockquote class="card box"><span class="stars">★★★★★</span><p style="font-size:20px;margin:10px 0">“El local es precioso y encuentras muchísimas cosas latinas, especialmente venezolanas.”</p><cite>Lisseth A., Local Guide</cite></blockquote>
      <blockquote class="card box"><span class="stars">★★★★★</span><p style="font-size:20px;margin:10px 0">“Es muy encantadora la dueña, súper amable, servicial, ¡y vende unos cafés!”</p><cite>Opinión en Google</cite></blockquote>
    </div>
  </div>
</section>
{VISIT}''')

# ---------- ENVÍO DE DINERO ----------
page("envios-de-dinero.html", "Envío de dinero en Aranjuez · Western Union, MoneyGram y Ria · RK Market",
 "Envía o recoge dinero en Aranjuez con Western Union, MoneyGram y Ria. Calcula cuánto llega a Colombia, Venezuela, Paraguay, Ecuador y Perú. Calle Stuart 152.",
 "Página de envío de dinero de RK Market en Aranjuez: calculadora de cambio, pasos para enviar y recoger, documentos necesarios, hora en cada país y preguntas frecuentes.",
f'''{phero("Envío de dinero", 'Envía dinero a tu familia <span class="g">hoy mismo.</span>', "Somos agentes de Western Union, MoneyGram y Ria. Calcula cuánto llega, ven con tu documento y en unos minutos está enviado.", "fachada-vertical.jpg", "Escaparate de RK Market con Western Union, MoneyGram y Ria", '<a class="btn b-dark" href="#calculadora">Calcular envío</a>' + wabtn("Hola RK Market, quiero hacer un envío de dinero. ¿Cuál es el cambio de hoy?", "Preguntar el cambio"))}
{TICKER}
<section id="calculadora">
  <div class="wrap grid2" style="align-items:start">
    <div>
      <h2>Calcula tu envío</h2>
      <p class="lead">Elige el país y la cantidad. Puedes calcular lo que envías o lo que quieres que reciban.</p>
      <div class="sect" style="margin-top:36px"><h3 style="font-size:26px">Enviar en 3 pasos</h3>
      <div class="steps"><div><i>1</i><div><b>Calcula y pregúntanos</b><p>Te confirmamos el cambio y la comisión de cada plataforma.</p></div></div>
      <div><i>2</i><div><b>Ven con tu documento</b><p>DNI, NIE o pasaporte en vigor y los datos de quien recibe.</p></div></div>
      <div><i>3</i><div><b>Recibe tu comprobante</b><p>Con el número de envío que tu familia necesita para cobrar.</p></div></div></div></div>
    </div>
    {CALC}
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap grid3">
    <div class="card box">{ic("id")}<h3>Qué traer para enviar</h3><ul class="check"><li>Tu DNI, NIE o pasaporte en vigor</li><li>Nombre y apellidos de quien recibe, tal como aparecen en su documento</li><li>País y ciudad de destino</li><li>Para depósito en cuenta: banco y número de cuenta</li></ul></div>
    <div class="card box">{ic("money")}<h3>Qué traer para cobrar</h3><ul class="check"><li>Tu documento de identidad en vigor</li><li>El número de envío o referencia (MTCN en Western Union)</li><li>El nombre de quien te lo envió y el país de origen</li></ul></div>
    <div class="card box">{ic("clock")}<h3>Horario amplio</h3><p style="margin-top:8px">De lunes a sábado de 9:30 a 22:00 y domingos de 15:00 a 22:00. <b class="status"></b></p></div>
  </div>
</section>
<section id="tu-pais" style="padding-top:0">
  <div class="wrap">
    <h2>Hora y cambio <span class="g">en tu país.</span></h2>
    <p class="lead">Mira qué hora es allí antes de avisar a tu familia de que el envío está listo.</p>
    <div class="ctabs" id="ctabs" role="tablist"></div>
    <div class="cgrid"><div class="card now" id="now"></div><div class="card prods"><div class="ptop"><h3 id="ptitle">Productos</h3><a class="btn b-line sm" id="seeAll" href="productos.html">Ver todo</a></div><div class="mini" id="mini"></div></div></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap"><h2 style="margin-bottom:24px">Preguntas frecuentes</h2>
  {faq([
   ("¿El cambio de la calculadora es el que me vais a aplicar?", "Mostramos el cambio de cada plataforma (Western Union, Ria y MoneyGram) y su comisión fija, que es la misma envíes 100 € o 1.000 €. Si alguna aparece como orientativa, es el cambio de mercado y te confirmamos el exacto en tienda. Puedes comparar las tres y elegir la que más te convenga."),
   ("¿Cuánto tarda en llegar?", "Depende de la plataforma y de la forma de cobro. Muchos envíos para recoger en efectivo están disponibles en minutos; los depósitos en cuenta pueden tardar más. Te lo indicamos al hacer el envío."),
   ("¿Puedo enviar a Venezuela en dólares?", "Según la plataforma y el destino, es posible enviar en dólares o en bolívares. Pregúntanos las opciones disponibles ese día."),
   ("¿Puedo cobrar aquí un dinero que me envían?", "Sí. Ven con tu documento de identidad y el número de envío o referencia."),
   ("¿Necesito cita?", "No. Ven en nuestro horario; si quieres, escríbenos antes por WhatsApp y te adelantamos el cambio."),
  ])}</div>
</section>''')

# ---------- PAQUETERÍA ----------
page("paqueteria.html", "Paquetería en Aranjuez · Envíos a Latinoamérica y punto de recogida · RK Market",
 "Envía paquetes a Latinoamérica desde Aranjuez y recoge o devuelve tus pedidos de Amazon, InPost, GLS y Wallapop en RK Market, Calle Stuart 152.",
 "Página de paquetería de RK Market: formulario para pedir presupuesto de envío a Latinoamérica por WhatsApp, información del punto de recogida y devoluciones, enlaces de seguimiento y consejos.",
f'''{phero("Paquetería", 'Tus paquetes, <span class="g">a casa y desde casa.</span>', "Somos punto Amazon Hub: recoge aquí tus pedidos de Amazon. También enviamos paquetes a Latinoamérica y somos punto InPost, GLS y Wallapop.", "inpost.jpg", "Taquillas InPost dentro de RK Market", '<a class="btn b-dark" href="#amazon">¿Ya llegó mi paquete?</a><a class="btn b-line" href="#presupuesto">Enviar un paquete</a>')}
<section id="amazon">
  <div class="wrap">
    <h2>¿Tienes un pedido <span class="g">de Amazon?</span></h2>
    <p class="lead">Somos punto Amazon Hub en Aranjuez. Pregúntanos lo que necesites por WhatsApp: elige una opción, rellena dos datos y te sale el mensaje ya escrito.</p>
    <div class="qa" role="tablist" aria-label="¿Qué necesitas?">
      <button role="tab" aria-selected="true" data-qa="llego">{ic("box")}<b>¿Ya llegó mi paquete?</b><small>Te lo miramos</small></button>
      <button role="tab" aria-selected="false" data-qa="hora">{ic("clock")}<b>¿A qué hora paso?</b><small>Te lo dejamos listo</small></button>
      <button role="tab" aria-selected="false" data-qa="casa">{ic("truck")}<b>Tráemelo a casa</b><small>Entrega en Aranjuez</small></button>
      <button role="tab" aria-selected="false" data-qa="otro">{ic("id")}<b>Lo recoge otra persona</b><small>Avísanos antes</small></button>
    </div>
    <div class="qapanes">
      <form class="card box fgrid" data-qp="llego" data-wa="Hola RK Market, ¿ya llegó mi paquete?">
        <label>Empresa<select data-l="Empresa"><option>Amazon</option><option>InPost</option><option>GLS</option><option>Wallapop</option><option>Otra</option></select></label>
        <label>Número de pedido o de seguimiento<input data-l="Número" required placeholder="Ej.: 405-1234567-1234567"></label>
        <label class="full">Nombre que aparece en el paquete<input data-l="A nombre de" required placeholder="Nombre y apellido"></label>
        <button class="btn b-wa full" type="submit"><svg><use href="#wa"/></svg>Preguntar si ha llegado</button>
        <p class="fmsg full">Te contestamos en cuanto lo miremos. Si tu app de Amazon ya dice "Listo para recoger", puedes venir directamente con el código.</p>
      </form>
      <form class="card box fgrid" data-qp="hora" hidden data-wa="Hola RK Market, quiero pasar a recoger mi paquete:">
        <p class="full hnow">Hoy abrimos: <b class="status">L–S 9:30–22:00 · D 15:00–22:00</b></p>
        <label>Día<select data-l="Día"><option>Hoy</option><option>Mañana</option></select></label>
        <label>Hora aproximada<input data-l="Hora" type="time" required min="09:30" max="22:00" value="18:00"></label>
        <label class="full">Número de pedido o nombre<input data-l="Pedido" required placeholder="Para tenerlo preparado"></label>
        <button class="btn b-wa full" type="submit"><svg><use href="#wa"/></svg>Avisar de que paso</button>
        <p class="fmsg full">Te lo tenemos preparado en el mostrador para que no esperes.</p>
      </form>
      <form class="card box fgrid" data-qp="casa" hidden data-wa="Hola RK Market, ¿me podéis llevar mi paquete a casa?">
        <label>Número de pedido o de seguimiento<input data-l="Pedido" required></label>
        <label>Cuándo te viene mejor<select data-l="Franja"><option>Por la mañana</option><option>Por la tarde</option><option>Por la noche</option></select></label>
        <label class="full">Dirección en Aranjuez<input data-l="Dirección" required placeholder="Calle, número, piso"></label>
        <label class="full">Tu nombre<input data-l="Nombre" required></label>
        <button class="btn b-wa full" type="submit"><svg><use href="#wa"/></svg>Pedir la entrega</button>
        <p class="fmsg full">Te confirmamos por WhatsApp si podemos llevarlo, cuándo y el precio.</p>
      </form>
      <form class="card box fgrid" data-qp="otro" hidden data-wa="Hola RK Market, mi paquete lo va a recoger otra persona:">
        <label>Número de pedido o de seguimiento<input data-l="Pedido" required></label>
        <label>A nombre de<input data-l="Titular" required placeholder="Tu nombre"></label>
        <label class="full">Quién lo recoge<input data-l="Lo recoge" required placeholder="Nombre de la persona"></label>
        <button class="btn b-wa full" type="submit"><svg><use href="#wa"/></svg>Avisar a la tienda</button>
        <p class="fmsg full">Dale también el código de recogida. Puede que le pidamos su documento de identidad.</p>
      </form>
    </div>
    <div class="card box amzhow">
      <h3>Cómo elegir RK Market al comprar en Amazon</h3>
      <div class="steps row"><div><i>1</i><div><b>Al pagar</b><p>Pulsa "Cambiar" en la dirección de envío.</p></div></div><div><i>2</i><div><b>Busca un punto de recogida</b><p>Escribe "Aranjuez" o el código postal 28300.</p></div></div><div><i>3</i><div><b>Elige RK Market</b><p>Cuando llegue te mandan un código. Recógelo con ese código.</p></div></div></div>
    </div>
  </div>
</section>
<section id="presupuesto" style="padding-top:0">
  <div class="wrap grid2" style="align-items:start">
    <div>
      <h2>Envía un paquete a <span class="g">Latinoamérica</span></h2>
      <p class="lead">Rellena estos datos y te mandamos el precio y el plazo por WhatsApp. Sin compromiso.</p>
      <div class="sect" style="margin-top:32px"><h3 style="font-size:24px">Consejos para tu envío</h3>
      <ul class="check"><li>Trae la caja abierta para poder revisar el contenido</li><li>Ten a mano nombre, dirección y teléfono de quien recibe</li><li>Pésalo en casa si puedes: así el presupuesto es más exacto</li></ul>
      <ul class="check no"><li>No se pueden enviar productos inflamables, dinero ni objetos prohibidos por el país de destino. Pregúntanos si tienes dudas.</li></ul></div>
    </div>
    <form class="card box fgrid" data-wa="Hola RK Market, quiero presupuesto para enviar un paquete:">
      <label>País de destino<select data-l="País"><option>Colombia</option><option>Venezuela</option><option>Perú</option><option>Ecuador</option><option>Paraguay</option><option>Honduras</option><option>Nicaragua</option><option>Marruecos</option><option>Otro</option></select></label>
      <label>Ciudad<input data-l="Ciudad" placeholder="Ej.: Medellín"></label>
      <label>Peso aproximado (kg)<input data-l="Peso (kg)" type="number" min="0" step="0.5" inputmode="decimal" placeholder="Ej.: 5"></label>
      <label>Medidas (cm)<input data-l="Medidas" placeholder="Ej.: 40 × 30 × 20"></label>
      <label class="full">¿Qué contiene?<input data-l="Contenido" placeholder="Ej.: ropa y alimentos envasados"></label>
      <label class="full">Tu nombre<input data-l="Nombre" placeholder="Para saber a quién responder"></label>
      <button class="btn b-wa full" type="submit"><svg><use href="#wa"/></svg>Pedir presupuesto por WhatsApp</button>
      <p class="fmsg full">Se abre WhatsApp con el mensaje listo para el 653 40 79 66.</p>
    </form>
  </div>
</section>
<section id="recogida" style="padding-top:0">
  <div class="wrap">
    <h2>Punto de <span class="g">recogida y devoluciones</span></h2>
    <p class="lead">Elige RK Market como punto de entrega al comprar online y recógelo cuando te venga bien, también los domingos por la tarde.</p>
    <div class="grid3" style="margin-top:32px">
      <div class="card box">{ic("locker")}<h3>Taquilla InPost</h3><p>Abre tu taquilla con el código o el QR que te llega al móvil.</p><div class="links"><a href="https://inpost.es">Seguir un envío InPost <span>→</span></a></div></div>
      <div class="card box">{ic("box")}<h3>Recogida en mostrador</h3><p>Trae tu código de recogida y tu documento de identidad.</p><div class="links"><a href="https://www.amazon.es/gp/css/order-history">Mis pedidos de Amazon <span>→</span></a><a href="https://gls-group.com/ES/es/">Seguir un envío GLS <span>→</span></a></div></div>
      <div class="card box">{ic("truck")}<h3>Devoluciones y Wallapop</h3><p>Trae el paquete cerrado y la etiqueta o el código QR de la devolución o del envío.</p><div class="links"><a href="https://es.wallapop.com">Wallapop <span>→</span></a></div></div>
    </div>
  </div>
</section>
<section style="padding-top:0"><div class="wrap">{faq([
 ("¿Cuánto tiempo guardáis un paquete?", "Depende de la empresa de transporte. Normalmente tienes varios días; el plazo aparece en el aviso que recibes."),
 ("¿Puede recogerlo otra persona?", "Sí, si tiene el código de recogida y, cuando la empresa lo pide, una autorización y tu documento. Avísanos antes con el botón «Lo recoge otra persona»."),
 ("¿Hacéis entregas a domicilio?", "Pregúntanos con el botón «Tráemelo a casa» y te decimos si podemos llevarlo, cuándo y el precio."),
 ("¿Cuánto cuesta enviar una caja a Latinoamérica?", "Depende del país, el peso y las medidas. Pídenos presupuesto con el formulario y te respondemos por WhatsApp."),
])}</div></section>''')

# ---------- PRODUCTOS ----------
page("productos.html", "Productos latinos en Aranjuez · RK Market",
 "Productos de Venezuela, Colombia, Perú, Paraguay, Ecuador y más en Aranjuez: harinas, maltas, refrescos, café, dulces, salsas, quesos y congelados. Haz tu lista y recógela en RK Market.",
 "Catálogo de productos latinos de RK Market con filtros por país y por categoría, buscador, ficha de cada producto y una lista de la compra que se envía por WhatsApp para recoger en tienda.",
f'''<section class="phero" style="padding-bottom:0"><i class="aura a1"></i>
  <div class="wrap" style="grid-template-columns:minmax(0,1fr)">
    <div><div class="crumbs"><a href="index.html">Inicio</a> / Productos</div><h1>Productos de <span class="g">tu tierra.</span></h1>
    <p class="lead">Haz tu lista, mándanosla por WhatsApp y te la preparamos para recoger. Si no ves algo, pregúntanos: tenemos mucho más en tienda.</p></div>
  </div>
</section>
<section style="padding-top:36px">
  <div class="wrap">
    <label class="search" style="max-width:560px;background:var(--card)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg><input id="q" placeholder="Busca: malta, harina, ají, yerba…" aria-label="Buscar producto"></label>
    <div class="filters" id="filters" role="tablist" aria-label="Filtrar por país"></div>
    <div class="cats" id="cats" aria-label="Filtrar por categoría"></div>
    <p class="count" id="count"></p>
    <div class="cat" id="cat"></div>
    <div class="more" id="more"></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap order">
    <div><h2>¿No lo encuentras? <span class="g">Te lo buscamos.</span></h2><p class="lead">Dinos qué echas de menos y te avisamos cuando llegue.</p></div>
    <form class="card box" data-wa="Hola RK Market, busco un producto:" style="display:grid;gap:14px">
      <label>Producto<input data-l="Producto" required placeholder="Ej.: Harina P.A.N. blanca 1 kg"></label>
      <label>Cantidad<input data-l="Cantidad" type="number" min="1" value="1" inputmode="numeric"></label>
      <label>Tu nombre<input data-l="Nombre" placeholder="Para saber a quién responder"></label>
      <button class="btn b-wa" type="submit"><svg><use href="#wa"/></svg>Enviar por WhatsApp</button>
      <p class="fmsg">Se abre WhatsApp con el mensaje listo.</p>
    </form>
  </div>
</section>''')

# ---------- CAFETERÍA ----------
CARTA = [("Café solo", ""), ("Cortado", ""), ("Café con leche", ""), ("Café para llevar", "En vaso, para el camino"),
         ("Chocolate caliente", ""), ("Infusiones", ""), ("Refrescos y maltas latinas", "Inca Kola, Pony Malta, Maltín, Frescolita…"),
         ("Bollería y dulces", "Según el día")]
carta = "".join(f'<li><span>{n}{f"<small>{d}</small>" if d else ""}</span><b>Precio en tienda</b></li>' for n, d in CARTA)
page("cafeteria.html", "Cafetería en Aranjuez · RK Market",
 "Cafetería en RK Market Aranjuez: café recién hecho, chocolate, refrescos y maltas latinas. Abierto de lunes a sábado de 9:30 a 22:00 y domingos de 15:00 a 22:00.",
 "Página de la cafetería de RK Market con fotos de la barra, la carta de bebidas, un botón para pedir el café por WhatsApp y recogerlo listo, y horario.",
f'''{phero("Cafetería", 'Un buen café <span class="g">mientras esperas.</span>', "Haz tu envío o imprime tus papeles con un café recién hecho. Nuestros clientes lo dicen en las reseñas.", "cafe-1.jpg", "Barra de la cafetería de RK Market", wabtn("Hola RK Market, quiero pedir un café para recoger.", "Pedir para recoger"))}
<section>
  <div class="wrap grid2" style="align-items:start">
    <div class="card box"><h2 style="font-size:34px;margin-bottom:10px">La carta</h2><ul class="menu-list">{carta}</ul></div>
    <div style="display:grid;gap:16px">
      <div class="card ph" style="min-height:320px"><img src="img/cafe-2.jpg" alt="Zona de cafetería" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
      <div class="card box">{ic("cup")}<h3>Pide y recoge</h3><p>Escríbenos por WhatsApp y te lo tenemos listo cuando llegues.</p></div>
    </div>
  </div>
</section>''')

# ---------- COPISTERÍA ----------
page("copisteria.html", "Copistería en Aranjuez · Impresión, fotocopias y currículums · RK Market",
 "Copistería en Aranjuez: impresión a color y en blanco y negro, fotocopias, escaneos, plastificados y currículums. Envía tu archivo por WhatsApp y recógelo impreso. RK Market, Calle Stuart 152.",
 "Página de la copistería de RK Market: servicios de impresión, fotocopias, escaneo, plastificado y currículum, con un formulario para encargar una impresión por WhatsApp y recogerla lista.",
f'''{phero("Copistería", 'Imprime desde tu móvil <span class="g">y recógelo listo.</span>', "Mándanos el archivo por WhatsApp, dinos cuántas copias y cómo las quieres, y te avisamos cuando esté impreso.", "copisteria.jpg", "Fotocopiadoras de la copistería de RK Market", '<a class="btn b-dark" href="#encargo">Encargar impresión</a>')}
<section>
  <div class="wrap">
    <div class="grid3">
      <div class="card box">{ic("print")}<h3>Impresión</h3><p>A color y en blanco y negro, a una o dos caras.</p></div>
      <div class="card box">{ic("doc")}<h3>Fotocopias</h3><p>De documentos, DNI, NIE, pasaporte y más.</p></div>
      <div class="card box">{ic("scan")}<h3>Escaneos</h3><p>Escaneamos tus papeles y te los enviamos.</p></div>
      <div class="card box">{ic("id")}<h3>Plastificados</h3><p>Protege documentos, carnés y fotos.</p></div>
      <div class="card box">{ic("star")}<h3>Currículums</h3><p>Te ayudamos a hacer o actualizar tu currículum y te lo imprimimos.</p></div>
      <div class="card box">{ic("clock")}<h3>Al momento</h3><p>La mayoría de trabajos te los hacemos mientras esperas.</p></div>
    </div>
  </div>
</section>
<section id="encargo" style="padding-top:0">
  <div class="wrap grid2" style="align-items:start">
    <div><h2>Encarga tu <span class="g">impresión</span></h2><p class="lead">Rellena esto, se abre WhatsApp y nos adjuntas el archivo (PDF, Word o foto) en el mismo chat.</p>
    <div class="steps"><div><i>1</i><div><b>Rellena el encargo</b><p>Copias, color y tamaño.</p></div></div><div><i>2</i><div><b>Adjunta el archivo en WhatsApp</b><p>En la misma conversación.</p></div></div><div><i>3</i><div><b>Te avisamos y lo recoges</b><p>Pagas al recoger.</p></div></div></div></div>
    <form class="card box fgrid" data-wa="Hola RK Market, quiero imprimir (adjunto el archivo):">
      <label>Número de copias<input data-l="Copias" type="number" min="1" value="1" inputmode="numeric"></label>
      <label>Color<select data-l="Color"><option>Blanco y negro</option><option>Color</option></select></label>
      <label>Caras<select data-l="Caras"><option>Una cara</option><option>Doble cara</option></select></label>
      <label>Tamaño<select data-l="Tamaño"><option>A4</option><option>A3</option><option>Foto</option></select></label>
      <label class="chk full"><input type="checkbox" data-l="Plastificar"> Plastificar</label>
      <label class="full">Tu nombre<input data-l="Nombre" placeholder="Para saber a quién avisar"></label>
      <button class="btn b-wa full" type="submit"><svg><use href="#wa"/></svg>Enviar encargo por WhatsApp</button>
      <p class="fmsg full">Recuerda adjuntar el archivo en el chat.</p>
    </form>
  </div>
</section>''')

# ---------- RECARGAS ----------
page("recargas.html", "Recargas y tarjetas SIM en Aranjuez · DIGI · RK Market",
 "Recarga tu móvil online con bono de internet, de todos los operadores de España. SIM DIGI y tarjetas regalo en RK Market, Calle Stuart 152, Aranjuez.",
 "Página de recargas de RK Market: recarga online con bono o saldo, y tarjetas SIM DIGI y tarjetas regalo en la tienda.",
f'''{phero("Recargas y SIM", 'Tu móvil, <span class="g">siempre con internet.</span>', "Recarga tu bono de cualquier operador de España desde aquí, sin venir, o en la tienda. También tarjetas SIM DIGI y tarjetas regalo.", "fachada.jpg", "Fachada de RK Market en la Calle Stuart", '<a class="btn b-dark" href="#online">Recargar ahora</a><a class="btn b-line" href="#sim">Comprar una SIM</a>')}
<section id="online" class="rc-sec">
  <div class="wrap">
    <div class="rc-intro">
      <span class="rc-kicker"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>RK Pay · Recarga online</span>
      <h2>Recarga tu móvil <span class="g">en 1 minuto.</span></h2>
      <p class="lead">Pagas aquí con Bizum o tarjeta, nosotros hacemos la recarga y te avisamos por WhatsApp. Todos los operadores de España.</p>
      <ul class="rc-trust"><li>Pago seguro del banco</li><li>Aviso por WhatsApp</li><li>Si no se hace, te devolvemos todo</li></ul>
    </div>
    <div class="rc-app">
      <div class="rc-bar">
        <span class="rc-brand"><img src="img/logo.png" alt="" width="30" height="30">RK Pay</span>
        <ol class="rc-stepper" id="rcStepper" aria-label="Pasos"><li data-s="op">Operador</li><li data-s="num">Número</li><li data-s="imp">Bono</li><li data-s="pay">Pagar</li></ol>
        <span class="rc-lock"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>Seguro</span>
      </div>
      <p class="demo-note" role="note"><b>Modo demostración:</b> pruébalo entero; el pago es simulado y no se cobra nada.</p>
    <form class="rc" id="rcForm" novalidate>
      <div class="rc-main">
        <fieldset class="rc-f"><legend><i>1</i>Operador</legend>
          <div class="rc-ops" id="rcOps" role="group" aria-label="Operador"></div>
          <label id="rcOtroW" hidden>¿Qué operador?<input id="rcOtro" autocomplete="off"></label>
          <p class="rc-err" data-err="op" hidden></p>
        </fieldset>
        <fieldset class="rc-f"><legend><i>2</i>Número a recargar</legend>
          <div class="fgrid">
            <label>Número<span class="rc-tel"><b id="rcPre">+34</b><input id="rcNum" inputmode="tel" autocomplete="off"></span><span class="rc-err" data-err="num" hidden></span></label>
            <label>Repite el número<span class="rc-tel"><b>✓</b><input id="rcNum2" inputmode="tel" autocomplete="off" onpaste="return false"></span><span class="rc-err" data-err="num2" hidden></span></label>
          </div>
          <p class="rc-hint">Revísalo bien: una recarga hecha a un número equivocado no se puede deshacer.</p>
        </fieldset>
        <fieldset class="rc-f"><legend><i>3</i>Elige tu bono</legend>
          <div class="rc-tipo" id="rcTipo" role="group" aria-label="Bono o saldo"><button type="button" data-t="bono" aria-pressed="true"><b>Bono</b><small>Internet y llamadas</small></button><button type="button" data-t="saldo" aria-pressed="false"><b>Solo saldo</b><small>Dinero en la línea, sin internet</small></button></div>
          <div class="rc-info" id="rcInfoBono"><b>¿Saldo o bono?</b> El <b>bono</b> es lo que te da internet (GB) y llamadas durante 28 o 30 días. El <b>saldo</b> es solo dinero en tu línea: si recargas saldo y no activas un bono, <b>te quedas sin internet</b>. Con el bono, pagas su precio y te lo dejamos activado.</div>
          <div class="rc-bonos" id="rcBonos" role="group" aria-label="Bonos del operador"></div>
          <p class="rc-hint" id="rcBonosHint">Elige primero el operador para ver sus bonos.</p>
          <label id="rcBonoW" hidden>¿Qué bono quieres?<input id="rcBono" placeholder="Ej.: bono de 15 € con 100 GB"><span class="rc-err" data-err="bono" hidden></span></label>
          <div class="rc-warn" id="rcWarn" hidden>⚠️ <b>Ojo: el saldo solo no te da internet.</b> Para tener datos tendrás que activar un bono con ese saldo (en la app de tu operador o llamando a su número). Si lo que quieres es internet, elige <button type="button" class="rc-link" data-t="bono">Bono</button>.</div>
          <div id="rcAmtW">
            <div class="rc-amts" id="rcImps" role="group" aria-label="Importe"></div>
            <label class="rc-other">Otro importe (€)<input id="rcImp" type="number" inputmode="decimal" step="1" placeholder="Ej.: 12"></label>
          </div>
          <p class="rc-err" data-err="imp" hidden></p>
          <p class="rc-fecha" id="rcFecha"></p>
        </fieldset>
        <fieldset class="rc-f"><legend><i>4</i>Tus datos para avisarte</legend>
          <div class="fgrid">
            <label>Tu nombre<input id="rcNom" autocomplete="given-name"><span class="rc-err" data-err="nom" hidden></span></label>
            <label>Tu WhatsApp<input id="rcTel" inputmode="tel" autocomplete="tel" placeholder="Te mandamos ahí la confirmación"><span class="rc-err" data-err="tel" hidden></span></label>
          </div>
        </fieldset>
      </div>
      <aside class="rc-sum" aria-label="Resumen">
        <h3>Tu recarga</h3>
        <dl><div><dt>Operador</dt><dd id="sOp">—</dd></div><div><dt>Número</dt><dd id="sNum">—</dd></div><div><dt>Recarga</dt><dd id="sTipo">Saldo</dd></div><div><dt>Importe</dt><dd id="sImp">—</dd></div><div><dt>Gastos de gestión</dt><dd id="sCom">—</dd></div><div class="tot"><dt>Total a pagar</dt><dd id="sTot">—</dd></div></dl>
        <label class="chk"><input type="checkbox" id="rcAcepto"><span>He leído y acepto las <a href="condiciones.html" target="_blank">condiciones de venta</a> y la <a href="privacidad.html" target="_blank">política de privacidad</a>.</span></label>
        <p class="rc-err" data-err="acepto" hidden></p>
        <label class="chk"><input type="checkbox" id="rcYa"><span>Pido que hagáis la recarga en cuanto se reciba el pago. Sé que, una vez hecha, <b>pierdo el derecho de desistimiento</b> (art. 103 a de la Ley de Consumidores).</span></label>
        <p class="rc-err" data-err="ya" hidden></p>
        <button class="rc-pay" id="rcPay" type="submit">Pagar</button>
        <div class="rc-marks" aria-label="Formas de pago"><span class="pm bizum">bizum</span><span class="pm visa">VISA</span><span class="pm mc"><i></i><i></i></span><span class="pm apay">Apple Pay</span><span class="pm gpay">G Pay</span></div>
        <p class="rc-secure"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M12 3 4 6v6c0 5 3.4 8.4 8 9 4.6-.6 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>Pago protegido por la pasarela de BBVA (Redsys) con verificación de tu banco. No vemos los datos de tu tarjeta.</p>
      </aside>
    </form>
    </div>
  </div>
</section>
<dialog class="rc-dlg" id="rcDlg" aria-label="Pago">
  <div data-v="pg">
    <p class="demo-tag">Pasarela de prueba · no se cobra nada</p>
    <h3>Pagar <span id="pgAmt"></span></h3>
    <p class="muted">Referencia <b id="pgRef"></b> · RK Market</p>
    <div class="pg-m"><span>Bizum</span><span>Tarjeta</span><span>Apple Pay / Google Pay</span></div>
    <p class="muted">En la web real aquí se abre la página segura del banco y confirmas con tu app.</p>
    <div class="ctas"><button class="btn b-dark" data-act="ok">Simular pago aceptado</button><button class="btn b-line" data-act="ko">Simular pago rechazado</button></div>
  </div>
  <div data-v="ko" hidden>
    <h3>El pago no se ha completado</h3>
    <p class="muted">No se ha cobrado nada y no haremos la recarga. Puedes intentarlo de nuevo o escribirnos.</p>
    <div class="ctas"><button class="btn b-dark" data-act="retry">Intentar otra vez</button><button class="btn b-line" data-act="close">Cerrar</button></div>
  </div>
  <div data-v="ok" hidden>
    <div class="rc-ok"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>
    <h3>¡Pago recibido!</h3>
    <p class="muted">Pedido <b id="okId"></b>. <span id="okWhen"></span></p>
    <ol class="rc-steps" id="okSteps"></ol>
    <details class="rc-shop"><summary>Así le llega el aviso a la tienda</summary><pre id="okShop"></pre><a class="btn b-wa sm" id="okShopWa" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Probar el aviso por WhatsApp</a></details>
    <div class="ctas"><button class="btn b-line" data-act="done">Simular: la tienda marca la recarga como hecha</button></div>
    <div id="okClient" hidden><p class="muted">Mensaje que recibe el cliente:</p><pre id="okClientTxt"></pre></div>
    <div class="ctas"><button class="btn b-dark" data-act="close">Cerrar</button></div>
  </div>
</dialog>
<section id="sim" style="padding-top:0">
  <div class="wrap">
    <h2>Tarjetas SIM <span class="g">y tarjetas regalo</span></h2>
    <p class="lead">Estas se compran en la tienda. Te contamos qué traer para que lo hagas en un solo viaje.</p>
    <div class="grid3" style="margin-top:28px">
      <div class="card box">{ic("sim")}<h3>Tarjeta SIM DIGI</h3><ul class="check"><li>Trae tu DNI, NIE o pasaporte en vigor</li><li>Te la activamos en el momento</li><li>Si quieres conservar tu número, trae también los datos de tu compañía actual</li></ul></div>
      <div class="card box">{ic("gift")}<h3>Tarjetas regalo</h3><p>Tarjetas regalo y prepago para tus plataformas favoritas. Pregúntanos cuáles tenemos hoy.</p></div>
      <div class="card box">{ic("phone")}<h3>Recarga en la tienda</h3><p>Si prefieres venir, te hacemos la recarga en el mostrador al momento, de cualquier operador de España.</p></div>
    </div>
    <div class="ctas" style="margin-top:22px"><a class="btn b-dark" href="{DIR}">Cómo llegar</a>{wabtn("Hola RK Market, ¿tenéis tarjetas SIM o tarjetas regalo disponibles?", "Preguntar disponibilidad")}</div>
  </div>
</section>''')
print("ok")
# script de recarga online solo en su página
_r = open("recargas.html", encoding="utf-8").read()
if "recarga.js" not in _r:
    _r = _r.replace('<script src="site.js"></script>', '<script src="site.js"></script>\n<script src="recarga.js"></script>')
    open("recargas.html", "w", encoding="utf-8").write(_r)

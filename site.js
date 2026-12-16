/* RK Market: código común a todas las páginas */
{
const $=id=>document.getElementById(id);
const C=RK.countries,R={...RK.rates};let upd=new Date(RK.ratesDate),isLive=false;
const wa=t=>`https://wa.me/${RK.wa}?text=${encodeURIComponent(t)}`;
const nf=(v,d)=>new Intl.NumberFormat('es-ES',{maximumFractionDigits:d}).format(v);
const big=c=>R[c]>100,rf=c=>nf(R[c],big(c)?0:4);
const tfmt=(tz,s)=>new Intl.DateTimeFormat('es-ES',s?{timeZone:tz,hour:'2-digit',minute:'2-digit',second:'2-digit'}:{timeZone:tz,hour:'2-digit',minute:'2-digit'}).format(new Date());
const flag=c=>C.some(x=>x.c===c)?`<i class="flag" data-c="${c}" aria-hidden="true"></i>`:'';
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc=s=>String(s).replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
const slug=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
const P=RK.products.map(([c,cat,n,s,img,top])=>({id:slug(n),c,cat,n,s,img,top}));
const cname=p=>p.c==='OT'?(p.s.split(' · ')[1]||'Latinoamérica'):C.find(x=>x.c===p.c).n;
const sub=p=>p.s.split(' · ')[0];

/* menú móvil */
const mb=$('menuBtn');if(mb)mb.onclick=()=>{const o=document.body.classList.toggle('menu');mb.setAttribute('aria-expanded',o)};
document.querySelectorAll('.mainnav a').forEach(a=>{if(location.pathname.endsWith(a.getAttribute('href'))||(a.getAttribute('href')==='index.html'&&/\/$/.test(location.pathname)))a.setAttribute('aria-current','page')});

/* abierto / cerrado */
const days=['Domingo','Lunes','Martes','Miércoles','Jueves','Viernes','Sábado'],open=d=>d?[9.5,22]:[15,22];
const fmt=h=>`${Math.floor(h)}:${h%1?'30':'00'}`;
const now=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Madrid'})),today=now.getDay(),hh=now.getHours()+now.getMinutes()/60,[a0,b0]=open(today);
const isOpen=hh>=a0&&hh<b0,nd=hh<a0?today:(today+1)%7,when=hh<a0?'hoy':'mañana';
document.querySelectorAll('.pulse').forEach(e=>e.classList.toggle('on',isOpen));
document.querySelectorAll('.status').forEach(e=>e.textContent=isOpen?`Abierto ahora · hasta las ${fmt(b0)}`:`Cerrado · abrimos ${when} a las ${fmt(open(nd)[0])}`);
if($('hours'))$('hours').innerHTML=[1,2,3,4,5,6,0].map(d=>`<tr class="${d===today?'today':''}"><td>${days[d]}</td><td>${fmt(open(d)[0])} – ${fmt(open(d)[1])}</td></tr>`).join('');
if($('left')){const m=Math.round((b0-hh)*60);$('left').textContent=isOpen?`Abierto ahora. Cerramos en ${Math.floor(m/60)} h ${m%60} min.`:`Ahora estamos cerrados. Abrimos ${when} a las ${fmt(open(nd)[0])}.`}

/* capas comunes: lista, ficha de producto, cookies */
document.body.insertAdjacentHTML('beforeend',`
<button class="listbtn" id="listBtn" aria-label="Abrir mi lista"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6 5 3H2"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/></svg>Mi lista<b id="listN">0</b></button>
<a class="fab" href="https://wa.me/${RK.wa}" aria-label="Escríbenos por WhatsApp"><svg><use href="#wa"/></svg><span>WhatsApp</span></a>
<dialog id="dlgList" class="drawer" aria-label="Mi lista de la compra"><div class="dhead"><h3>Mi lista</h3><button class="x" data-close aria-label="Cerrar">✕</button></div><ul class="litems" id="litems"></ul>
<div class="dfoot"><label>Tu nombre (opcional)<input id="lName" placeholder="Para saber a quién preparar el pedido"></label><a class="btn b-wa" id="lSend" href="#"><svg><use href="#wa"/></svg>Enviar lista por WhatsApp</a><button class="btn b-line" id="lClear">Vaciar lista</button><p class="note" style="margin:0">Te confirmamos disponibilidad y precio por WhatsApp. Pagas al recoger.</p></div></dialog>
<dialog id="dlgProd" class="modal" aria-label="Producto"><button class="x" data-close aria-label="Cerrar">✕</button><div id="mBody"></div></dialog>
<div class="cookie" id="cookie" role="region" aria-label="Aviso de cookies" hidden><p><b>Tu privacidad.</b> Solo usamos almacenamiento técnico para recordar tu lista y esta elección. No usamos cookies de publicidad ni de análisis. <a href="cookies.html">Política de cookies</a></p><div class="cbtns"><button class="btn b-line" id="cNo">Rechazar opcionales</button><button class="btn b-dark" id="cYes">Aceptar</button></div></div>`);

let L={};try{L=JSON.parse(localStorage.getItem('rk_list'))||{}}catch(e){}
const saveL=()=>{try{localStorage.setItem('rk_list',JSON.stringify(L))}catch(e){};paintList()};
const ph=p=>`<span class="ph0">${flag(p.c)}<b>${esc(p.n)}</b><small>Foto próximamente</small></span>`;
const pic=p=>{if(!p.img)return ph(p);if(/^https?:/.test(p.img))return ph(p)+`<img src="${p.img}" alt="${esc(p.n)}" loading="lazy" class="ext" referrerpolicy="no-referrer" onload="this.classList.add('ok')" onerror="this.remove()">`;return `<img src="img/p/${p.img}.jpg" alt="${esc(p.n)}" loading="lazy">`};
const card=p=>`<article class="pc${L[p.id]?' on':''}" data-id="${p.id}"><button class="pimg" data-open="${p.id}" aria-label="Ver ${esc(p.n)}">${pic(p)}${p.top?'<i class="badge">Popular</i>':''}</button>
 <div class="pinfo"><span class="cty">${flag(p.c)}${esc(cname(p))}</span><h4>${esc(p.n)}</h4><small>${esc(sub(p))}</small></div>
 <button class="add" data-add="${p.id}">${L[p.id]?'✓ En tu lista':'+ Añadir'}</button></article>`;
function toggle(id){if(L[id])delete L[id];else L[id]=1;saveL();refreshCards(id);const lb=$('listBtn');lb.classList.remove('bump');void lb.offsetWidth;lb.classList.add('bump')}
function refreshCards(id){document.querySelectorAll(`.pc[data-id="${id}"]`).forEach(el=>{el.classList.toggle('on',!!L[id]);el.querySelector('.add').textContent=L[id]?'✓ En tu lista':'+ Añadir'})}
function openProd(id){const p=P.find(x=>x.id===id);
 $('mBody').innerHTML=`<div class="mimg">${pic(p)}</div><div class="mtxt"><span class="cty">${flag(p.c)}${esc(cname(p))} · ${RK.cats[p.cat]}</span><h3>${esc(p.n)}</h3><p>${esc(sub(p))}</p>
 <button class="btn ${L[id]?'b-line':'b-dark'}" data-add="${id}">${L[id]?'✓ En tu lista · quitar':'+ Añadir a mi lista'}</button>
 <a class="btn b-wa" href="${wa(`Hola RK Market, ¿tenéis ${p.n}? ¿A qué precio?`)}"><svg><use href="#wa"/></svg>Preguntar precio</a></div>`;
 if(!$('dlgProd').open)$('dlgProd').showModal()}
function paintList(){const ids=Object.keys(L).filter(id=>P.some(p=>p.id===id));
 $('listN').textContent=ids.reduce((s,id)=>s+L[id],0);$('listBtn').classList.toggle('has',ids.length>0);
 $('litems').innerHTML=ids.length?ids.map(id=>{const p=P.find(x=>x.id===id);return `<li><span class="lim">${p.img?`<img src="img/p/${p.img}.jpg" alt="">`:flag(p.c)}</span><div><b>${esc(p.n)}</b><small>${esc(cname(p))}</small></div><div class="qty"><button data-q="${id}" data-d="-1" aria-label="Quitar uno">−</button><span>${L[id]}</span><button data-q="${id}" data-d="1" aria-label="Añadir uno">+</button></div></li>`}).join(''):'<li class="lempty">Tu lista está vacía. Pulsa «+ Añadir» en cualquier producto.</li>';
 const name=$('lName').value.trim();
 $('lSend').href=wa(`Hola RK Market${name?', soy '+name:''}. Quiero preparar este pedido para recoger:\n`+ids.map(id=>`• ${L[id]} × ${P.find(x=>x.id===id).n}`).join('\n')+'\n¿Lo tenéis? Gracias.');
 $('lSend').classList.toggle('dis',!ids.length)}
document.addEventListener('click',e=>{const a=e.target.closest('[data-add]');if(a){toggle(a.dataset.add);if(a.closest('.modal'))openProd(a.dataset.add);return}
 const o=e.target.closest('[data-open]');if(o)openProd(o.dataset.open);
 if(e.target.closest('[data-close]'))e.target.closest('dialog').close()});
document.querySelectorAll('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d)d.close()}));
$('litems').onclick=e=>{const b=e.target.closest('[data-q]');if(!b)return;const id=b.dataset.q;L[id]=(L[id]||0)+ +b.dataset.d;if(L[id]<=0)delete L[id];saveL();refreshCards(id)};
$('lName').oninput=paintList;
$('lClear').onclick=()=>{const ids=Object.keys(L);L={};saveL();ids.forEach(refreshCards)};
$('listBtn').onclick=()=>$('dlgList').showModal();
paintList();

const ck=$('cookie');
const getC=()=>{try{const v=JSON.parse(localStorage.getItem('rk_consent'));return v&&Date.now()-v.t<31536e6?v:null}catch(e){return null}};
const setC=a=>{try{localStorage.setItem('rk_consent',JSON.stringify({a,t:Date.now()}))}catch(e){};ck.hidden=true;if(a)loadOptional()};
function loadOptional(){/* Aquí se cargarían cookies opcionales (p. ej. analítica) si se añaden en el futuro. */}
const cc=getC();if(!cc)ck.hidden=false;else if(cc.a)loadOptional();
$('cYes').onclick=()=>setC(true);$('cNo').onclick=()=>setC(false);
if($('cfg'))$('cfg').onclick=e=>{e.preventDefault();ck.hidden=false;$('cYes').focus()};

/* formularios que preparan un WhatsApp: <form data-wa="Texto inicial"> con campos que llevan data-l="Etiqueta" */
document.querySelectorAll('form[data-wa]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();
 const lines=[...f.querySelectorAll('[data-l]')].filter(i=>i.type!=='checkbox'||i.checked).map(i=>{const v=i.type==='checkbox'?'sí':i.value.trim();return v?`${i.dataset.l}: ${v}`:''}).filter(Boolean);
 const a=document.createElement('a');a.href=wa(f.dataset.wa+'\n'+lines.join('\n'));a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove();
 const m=f.querySelector('.fmsg');if(m)m.textContent='Listo. Si no se abrió WhatsApp, escríbenos al 653 40 79 66.'}));

/* calculadora de envío: cambio y comisión de cada plataforma (cambio.js) */
const PL=(typeof CAMBIO!=='undefined'&&CAMBIO.plataformas)||[];
/* los cambios de las plataformas solo valen el día en que se escribieron (hora de Madrid) */
const hoyMad=new Intl.DateTimeFormat('es-ES',{timeZone:'Europe/Madrid',day:'2-digit',month:'2-digit',year:'numeric'}).format(new Date());
const fresh=typeof CAMBIO!=='undefined'&&String(CAMBIO.actualizado||'').trim().split(' ')[0].split('/').map(x=>x.padStart(2,'0')).join('/')===hoyMad;
const fee=(pl,c)=>{const f=pl.comision;const v=f&&typeof f==='object'?f[c]:f;return typeof v==='number'?v:null};
const prate=(pl,x)=>{const v=pl.cambio&&pl.cambio[x.c];return v==='no'?'no':fresh&&typeof v==='number'&&v>0?v:null};
const anyRate=x=>PL.some(pl=>typeof prate(pl,x)==='number');
const refRate=x=>{const v=PL.map(pl=>prate(pl,x)).filter(v=>typeof v==='number');return v.length?Math.max(...v):R[x.cur]};
let cur=C[0],mode='send',raf,pi=0;
const eur=v=>v.toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2});
const calcEl=$('ctry');
function quote(pl,x,a){const pr=prate(pl,x);if(pr==='no')return null;const r=pr||R[x.cur],f=fee(pl,x.c);
 return mode==='send'?{r,f,est:!pr,get:a*r,send:a,total:f==null?null:a+f}:{r,f,est:!pr,get:a,send:a/r,total:f==null?null:a/r+f}}
function calc(){if(!calcEl)return;const a=Math.max(0,parseFloat($('amt').value)||0),d=big(cur.cur)?0:2,pl=PL[pi];let msg;
 $('amtCur').textContent=mode==='send'?'€':cur.sym;
 [...$('plat').children].forEach((b,k)=>{const no=prate(PL[k],cur)==='no';b.disabled=no;b.setAttribute('aria-pressed',k===pi)});
 const q=pl?quote(pl,cur,a):{r:R[cur.cur],f:null,est:true,get:mode==='send'?a*R[cur.cur]:a,send:mode==='send'?a:a/R[cur.cur],total:null};
 if(!q){pi=PL.findIndex(p=>prate(p,cur)!=='no');return calc()}
 const nm=pl?pl.nombre:'';
 if(mode==='send'){$('rng').value=Math.min(1000,a);$('outLbl').textContent=q.est?`Referencia de mercado para ${cur.n}`:`Con ${nm} en ${cur.n} reciben`;tween($('outVal'),q.get,d,cur.sym);
  msg=`Hola RK Market, quiero enviar ${nf(a,2)} € a ${cur.n}${nm?' por '+nm:''}. ¿Cuál es el cambio y la comisión de hoy?`}
 else{$('outLbl').textContent=q.est?'Referencia de mercado: enviarías':`Con ${nm} tienes que enviar`;tween($('outVal'),q.send,2,'€');
  msg=`Hola RK Market, quiero que en ${cur.n} reciban ${nf(a,d)} ${cur.cur}${nm?' por '+nm:''}. ¿Cuánto tendría que pagar hoy?`}
 $('outAlt').innerHTML=!q.est&&q.total!=null?`Pagas en total <b>${eur(q.total)} €</b> (${eur(q.send)} € + ${eur(q.f)} € de comisión)`:`${mode==='get'?`Para que reciban ${nf(a,d)} ${cur.cur}. `:''}${q.f!=null?`Comisión de ${nm}: <b>${eur(q.f)} €</b>. `:''}El cambio no es el de ${nm||'las plataformas'}: suele ser algo menor${q.f!=null?'':' y hay que sumar la comisión'}. Pídenos el importe exacto de hoy.`;
 $('rateTxt').textContent=`${q.est?'Mercado':nm}: 1 € = ${nf(q.r,big(cur.cur)?0:4)} ${cur.cur}`;$('calcWa').href=wa(msg);
 $('rateDate').textContent=q.est?(fresh?`${nm} no ha publicado cambio hoy`:'Cambios de las plataformas: pídelos por WhatsApp'):(CAMBIO.actualizado?'Actualizado '+CAMBIO.actualizado:'');
 $('live').textContent=q.est?'Solo orientativo':'Cambio de hoy';$('live').classList.toggle('live',!q.est);
 const rows=PL.map((p,k)=>{const z=quote(p,cur,a);if(!z)return'';return `<button data-k="${k}" aria-pressed="${k===pi}"><span>${esc(p.nombre)}</span><b>${z.est&&anyRate(cur)?'Pregúntanos':mode==='send'?nf(z.get,d)+' '+cur.sym:eur(z.total!=null?z.total:z.send)+' €'}</b><small>${z.est?(anyRate(cur)?'sin cambio publicado hoy':'orientativo'):z.f!=null?'comisión '+eur(z.f)+' €':'comisión: pregúntanos'}</small></button>`}).join('');
 $('cmp').innerHTML=rows&&anyRate(cur)?`<p>${mode==='send'?'Lo que reciben con cada una':'Lo que pagas con cada una'}</p>${rows}`:''}
function tween(el,to,d,suf){cancelAnimationFrame(raf);const from=+el.dataset.v||0,t0=performance.now(),D=reduce?0:450;
 const step=t=>{const k=D?Math.min(1,(t-t0)/D):1,e=1-(1-k)**3;el.textContent=`${nf(from+(to-from)*e,d)} ${suf}`;if(k<1)raf=requestAnimationFrame(step);else el.dataset.v=to};raf=requestAnimationFrame(step)}
if(calcEl){
 calcEl.innerHTML=C.map((x,i)=>`<button data-i="${i}" aria-pressed="${!i}">${flag(x.c)}${x.n}</button>`).join('');
 calcEl.onclick=e=>{const b=e.target.closest('button');if(!b)return;cur=C[+b.dataset.i];[...calcEl.children].forEach(k=>k.setAttribute('aria-pressed',k===b));calc()};
 $('plat').innerHTML=PL.map((p,k)=>`<button data-k="${k}" aria-pressed="${!k}">${esc(p.nombre)}</button>`).join('');
 const pick=e=>{const b=e.target.closest('button');if(!b||b.disabled)return;pi=+b.dataset.k;calc()};$('plat').onclick=pick;$('cmp').onclick=pick;
 const setMode=m=>{if(m===mode)return;mode=m;$('seg').dataset.m=m;$('mSend').setAttribute('aria-pressed',m==='send');$('mGet').setAttribute('aria-pressed',m==='get');
  if(m==='get'){const s=big(cur.cur)?1000:1;$('amt').value=Math.round((parseFloat($('amt').value)||100)*refRate(cur)/s)*s}else $('amt').value=100;calc()};
 $('mSend').onclick=()=>setMode('send');$('mGet').onclick=()=>setMode('get');
 $('quick').innerHTML=[50,100,200,500].map(v=>`<button data-v="${v}">${v} €</button>`).join('');
 $('quick').onclick=e=>{const b=e.target.closest('button');if(!b)return;setMode('send');$('amt').value=b.dataset.v;calc()};
 $('amt').oninput=calc;$('rng').oninput=()=>{setMode('send');$('amt').value=$('rng').value;calc()};
 const q=new URLSearchParams(location.search).get('pais');if(q){const i=C.findIndex(x=>x.c===q);if(i>=0)calcEl.children[i].click()}
}

/* cinta de cambio */
function paintTicker(){if(!$('track'))return;const it=C.map(x=>`<span>${flag(x.c)}${x.n} <b>1 € = ${nf(refRate(x),big(x.cur)?0:4)} ${x.cur}</b><em>${anyRate(x)?'mejor cambio de hoy':'referencia de mercado'}</em></span>`).join('');
 $('track').innerHTML=it+it.replace(/<span>/g,'<span aria-hidden="true">')}

/* hora y cambio por país */
let shown=0;
function diff(tz){const o=z=>{const p=new Intl.DateTimeFormat('en-US',{timeZone:z,hour:'numeric',hourCycle:'h23',day:'numeric'}).formatToParts(new Date());return +p.find(q=>q.type==='day').value*24+ +p.find(q=>q.type==='hour').value};return `${o('Europe/Madrid')-o(tz)} horas menos`}
function showCountry(i){if(!$('ctabs'))return;shown=i;const x=C[i];[...$('ctabs').children].forEach((b,k)=>b.setAttribute('aria-selected',k===i));
 $('now').innerHTML=`<div style="display:flex;align-items:center;gap:12px">${flag(x.c)}<b style="font-size:20px">${x.city}, ${x.n}</b></div><div class="clk" id="clk">${tfmt(x.tz,1)}</div>
 <dl><div><dt>${anyRate(x)?'Mejor cambio de hoy':'Cambio de referencia'}</dt><dd>1 € = ${nf(refRate(x),big(x.cur)?0:4)} ${x.cur}</dd></div><div><dt>Respecto a Aranjuez</dt><dd>${diff(x.tz)}</dd></div></dl>`;
 if($('mini')){$('ptitle').textContent=`Productos de ${x.n}`;const ps=P.filter(p=>p.c===x.c);$('seeAll').href=ps.length?`productos.html?pais=${x.c}`:'productos.html';$('mini').innerHTML=ps.length?ps.sort((a,b)=>!!b.img-!!a.img||b.top-a.top).slice(0,4).map(card).join(''):`<div class="mini-empty"><p>Todavía no tenemos productos de ${x.n} en la web. Pregúntanos qué hay en tienda.</p><a class="btn b-wa" href="${wa(`Hola RK Market, ¿tenéis productos de ${x.n}?`)}"><svg><use href="#wa"/></svg>Preguntar</a></div>`}}
if($('ctabs')){$('ctabs').innerHTML=C.map((x,i)=>`<button role="tab" data-i="${i}" aria-selected="${!i}">${flag(x.c)}${x.n}</button>`).join('');
 $('ctabs').onclick=e=>{const b=e.target.closest('button');if(b)showCountry(+b.dataset.i)};
 $('ctabs').onkeydown=e=>{let j=shown;if(e.key==='ArrowRight')j=(shown+1)%C.length;else if(e.key==='ArrowLeft')j=(shown+C.length-1)%C.length;else return;showCountry(j);$('ctabs').children[j].focus()};
 setInterval(()=>{const c=$('clk');if(c)c.textContent=tfmt(C[shown].tz,1)},1000)}

/* escaparate y destacados */
if($('show')){const loc=P.filter(p=>p.img&&!/^http/.test(p.img));
 /* escaparate variado: alterna países y prioriza los populares */
 const by={};loc.sort((a,b)=>b.top-a.top).forEach(p=>(by[p.c]=by[p.c]||[]).push(p));
 const mix=[];for(let i=0;mix.length<Math.min(40,loc.length);i++){let any=false;for(const k in by){if(by[k][i]){mix.push(by[k][i]);any=true}}if(!any)break}
 const sh=mix.slice(0,40).map(p=>`<button class="sc" data-open="${p.id}" aria-label="Ver ${esc(p.n)}"><img src="img/p/${p.img}.jpg" alt="" loading="lazy" draggable="false"><span>${flag(p.c)}${esc(p.n)}</span></button>`).join('');
 $('show').innerHTML=sh+sh.replace(/class="sc"/g,'class="sc" tabindex="-1" aria-hidden="true"');
 /* se mueve solo, pero se puede arrastrar con el dedo o el ratón y con las flechas */
 const S=$('showS'),still=matchMedia('(prefers-reduced-motion: reduce)').matches;let pos=0,hold=0,last=0,hover=false,drag=null;
 const half=()=>$('show').scrollWidth/2;
 const wrap=()=>{const h=half();if(h<=0)return;if(S.scrollLeft>=h){S.scrollLeft-=h}else if(S.scrollLeft<=0){S.scrollLeft+=h}pos=S.scrollLeft};
 const pause=ms=>{hold=performance.now()+ms};
 S.addEventListener('scroll',()=>{if(Math.abs(S.scrollLeft-pos)>1){wrap();pos=S.scrollLeft}},{passive:true});
 S.addEventListener('touchstart',()=>pause(1e9),{passive:true});
 S.addEventListener('touchend',()=>{pause(2500);setTimeout(wrap,400)},{passive:true});
 S.addEventListener('scrollend',wrap);
 S.addEventListener('wheel',()=>pause(2500),{passive:true});
 S.addEventListener('mouseenter',()=>hover=true);S.addEventListener('mouseleave',()=>{hover=false;drag=null});
 S.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'){drag={x:e.clientX,l:S.scrollLeft,m:false};pause(1e9)}});
 addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x;if(Math.abs(dx)>5)drag.m=true;S.scrollLeft=drag.l-dx;wrap()});
 addEventListener('pointerup',()=>{if(drag){const m=drag.m;drag=null;pause(2500);if(m){S.addEventListener('click',e=>{e.stopPropagation();e.preventDefault()},{capture:true,once:true})}}});
 const step=d=>{pause(4000);const h=half(),dist=Math.min(S.clientWidth*.8,600);if(d<0&&S.scrollLeft<dist+2)S.scrollLeft+=h;else if(d>0&&S.scrollLeft>=h)S.scrollLeft-=h;pos=S.scrollLeft;S.scrollTo({left:S.scrollLeft+d*dist,behavior:'smooth'})};
 $('shPrev').onclick=()=>step(-1);$('shNext').onclick=()=>step(1);
 S.scrollLeft=pos=1;
 const tick=t=>{const dt=Math.min(t-(last||t),50);last=t;
  if(!still&&!hover&&!drag&&t>hold&&!document.hidden){const h=half();pos+=dt*0.035;if(h>0&&pos>=h)pos-=h;S.scrollLeft=pos}
  requestAnimationFrame(tick)};requestAnimationFrame(tick)}
if($('featured'))$('featured').innerHTML=P.filter(p=>p.top&&p.img&&!/^http/.test(p.img)).slice(0,10).map(card).join('');

/* catálogo */
if($('cat')){let fc=new URLSearchParams(location.search).get('pais')||'ALL',fk='ALL',lim=20;
 const F=[['ALL','Todos los países'],...C.filter(x=>P.some(p=>p.c===x.c)).map(x=>[x.c,x.n]),['OT','Otros países']];
 const K=[['ALL','Todo'],...Object.entries(RK.cats)];
 const paintF=()=>{$('filters').innerHTML=F.map(([c,n])=>`<button role="tab" data-f="${c}" aria-selected="${c===fc}">${flag(c)}${n}<em>${c==='ALL'?P.length:P.filter(p=>p.c===c).length}</em></button>`).join('');
  $('cats').innerHTML=K.map(([k,n])=>`<button data-k="${k}" aria-pressed="${k===fk}">${n}</button>`).join('')};
 const paintCat=()=>{const q=norm($('q').value.trim());
  const r=P.filter(p=>(fc==='ALL'||p.c===fc)&&(fk==='ALL'||p.cat===fk)&&(!q||norm(p.n+' '+p.s+' '+cname(p)+' '+RK.cats[p.cat]).includes(q))).sort((a,b)=>!!b.img-!!a.img||b.top-a.top);
  $('count').textContent=`${r.length} producto${r.length===1?'':'s'}`;
  $('more').innerHTML=r.length>lim?`<button class="btn b-line" id="moreB">Ver ${r.length-lim} productos más</button>`:'';
  $('cat').innerHTML=r.length?r.slice(0,lim).map(card).join(''):`<div class="none">No lo vemos aquí, pero seguramente lo tengamos. <a class="btn b-wa sm" href="${wa(`Hola RK Market, ¿tenéis ${$('q').value}?`)}">Preguntar por WhatsApp</a></div>`};
 $('filters').onclick=e=>{const b=e.target.closest('button');if(!b)return;fc=b.dataset.f;lim=20;paintF();paintCat()};
 $('cats').onclick=e=>{const b=e.target.closest('button');if(!b)return;fk=b.dataset.k;lim=20;paintF();paintCat()};
 $('q').oninput=()=>{lim=20;paintCat()};
 $('more').onclick=e=>{if(e.target.closest('#moreB')){lim=999;paintCat()}};
 paintF();paintCat()}

/* cambio en vivo (en el dominio propio) */
function paintRates(){paintTicker();calc();showCountry(shown);document.querySelectorAll('[data-rate]').forEach(e=>e.textContent=rf(e.dataset.rate))}
paintRates();
const ctl=new AbortController();setTimeout(()=>ctl.abort(),6000);
fetch('https://open.er-api.com/v6/latest/EUR',{signal:ctl.signal}).then(r=>r.json()).then(j=>{
 if(j&&j.result==='success'&&j.rates){for(const k in R)if(typeof j.rates[k]==='number')R[k]=j.rates[k];upd=new Date(j.time_last_update_unix*1000);isLive=true;paintRates()}}).catch(()=>{});

/* efectos */
document.querySelectorAll('.spot').forEach(el=>el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();el.style.setProperty('--x',e.clientX-r.left+'px');el.style.setProperty('--y',e.clientY-r.top+'px')}));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.1});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
setTimeout(()=>document.querySelectorAll('.rv').forEach(el=>el.classList.add('in')),2500);
}

/* accesos rápidos (Amazon Hub, etc.): pestañas que muestran su formulario */
document.querySelectorAll('.qa').forEach(q=>{const panes=q.nextElementSibling;
 const go=b=>{[...q.children].forEach(x=>x.setAttribute('aria-selected',x===b));panes.querySelectorAll('[data-qp]').forEach(f=>f.hidden=f.dataset.qp!==b.dataset.qa)};
 q.onclick=e=>{const b=e.target.closest('button');if(b)go(b)};
 const h=location.hash.slice(1),b=q.querySelector(`[data-qa="${h}"]`);if(b)go(b)});

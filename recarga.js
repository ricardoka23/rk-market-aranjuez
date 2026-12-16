/* RK Market: recarga online (página de recargas).
   Con RK.recarga.demo = true el pago es simulado y no se cobra nada.
   Para cobrar de verdad hace falta el TPV virtual de BBVA (Redsys) y un pequeño
   servidor que firme cada pago y reciba el aviso del banco. */
(()=>{
const $=id=>document.getElementById(id);
const CFG=RK.recarga||{demo:true,comision:0,importes:[5,10,15,20,25,30,50],min:5,max:100};
const esc=s=>String(s).replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
const eur=v=>v.toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';
const wa=t=>`https://wa.me/${RK.wa}?text=${encodeURIComponent(t)}`;

/* operadores de España: el móvil tiene 9 cifras y empieza por 6 o 7 */
const PA=[{c:'ES',n:'España',p:'34',len:9,re:/^[67]/,ops:['Movistar','Vodafone','Orange','Yoigo','DIGI','Lebara','Lycamobile','Llamaya','MásMóvil','Simyo','Pepephone']}];
/* color de cada operador para su icono (aproximado) */
const COL={Movistar:'#019df4',Vodafone:'#e60000',Orange:'#ff7900',Yoigo:'#7c2d82',DIGI:'#1d3c8f',Lebara:'#0b2c66',Lycamobile:'#00539f','MásMóvil':'#f5c400',Simyo:'#ff6a00',Pepephone:'#e4003a',Lowi:'#ff4f9a',Jazztel:'#ffb400','Hits Mobile':'#e30613',O2:'#0019a5',Llamaya:'#f39200',Otro:'#6b6b6b'};
const ini=o=>o==='Otro'?'+':o.replace(/[^A-Za-zÁÉÍÓÚÑáéíóúñ0-9 ]/g,'').split(' ').map(w=>w[0]).join('').slice(0,2).toUpperCase();
const BON=RK.bonos||{};
const S={pa:PA[0],op:'',tipo:'bono',imp:0,bi:-1};
const bonosOf=o=>BON[o]||[];
const gb=v=>v>=1?v+' GB':Math.round(v*1000)+' MB';
const bName=b=>`${gb(b[0])} · ${b[3]}`;
const root=$('rcForm');if(!root)return;
const flag=c=>`<i class="flag" data-c="${c}" aria-hidden="true"></i>`;

function paintOps(){$('rcOps').innerHTML=S.pa.ops.concat('Otro').map(o=>`<button type="button" data-o="${esc(o)}" aria-pressed="${o===S.op}"><i style="--c:${COL[o]||'#444'}">${esc(o==='O2'?'O2':ini(o))}</i><span>${esc(o)}</span></button>`).join('');
 $('rcOtroW').hidden=S.op!=='Otro';$('rcPre').textContent='+'+S.pa.p;
 $('rcNum').placeholder='600 123 456'}
$('rcOps').onclick=e=>{const b=e.target.closest('button');if(!b)return;S.op=b.dataset.o;S.bi=-1;if(S.tipo==='bono')S.imp=0;paintOps();paintBonos();sum();if(S.op==='Otro')$('rcOtro').focus()};
$('rcImps').innerHTML=CFG.importes.map(v=>`<button type="button" data-v="${v}" aria-pressed="${v===S.imp}">${v} €</button>`).join('');
$('rcImps').onclick=e=>{const b=e.target.closest('button');if(!b)return;S.imp=+b.dataset.v;$('rcImp').value='';[...$('rcImps').children].forEach(k=>k.setAttribute('aria-pressed',k===b));sum()};
$('rcImp').min=CFG.min;$('rcImp').max=CFG.max;
$('rcImp').oninput=()=>{const v=parseFloat($('rcImp').value);if(v>0){S.imp=v;[...$('rcImps').children].forEach(k=>k.setAttribute('aria-pressed','false'))}sum()};
function setTipo(t){S.tipo=t;[...$('rcTipo').children].forEach(k=>k.setAttribute('aria-pressed',k.dataset.t===t));
 if(t==='saldo'){S.bi=-1;if(!S.imp)S.imp=10;[...$('rcImps').children].forEach(k=>k.setAttribute('aria-pressed',+k.dataset.v===S.imp))}else{S.imp=S.bi>=0?bonosOf(S.op)[S.bi][2]:0;$('rcImp').value=''}
 paintBonos();sum()}
$('rcTipo').onclick=e=>{const b=e.target.closest('button');if(b)setTipo(b.dataset.t)};
$('rcWarn').onclick=e=>{const b=e.target.closest('[data-t]');if(b){setTipo('bono');$('rcTipo').scrollIntoView({behavior:'smooth',block:'center'})}};
function paintBonos(){const list=bonosOf(S.op),isB=S.tipo==='bono',has=list.length>0;
 $('rcBonos').hidden=!isB||!has;$('rcInfoBono').hidden=!isB;$('rcWarn').hidden=isB;
 $('rcBonosHint').hidden=!isB||!!S.op;
 $('rcBonoW').hidden=!(isB&&S.op&&!has);
 $('rcAmtW').hidden=isB&&has;
 $('rcBonos').innerHTML=list.map((b,i)=>`<button type="button" data-i="${i}" aria-pressed="${i===S.bi}"><span class="bg">${gb(b[0])}</span><span class="bl">Llamadas: ${esc(b[1])}</span><span class="bp">${eur(b[2]).replace(',00','')}</span><span class="bd">${esc(b[3])}</span></button>`).join('');
 $('rcFecha').textContent=isB&&has?`Precios de ${S.op} consultados el ${RK.bonosFecha||''}. Pueden cambiar: te confirmamos el bono antes de activarlo.`:''}
$('rcBonos').onclick=e=>{const b=e.target.closest('button');if(!b)return;S.bi=+b.dataset.i;S.imp=bonosOf(S.op)[S.bi][2];paintBonos();sum()};
['rcNum','rcNum2','rcOtro','rcBono','rcNom','rcTel'].forEach(id=>$(id).addEventListener('input',sum));
['rcAcepto','rcYa'].forEach(id=>$(id).addEventListener('change',sum));

const digits=v=>v.replace(/\D/g,'').replace(new RegExp('^(00)?'+S.pa.p),'').replace(/^0+/,'');
const fmtNum=d=>'+'+S.pa.p+' '+d.replace(/^(\d{3})(\d{3})(\d+)$/,'$1 $2 $3');
function check(){const e={};const d=digits($('rcNum').value),d2=digits($('rcNum2').value);
 const op=S.op==='Otro'?$('rcOtro').value.trim():S.op;
 if(!op)e.op='Elige el operador.';
 if(!d)e.num='Escribe el número.';else if(d.length!==S.pa.len||!S.pa.re.test(d))e.num=`Un móvil de España tiene 9 cifras y empieza por 6 o 7. Revisa el número.`;
 if(d&&d2!==d)e.num2='Los dos números no coinciden.';
 const hasB=bonosOf(S.op).length>0;
 if(S.tipo==='bono'&&hasB&&S.bi<0)e.imp='Elige un bono.';
 else if(!(S.imp>=Math.min(CFG.min,3)&&S.imp<=CFG.max))e.imp=`El importe tiene que estar entre ${CFG.min} € y ${CFG.max} €.`;
 if(S.tipo==='bono'&&S.op&&!hasB&&!$('rcBono').value.trim())e.bono='Dinos qué bono quieres.';
 if(!$('rcNom').value.trim())e.nom='Escribe tu nombre.';
 const t=$('rcTel').value.replace(/\D/g,'');if(t.length<9)e.tel='Escribe un WhatsApp para avisarte.';
 if(!$('rcAcepto').checked)e.acepto='Tienes que aceptar las condiciones.';
 if(!$('rcYa').checked)e.ya='Marca esta casilla para que hagamos la recarga al momento.';
 return {e,d,op}}
let tried=false;
function sum(){const {e,d,op}=check();const total=S.imp+(CFG.comision||0);
 $('sOp').textContent=op||'—';$('sNum').textContent=d?fmtNum(d):'—';
 const tipoTxt=S.tipo==='bono'?(S.bi>=0?'Bono '+bName(bonosOf(S.op)[S.bi]):'Bono'+($('rcBono').value.trim()?': '+$('rcBono').value.trim():'')):'Solo saldo';$('sTipo').textContent=tipoTxt;
 $('sImp').textContent=S.imp?eur(S.imp):'—';$('sCom').textContent=eur(CFG.comision||0);$('sTot').textContent=S.imp?eur(total):'—';
 $('rcPay').innerHTML=`<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>Pagar ${S.imp?eur(total):''}${CFG.demo?' <small>demo</small>':''}`;
 document.querySelectorAll('[data-err]').forEach(x=>{const m=tried?e[x.dataset.err]:'';x.textContent=m||'';x.hidden=!m});
 const st={op:!e.op,num:!e.num&&!e.num2,imp:!e.imp&&!e.bono&&S.imp>0,pay:false};let cur=false;
 document.querySelectorAll('#rcStepper li').forEach(li=>{const k=li.dataset.s,ok=st[k];li.classList.toggle('done',ok);li.classList.toggle('cur',!ok&&!cur);if(!ok)cur=true});
 return {e,d,op,total}}
paintOps();paintBonos();sum();

/* horario: L–S 9:30–22:00, D 15:00–22:00 (hora de Madrid) */
function openNow(){const p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Madrid',weekday:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date());
 const g=t=>p.find(x=>x.type===t).value,m=+g('hour')*60+ +g('minute'),sun=g('weekday')==='Sun';return m>=(sun?900:570)&&m<1320}

const dlg=$('rcDlg');let order=null;
$('rcForm').addEventListener('submit',ev=>{ev.preventDefault();tried=true;const r=sum();
 const first=Object.keys(r.e)[0];if(first){const x=document.querySelector(`[data-err="${first}"]`);x&&x.scrollIntoView({behavior:'smooth',block:'center'});return}
 order={id:'RK-'+Date.now().toString(36).toUpperCase().slice(-6),op:r.op,pais:S.pa.n,num:fmtNum(r.d),tipo:S.tipo==='bono'?(S.bi>=0?'BONO '+bName(bonosOf(S.op)[S.bi])+' (dejar activado)':'BONO: '+$('rcBono').value.trim()+' (dejar activado)'):'Solo saldo',imp:S.imp,total:r.total,nom:$('rcNom').value.trim(),tel:$('rcTel').value.trim(),hora:new Date().toLocaleString('es-ES',{timeZone:'Europe/Madrid',dateStyle:'short',timeStyle:'short'})};
 $('pgAmt').textContent=eur(order.total);$('pgRef').textContent=order.id;
 show('pg');dlg.showModal()});
function show(k){dlg.querySelectorAll('[data-v]').forEach(x=>x.hidden=x.dataset.v!==k)}
dlg.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b){if(e.target===dlg)dlg.close();return}
 const a=b.dataset.act;
 if(a==='close')dlg.close();
 if(a==='ko'){show('ko')}
 if(a==='retry'){show('pg')}
 if(!order&&(a==='ok'||a==='done'))return;
 if(a==='ok'){const o=order;
  $('okId').textContent=o.id;
  $('okWhen').textContent=openNow()?'La hacemos ahora: normalmente en menos de 15 minutos.':'Ahora estamos cerrados. La hacemos en cuanto abramos y te avisamos.';
  const shop=`🔔 NUEVA RECARGA PAGADA ${o.id}\nOperador: ${o.op}\nNúmero: ${o.num}\n${o.tipo}\nImporte: ${eur(o.imp)} · Cobrado: ${eur(o.total)}\nCliente: ${o.nom} · WhatsApp ${o.tel}\nPagado: ${o.hora}`;
  $('okShop').textContent=shop;$('okShopWa').href=wa(shop);
  $('okSteps').innerHTML='<li class="done">Pago recibido</li><li class="cur">Haciendo tu recarga</li><li>Recarga hecha</li>';
  $('okClient').hidden=true;show('ok')}
 if(a==='done'){const o=order;$('okSteps').innerHTML='<li class="done">Pago recibido</li><li class="done">Haciendo tu recarga</li><li class="done">Recarga hecha</li>';
  $('okClientTxt').textContent=`✅ Hola ${o.nom}, tu recarga ${o.id} está hecha.\n${o.op} ${o.num} · ${o.tipo.replace(' (dejar activado)','').replace(/^BONO/,'Bono')} · ${eur(o.imp)}\nGracias por confiar en RK Market.`;$('okClient').hidden=false}
});
})();

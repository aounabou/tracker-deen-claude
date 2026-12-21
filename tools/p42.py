s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
# geoFind
rep("function citySearch(q){",r'''async function geoFind(q){
  q=q.trim();
  const a=fetch('https://geocoding-api.open-meteo.com/v1/search?name='+encodeURIComponent(q)+'&count=10&language=fr&format=json').then(r=>r.ok?r.json():Promise.reject()).then(j=>(j.results||[]).map(x=>({n:x.name,la:x.latitude,lo:x.longitude,tz:x.timezone,cc:x.country_code,sub:[x.admin2||x.admin1,x.country].filter(Boolean).join(', ')})));
  const b=fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&addressdetails=1&limit=10&accept-language=fr&featuretype=settlement&q='+encodeURIComponent(q)).then(r=>r.ok?r.json():Promise.reject()).then(arr=>arr.map(x=>{const ad=x.address||{};return{n:x.name||String(x.display_name||'').split(',')[0],la:+x.lat,lo:+x.lon,cc:(ad.country_code||'').toUpperCase(),sub:[ad.county||ad.state,ad.country].filter(Boolean).join(', ')}}));
  const rs=await Promise.allSettled([a,b]);if(rs.every(r=>r.status==='rejected'))throw 0;
  const seen={},out=[];rs.forEach(r=>{if(r.status==='fulfilled')r.value.forEach(c=>{if(!c.n||!isFinite(c.la)||!isFinite(c.lo))return;const k=nz(c.n)+Math.round(c.la*5)+'|'+Math.round(c.lo*5);if(seen[k])return;seen[k]=1;out.push(c)})});
  return out.slice(0,12)}
let obqT=0,obqTok=0;
function obResHTML(){const o=UI.ob,l=o.res||[];return (o.note?`<p class="tiny" style="opacity:.75;margin:6px 2px">${o.note}</p>`:'')+l.map((c,i)=>`<button data-act="obpick" data-i="${i}"><span class="e">📍</span><span>${esc(c.n)}<small>${esc(c.sub||'')}</small></span></button>`).join('')}
function obSel(){const e=$('#obsel');if(!e)return;const c=UI.ob.sel;e.innerHTML=c?`<div class="och"><button class="on" data-act="obclear"><span class="e">📍</span><span>${esc(c.n)}<small>${esc(c.sub||'')}</small></span></button></div>`:''}
function obSearch(q){
  const o=UI.ob;clearTimeout(obqT);const tok=++obqTok;o.note='';o.res=q.trim().length>=2?offlineCities(q).slice(0,6):[];const box=$('#obres');if(box)box.innerHTML=obResHTML();
  if(q.trim().length<2)return;
  obqT=setTimeout(async()=>{try{const on=await geoFind(q);if(tok!==obqTok)return;const seen={};o.res=on.concat(o.res).filter(c=>{const k=nz(c.n)+Math.round(c.la*5)+'|'+Math.round(c.lo*5);if(seen[k])return false;seen[k]=1;return true}).slice(0,10);o.note=o.res.length?'':'Aucun résultat. Essaie une autre orthographe.'}catch(e){if(tok!==obqTok)return;o.note=o.res.length?'':'Recherche en ligne indisponible ici. Réessaie depuis l\'app.'}
    const b2=$('#obres');if(b2)b2.innerHTML=obResHTML()},350);
}
function citySearch(q){''')
rep("    try{const r=await fetch('https://geocoding-api.open-meteo.com/v1/search?name='+encodeURIComponent(q.trim())+'&count=8&language=fr&format=json');if(!r.ok)throw 0;const j=await r.json();if(tok!==cqTok)return;\n      const on=(j.results||[]).map(x=>({n:x.name,la:x.latitude,lo:x.longitude,tz:x.timezone,cc:x.country_code,sub:[x.admin1,x.country].filter(Boolean).join(', ')}));",
"    try{const on=await geoFind(q);if(tok!==cqTok)return;")
rep("slice(0,10);UI.cnote='';cityUpdate()}","slice(0,12);UI.cnote='';cityUpdate()}")
# onboarding step 8 UI
a=s.index("  else if(n===8)b=`");b=s.index("\n",a)
s=s[:a]+r'''  else if(n===8)b=`<h2>Faisons <em>connaissance</em></h2><div><label class="f" for="obname">Ton prénom (facultatif)</label><input type="text" id="obname" data-bind="obname" maxlength="24" placeholder="Ton prénom" autocomplete="given-name" value="${esc(o.name)}"></div><div><label class="f" for="obq">Ta ville ou ton village · horaires de prière</label><input type="search" id="obq" data-bind="obq" placeholder="Écris le nom, même d'un petit village" autocomplete="off" autocapitalize="words"><div id="obsel" style="margin-top:8px"></div><div class="och" id="obres" style="margin-top:8px"></div><button class="btn ghost sm" data-act="obgeo" style="margin-top:10px">📍 Utiliser ma position</button><p class="tiny" id="obgeo" style="margin:6px 0 0;opacity:.8"></p></div>`;'''+s[b:]
# after render of step 8 restore selection
rep("function obGo(n){if(n===13)offerLoad();UI.ob.step=Math.max(0,Math.min(OBN-1,n));$('#onb').innerHTML=obHTML();","function obGo(n){if(n===13)offerLoad();UI.ob.step=Math.max(0,Math.min(OBN-1,n));$('#onb').innerHTML=obHTML();if(UI.ob.step===8){obSel();const b=$('#obres');if(b)b.innerHTML=obResHTML()}")
# plan: city used
rep("function obPlan(){const c=CITIES[UI.ob.city]||CITIES[0],o=S.loc;try{if(!S.loc.auto)S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz,cc:CCP[c.n]};return ptimes(today(),S.loc.auto?undefined:c.m)}finally{S.loc=o}}",
"function obPlan(){const o=S.loc,sel=UI.ob.sel;try{if(sel){S.loc={n:sel.n,la:sel.la,lo:sel.lo,tz:sel.tz||tzAt(sel.la,sel.lo),cc:sel.cc};return ptimes(today(),sel.cc?methodFor(sel.cc):undefined)}return ptimes(today())}finally{S.loc=o}}")
rep("à ${esc((CITIES[o.city]||CITIES[0]).n)}${S.loc.auto?' (ta position)':''}.","à ${esc(o.sel?o.sel.n:S.loc.n)}${!o.sel&&S.loc.auto?' (ta position)':''}.")
# actions
rep("  case 'obgeo':geolocate(false,n=>{const e=$('#obgeo');if(e)e.textContent=n?'📍 '+n:'Localisation indisponible : choisis ta ville.'});break;",
r'''  case 'obgeo':geolocate(false,n=>{const e=$('#obgeo');if(e)e.textContent=n?'📍 '+n:'Localisation indisponible : écris le nom de ta ville.';if(n){UI.ob.sel=null;obSel()}});break;
  case 'obpick':{const c=(UI.ob.res||[])[+D.i];if(!c)break;UI.ob.sel=c;UI.ob.res=[];UI.ob.note='';const q=$('#obq');if(q)q.value='';obSel();const b=$('#obres');if(b)b.innerHTML='';const g=$('#obgeo');if(g)g.textContent='';buzz(8);break}
  case 'obclear':UI.ob.sel=null;obSel();break;''')
rep("const was=!!S.onboarded,c=CITIES[UI.ob.city]||CITIES[0];if(!was||UI.ob.name.trim())S.name=UI.ob.name.trim().slice(0,24);if(!was&&!S.loc.auto){S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz,cc:CCP[c.n]};S.settings.method=c.m}",
"const was=!!S.onboarded,c=CITIES[UI.ob.city]||CITIES[0];if(!was||UI.ob.name.trim())S.name=UI.ob.name.trim().slice(0,24);if(UI.ob.sel){const x=UI.ob.sel;S.loc={n:x.n,la:x.la,lo:x.lo,tz:x.tz||tzAt(x.la,x.lo),cc:x.cc};S.settings.method=x.cc?methodFor(x.cc):S.settings.method}else if(!was&&!S.loc.auto){S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz,cc:CCP[c.n]};S.settings.method=c.m}")
rep("b==='obname')UI.ob.name=t.value;","b==='obname')UI.ob.name=t.value;else if(b==='obq')obSearch(t.value);")
open('app.html','w',encoding='utf-8').write(s)

s=open('app_v7.html').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]);s=s.replace(old,new)

G='''Nice,FR,43.7102,7.2620,Europe/Paris
Nantes,FR,47.2184,-1.5536,Europe/Paris
Bordeaux,FR,44.8378,-0.5792,Europe/Paris
Montpellier,FR,43.6108,3.8767,Europe/Paris
Rennes,FR,48.1173,-1.6778,Europe/Paris
Reims,FR,49.2583,4.0317,Europe/Paris
Le Havre,FR,49.4944,0.1079,Europe/Paris
Grenoble,FR,45.1885,5.7245,Europe/Paris
Dijon,FR,47.3220,5.0415,Europe/Paris
Nîmes,FR,43.8367,4.3601,Europe/Paris
Angers,FR,47.4784,-0.5632,Europe/Paris
Saint-Étienne,FR,45.4397,4.3872,Europe/Paris
Toulon,FR,43.1242,5.9280,Europe/Paris
Clermont-Ferrand,FR,45.7772,3.0870,Europe/Paris
Amiens,FR,49.8941,2.2958,Europe/Paris
Metz,FR,49.1193,6.1757,Europe/Paris
Rouen,FR,49.4432,1.0993,Europe/Paris
Mulhouse,FR,47.7508,7.3359,Europe/Paris
Orléans,FR,47.9029,1.9093,Europe/Paris
Caen,FR,49.1829,-0.3707,Europe/Paris
Nancy,FR,48.6921,6.1844,Europe/Paris
Tours,FR,47.3941,0.6848,Europe/Paris
Limoges,FR,45.8336,1.2611,Europe/Paris
Perpignan,FR,42.6887,2.8948,Europe/Paris
Avignon,FR,43.9493,4.8055,Europe/Paris
Besançon,FR,47.2378,6.0241,Europe/Paris
Poitiers,FR,46.5802,0.3404,Europe/Paris
La Rochelle,FR,46.1603,-1.1511,Europe/Paris
Saint-Denis (93),FR,48.9362,2.3574,Europe/Paris
Argenteuil,FR,48.9472,2.2467,Europe/Paris
Créteil,FR,48.7904,2.4556,Europe/Paris
Versailles,FR,48.8014,2.1301,Europe/Paris
Saint-Denis (La Réunion),FR,-20.8789,55.4481,Indian/Reunion
Fort-de-France,FR,14.6161,-61.0588,America/Martinique
Pointe-à-Pitre,FR,16.2415,-61.5331,America/Guadeloupe
Cayenne,FR,4.9224,-52.3135,America/Cayenne
Mamoudzou,FR,-12.7806,45.2278,Indian/Mayotte
Nouméa,FR,-22.2558,166.4505,Pacific/Noumea
Anvers,BE,51.2194,4.4025,Europe/Brussels
Liège,BE,50.6326,5.5797,Europe/Brussels
Charleroi,BE,50.4108,4.4446,Europe/Brussels
Gand,BE,51.0543,3.7174,Europe/Brussels
Bruges,BE,51.2093,3.2247,Europe/Brussels
Zurich,CH,47.3769,8.5417,Europe/Zurich
Lausanne,CH,46.5197,6.6323,Europe/Zurich
Bâle,CH,47.5596,7.5886,Europe/Zurich
Berne,CH,46.9480,7.4474,Europe/Zurich
Luxembourg,LU,49.6116,6.1319,Europe/Luxembourg
Berlin,DE,52.5200,13.4050,Europe/Berlin
Munich,DE,48.1351,11.5820,Europe/Berlin
Hambourg,DE,53.5511,9.9937,Europe/Berlin
Cologne,DE,50.9375,6.9603,Europe/Berlin
Francfort,DE,50.1109,8.6821,Europe/Berlin
Stuttgart,DE,48.7758,9.1829,Europe/Berlin
Madrid,ES,40.4168,-3.7038,Europe/Madrid
Barcelone,ES,41.3874,2.1686,Europe/Madrid
Valence,ES,39.4699,-0.3763,Europe/Madrid
Séville,ES,37.3891,-5.9845,Europe/Madrid
Rome,IT,41.9028,12.4964,Europe/Rome
Milan,IT,45.4642,9.1900,Europe/Rome
Amsterdam,NL,52.3676,4.9041,Europe/Amsterdam
Rotterdam,NL,51.9244,4.4777,Europe/Amsterdam
Manchester,GB,53.4808,-2.2426,Europe/London
Birmingham,GB,52.4862,-1.8904,Europe/London
Glasgow,GB,55.8642,-4.2518,Europe/London
Stockholm,SE,59.3293,18.0686,Europe/Stockholm
Copenhague,DK,55.6761,12.5683,Europe/Copenhagen
Oslo,NO,59.9139,10.7522,Europe/Oslo
Vienne,AT,48.2082,16.3738,Europe/Vienna
Lisbonne,PT,38.7223,-9.1393,Europe/Lisbon
Athènes,GR,37.9838,23.7275,Europe/Athens
Moscou,RU,55.7558,37.6173,Europe/Moscow
Sarajevo,BA,43.8563,18.4131,Europe/Sarajevo
Tirana,AL,41.3275,19.8187,Europe/Tirane
Rabat,MA,34.0209,-6.8416,Africa/Casablanca
Marrakech,MA,31.6295,-7.9811,Africa/Casablanca
Fès,MA,34.0181,-5.0078,Africa/Casablanca
Tanger,MA,35.7595,-5.8340,Africa/Casablanca
Agadir,MA,30.4278,-9.5981,Africa/Casablanca
Oran,DZ,35.6971,-0.6308,Africa/Algiers
Constantine,DZ,36.3650,6.6147,Africa/Algiers
Annaba,DZ,36.9000,7.7667,Africa/Algiers
Sfax,TN,34.7406,10.7603,Africa/Tunis
Tripoli,LY,32.8872,13.1913,Africa/Tripoli
Nouakchott,MR,18.0735,-15.9582,Africa/Nouakchott
Bamako,ML,12.6392,-8.0029,Africa/Bamako
Conakry,GN,9.6412,-13.5784,Africa/Conakry
Ouagadougou,BF,12.3714,-1.5197,Africa/Ouagadougou
Niamey,NE,13.5116,2.1254,Africa/Niamey
N'Djamena,TD,12.1348,15.0557,Africa/Ndjamena
Lagos,NG,6.5244,3.3792,Africa/Lagos
Kinshasa,CD,-4.4419,15.2663,Africa/Kinshasa
Douala,CM,4.0511,9.7679,Africa/Douala
Libreville,GA,0.4162,9.4673,Africa/Libreville
Antananarivo,MG,-18.8792,47.5079,Indian/Antananarivo
Moroni,KM,-11.7172,43.2473,Indian/Comoro
Nairobi,KE,-1.2921,36.8219,Africa/Nairobi
Johannesburg,ZA,-26.2041,28.0473,Africa/Johannesburg
Khartoum,SD,15.5007,32.5599,Africa/Khartoum
Addis-Abeba,ET,9.0300,38.7400,Africa/Addis_Ababa
Mogadiscio,SO,2.0469,45.3182,Africa/Mogadishu
Djibouti,DJ,11.5721,43.1456,Africa/Djibouti
Jérusalem,PS,31.7683,35.2137,Asia/Jerusalem
Amman,JO,31.9454,35.9284,Asia/Amman
Beyrouth,LB,33.8938,35.5018,Asia/Beirut
Damas,SY,33.5138,36.2765,Asia/Damascus
Bagdad,IQ,33.3152,44.3661,Asia/Baghdad
Téhéran,IR,35.6892,51.3890,Asia/Tehran
Koweït,KW,29.3759,47.9774,Asia/Kuwait
Doha,QA,25.2854,51.5310,Asia/Qatar
Abou Dabi,AE,24.4539,54.3773,Asia/Dubai
Manama,BH,26.2285,50.5860,Asia/Bahrain
Mascate,OM,23.5880,58.3829,Asia/Muscat
Djeddah,SA,21.4858,39.1925,Asia/Riyadh
Ankara,TR,39.9334,32.8597,Europe/Istanbul
Izmir,TR,38.4237,27.1428,Europe/Istanbul
Karachi,PK,24.8607,67.0011,Asia/Karachi
Lahore,PK,31.5204,74.3587,Asia/Karachi
Islamabad,PK,33.6844,73.0479,Asia/Karachi
Delhi,IN,28.6139,77.2090,Asia/Kolkata
Mumbai,IN,19.0760,72.8777,Asia/Kolkata
Dacca,BD,23.8103,90.4125,Asia/Dhaka
Jakarta,ID,-6.2088,106.8456,Asia/Jakarta
Kuala Lumpur,MY,3.1390,101.6869,Asia/Kuala_Lumpur
Singapour,SG,1.3521,103.8198,Asia/Singapore
Kaboul,AF,34.5553,69.2075,Asia/Kabul
Tachkent,UZ,41.2995,69.2401,Asia/Tashkent
Bakou,AZ,40.4093,49.8671,Asia/Baku
Pékin,CN,39.9042,116.4074,Asia/Shanghai
Tokyo,JP,35.6762,139.6503,Asia/Tokyo
Manille,PH,14.5995,120.9842,Asia/Manila
New York,US,40.7128,-74.0060,America/New_York
Washington,US,38.9072,-77.0369,America/New_York
Chicago,US,41.8781,-87.6298,America/Chicago
Houston,US,29.7604,-95.3698,America/Chicago
Los Angeles,US,34.0522,-118.2437,America/Los_Angeles
Toronto,CA,43.6532,-79.3832,America/Toronto
Ottawa,CA,45.4215,-75.6972,America/Toronto
Québec,CA,46.8139,-71.2080,America/Toronto
Vancouver,CA,49.2827,-123.1207,America/Vancouver
Mexico,MX,19.4326,-99.1332,America/Mexico_City
São Paulo,BR,-23.5505,-46.6333,America/Sao_Paulo
Buenos Aires,AR,-34.6037,-58.3816,America/Argentina/Buenos_Aires
Sydney,AU,-33.8688,151.2093,Australia/Sydney
Melbourne,AU,-37.8136,144.9631,Australia/Melbourne
Auckland,NZ,-36.8485,174.7633,Pacific/Auckland'''
code=r'''
/* ---------- Villes : localisation, recherche mondiale, coordonnées ---------- */
const GEO=`__G__`.split('\n').map(l=>{const a=l.split(',');return{n:a[0],cc:a[1],la:+a[2],lo:+a[3],tz:a[4]}});
const CCP={Paris:'FR',Lyon:'FR',Marseille:'FR',Lille:'FR',Toulouse:'FR',Strasbourg:'FR',Bruxelles:'BE','Genève':'CH','Montréal':'CA',Londres:'GB',Casablanca:'MA',Alger:'DZ',Tunis:'TN',Dakar:'SN',Abidjan:'CI','Le Caire':'EG',Istanbul:'TR','La Mecque':'SA','Médine':'SA',Riyad:'SA','Dubaï':'AE'};
const POOL=CITIES.map(c=>Object.assign({cc:CCP[c.n]},c)).concat(GEO);
const MBY={FR:'UOIF',BE:'UOIF',LU:'UOIF',MA:'MAROC',DZ:'ALGER',TN:'TUNIS',TR:'TURQ',SA:'MAKKAH',EG:'EGYPT',AE:'GOLFE',QA:'GOLFE',KW:'GOLFE',BH:'GOLFE',OM:'GOLFE',PK:'KARACHI',IN:'KARACHI',BD:'KARACHI',AF:'KARACHI',US:'ISNA',CA:'ISNA',MX:'ISNA'};
const methodFor=cc=>MBY[cc]||'MWL';
const nz=x=>String(x).normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
function distKm(a,b,c,d){const r=Math.PI/180,x=(c-a)*r,y=(d-b)*r,h=Math.sin(x/2)**2+Math.cos(a*r)*Math.cos(c*r)*Math.sin(y/2)**2;return 12742*Math.asin(Math.sqrt(h))}
function nearestCity(la,lo){let best=null;POOL.forEach(c=>{const d=distKm(la,lo,c.la,c.lo);if(!best||d<best.d)best={c,d}});return best}
function offlineCities(q){const k=nz(q.trim());if(!k)return[];const seen={},out=[];POOL.forEach(c=>{const n=nz(c.n);const sc=n.startsWith(k)?0:n.includes(k)?1:9;if(sc<9&&!seen[c.n]){seen[c.n]=1;out.push({sc,c})}});return out.sort((a,b)=>a.sc-b.sc).slice(0,8).map(x=>x.c)}
UI.cq='';UI.cres=[];UI.cnote='';UI.man={n:'',la:'',lo:''};let cqT=null,cqTok=0;
function cityResHtml(){
  const L=UI.cres.map((c,i)=>`<button class="addopt" style="margin:0;padding:10px 12px" data-act="cpick" data-i="${i}"><span class="bub t-mi" style="width:36px;height:36px">${ic('pin')}</span><span><b style="font-size:15px">${esc(c.n)}</b><small>${esc(c.sub||c.cc||'')} · ${c.la.toFixed(2)}, ${c.lo.toFixed(2)}</small></span></button>`).join('');
  return L+(UI.cq&&!UI.cres.length?'<p class="muted small">Aucun résultat. Essaie une autre orthographe ou saisis des coordonnées plus bas.</p>':'')+(UI.cnote?`<p class="tiny muted">${esc(UI.cnote)}</p>`:'');
}
function cityUpdate(){const e=$('#cres');if(e)e.innerHTML=cityResHtml()}
function citySearch(q){
  UI.cq=q;UI.cres=offlineCities(q);cityUpdate();clearTimeout(cqT);const tok=++cqTok;
  if(q.trim().length<2)return;
  cqT=setTimeout(async()=>{
    try{const r=await fetch('https://geocoding-api.open-meteo.com/v1/search?name='+encodeURIComponent(q.trim())+'&count=8&language=fr&format=json');if(!r.ok)throw 0;const j=await r.json();if(tok!==cqTok)return;
      const on=(j.results||[]).map(x=>({n:x.name,la:x.latitude,lo:x.longitude,tz:x.timezone,cc:x.country_code,sub:[x.admin1,x.country].filter(Boolean).join(', ')}));
      const seen={};UI.cres=on.concat(UI.cres).filter(c=>{const k=nz(c.n)+Math.round(c.la);if(seen[k])return false;seen[k]=1;return true}).slice(0,10);UI.cnote='';cityUpdate()}
    catch(e){if(tok===cqTok){UI.cnote="Recherche mondiale indisponible ici : seules les grandes villes de la liste sont proposées. Tu peux saisir des coordonnées.";cityUpdate()}}
  },380);
}
function setLoc(o,keepAuto){const m=methodFor(o.cc);commit(()=>{S.loc={n:o.n,la:o.la,lo:o.lo,tz:o.tz||S.loc.tz,cc:o.cc,auto:!!keepAuto};S.settings.method=o.cc?m:(o.m||S.settings.method)});return m}
function geolocate(silent,cb){
  if(!navigator.geolocation){if(!silent)toast('Localisation indisponible. Cherche ta ville ou saisis des coordonnées.');return}
  navigator.geolocation.getCurrentPosition(p=>{const la=p.coords.latitude,lo=p.coords.longitude;let tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}
    if(silent&&S.loc.auto&&distKm(S.loc.la,S.loc.lo,la,lo)<8)return;
    const nr=nearestCity(la,lo),near=nr&&nr.d<40?nr.c:null;
    commit(()=>{S.loc={n:near?near.n:'Ma position',la,lo,tz:tz||S.loc.tz,cc:near?near.cc:S.loc.cc,auto:true};if(!silent&&near)S.settings.method=methodFor(near.cc)});
    if(cb)cb(S.loc.n);if(!silent){closeSheet();toast(`Position trouvée : ${S.loc.n}. Horaires mis à jour.`)}},
   ()=>{if(!silent)toast('Localisation refusée ou indisponible ici. Cherche ta ville ou saisis des coordonnées.');if(cb)cb(null)},{timeout:8000,maximumAge:600000});
}
function citySheet(){
  const m=UI.man;
  return `<h2 style="font-size:24px">Ta ville</h2><p class="muted small" style="margin:4px 0 12px">Les horaires se calculent depuis tes coordonnées. Actuellement : <b>${esc(S.loc.n)}</b>${S.loc.auto?' · position automatique':''}.</p>
  <div class="stack" style="gap:14px"><button class="btn gold block" data-act="geo">${ic('pin')} Utiliser ma position</button>
  ${S.loc.auto?`<button class="chip on" data-act="cauto" style="align-self:flex-start">Suivi automatique activé · désactiver</button>`:''}
  <div><label class="f" for="cq">Chercher une ville (monde entier)</label><input type="text" id="cq" data-bind="cq" placeholder="Ex. Lyon, Dakar, Montréal, Istanbul…" value="${esc(UI.cq)}" autocomplete="off"><div id="cres" class="stack" style="gap:6px;margin-top:10px">${cityResHtml()}</div></div>
  <div><label class="f">Villes rapides</label><div class="chips">${CITIES.map((c,i)=>`<button class="chip ${S.loc.n===c.n?'on':''}" data-act="citypick" data-i="${i}">${c.n}</button>`).join('')}</div></div>
  <details><summary style="font-weight:700;cursor:pointer;padding:6px 0">Saisir des coordonnées</summary><div class="stack" style="gap:10px;margin-top:10px"><input type="text" data-bind="mn" maxlength="30" placeholder="Nom du lieu (optionnel)" value="${esc(m.n)}"><div class="row-flex"><input type="text" inputmode="decimal" data-bind="mla" placeholder="Latitude (ex. 48.8566)" value="${esc(m.la)}"><input type="text" inputmode="decimal" data-bind="mlo" placeholder="Longitude (ex. 2.3522)" value="${esc(m.lo)}"></div><button class="btn soft" data-act="cmanual">Utiliser ces coordonnées</button><p class="tiny muted">Le fuseau horaire de ton appareil est utilisé.</p></div></details></div>`;
}
'''.replace('__G__',G)
rep("const VIEWS={home:vHome,",code+"const VIEWS={home:vHome,")
# sheet branch: replace whole city line
a=s.index("  else if(SHEET.type==='city'){");b=s.index("\n",a)
s=s[:a]+"  else if(SHEET.type==='city')h=citySheet();"+s[b:]
# actions
a=s.index("  case 'geo':");b=s.index("  case 'theme':")
s=s[:a]+'''  case 'geo':geolocate(false);break;
  case 'cauto':S.loc.auto=false;save();renderSheet();break;
  case 'cpick':{const c=UI.cres[+D.i];if(!c)break;const m=setLoc(c,false);closeSheet();toast(`Horaires de ${c.n} · méthode ${METHODS[m].n.split(' (')[0]}. Modifiable dans Réglages.`);break}
  case 'cmanual':{const la=parseFloat(String(UI.man.la).replace(',','.')),lo=parseFloat(String(UI.man.lo).replace(',','.'));if(!(la>=-66&&la<=66&&lo>=-180&&lo<=180)){toast('Coordonnées invalides (latitude entre -66 et 66, longitude entre -180 et 180).');break}
    let tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}const nr=nearestCity(la,lo),near=nr&&nr.d<40?nr.c:null;
    setLoc({n:UI.man.n.trim()||(near?near.n:'Lieu personnalisé'),la,lo,tz:tz||S.loc.tz,cc:near?near.cc:undefined},false);closeSheet();toast('Horaires mis à jour pour ces coordonnées.');break}
  case 'obgeo':geolocate(false,n=>{const e=$('#obgeo');if(e)e.textContent=n?'📍 '+n:'Localisation indisponible : choisis ta ville.'});break;
'''+s[b:]
rep("case 'citypick':{const c=CITIES[+D.i];commit(()=>{S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz};S.settings.method=c.m});","case 'citypick':{const c=CITIES[+D.i];commit(()=>{S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz,cc:CCP[c.n],auto:false};S.settings.method=c.m});")
rep("S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz};S.settings.method=c.m;S.onboarded=true;","if(!S.loc.auto){S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz,cc:CCP[c.n]};S.settings.method=c.m}S.onboarded=true;")
# input binds
rep("else if(b==='ttitle')UI.nt.title=t.value;","else if(b==='cq')citySearch(t.value);else if(b==='mn')UI.man.n=t.value;else if(b==='mla')UI.man.la=t.value;else if(b==='mlo')UI.man.lo=t.value;else if(b==='ttitle')UI.nt.title=t.value;")
# onboarding geo button
rep('<select id="obcity" data-bind="obcity">','<button class="btn ghost sm" data-act="obgeo" style="margin-bottom:10px">Utiliser ma position</button><p class="tiny" id="obgeo" style="margin:-4px 0 8px;opacity:.8"></p><select id="obcity" data-bind="obcity">')
rep("setInterval(tick,1000);","if(S.loc.auto)geolocate(true);\nsetInterval(tick,1000);")
open('app.html','w').write(s)

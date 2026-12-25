s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
# --- widget data ---
rep("  return {v:1,upd:now,pr:pr.slice(0,8),tk:tk.slice(0,6),pct:Math.round(score(k)*100),prem:isPrem()};",
r'''  const days=[];for(let d=0;d<3;d++){const t=ptimes(d?addDays(k,d):k);days.push([['fajr','Fajr'],['sunrise','Chourouk'],['dhuhr','Dhuhr'],['asr','Asr'],['maghrib','Maghrib'],['isha','Isha']].map(([p,nm])=>({n:nm,t:Math.round(now+((t[p]-n.h)+24*d)*3600e3)})))}
  let hijri='';try{hijri=new Intl.DateTimeFormat('fr-u-ca-islamic-umalqura',{day:'numeric',month:'long',year:'numeric'}).format(new Date()).replace(/\s*(AH|H)\s*$/i,'')}catch(e){}
  return {v:2,upd:now,pr:pr.slice(0,8),tk:tk.slice(0,6),pct:Math.round(score(k)*100),prem:isPrem(),city:S.loc.n,hijri,days};''')
# --- qibla ---
rep("function vHome(){",r'''const KAABA={la:21.4225,lo:39.8262};
let QB={on:false,h:null,al:false};
function qiblaInfo(){const r=Math.PI/180,p1=S.loc.la*r,p2=KAABA.la*r,dl=(KAABA.lo-S.loc.lo)*r;
  const b=(Math.atan2(Math.sin(dl)*Math.cos(p2),Math.cos(p1)*Math.sin(p2)-Math.sin(p1)*Math.cos(p2)*Math.cos(dl))/r+360)%360;
  const a=Math.sin((p2-p1)/2)**2+Math.cos(p1)*Math.cos(p2)*Math.sin(dl/2)**2,km=Math.round(12742*Math.asin(Math.sqrt(a)));
  const names=['Nord','Nord-Est','Est','Sud-Est','Sud','Sud-Ouest','Ouest','Nord-Ouest'];return{b,km,dir:names[Math.round(b/45)%8]}}
function qiblaCard(){const q=qiblaInfo(),h=QB.h==null?0:QB.h,ar=(q.b)*Math.PI/180,kx=70+54*Math.sin(ar),ky=70-54*Math.cos(ar),al=QB.on&&QB.h!=null&&Math.abs(((QB.h-q.b+540)%360)-180)<4;
  return `<div class="sec-h"><h3>Direction de la Qibla</h3><span class="tiny muted">${esc(S.loc.n)}</span></div><div class="card qb ${al?'al':''}" id="qb"><svg viewBox="0 0 140 140" aria-hidden="true"><g id="qdial" style="transform-origin:70px 70px;transform:rotate(${-h}deg)"><circle cx="70" cy="70" r="64" fill="none" stroke="var(--line)" stroke-width="2"/><g stroke="var(--ink3)" stroke-width="2">${[0,90,180,270].map(a=>`<line x1="70" y1="8" x2="70" y2="16" transform="rotate(${a} 70 70)"/>`).join('')}</g><text x="70" y="30" text-anchor="middle" font-size="12" font-weight="800" fill="var(--ink)">N</text><line x1="70" y1="70" x2="${70+40*Math.sin(ar)}" y2="${70-40*Math.cos(ar)}" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/><circle cx="${kx}" cy="${ky}" r="12" fill="#10231B"/><text x="${kx}" y="${ky+5}" text-anchor="middle" font-size="14">🕋</text></g><path d="M70 62 L64 78 L70 74 L76 78 Z" fill="var(--ink)" opacity=".55"/></svg><div class="qi"><b id="qt">${al?'Tu es face à la Qibla ✓':Math.round(q.b)+'° · '+q.dir}</b><p class="muted small" style="margin:4px 0 10px">${nf(q.km)} km de La Mecque</p>${QB.on?'<span class="tiny muted">Tourne ton téléphone jusqu\'à ce que la Kaaba soit en haut.</span>':'<button class="btn soft sm" data-act="qibon">Activer la boussole</button>'}</div></div>`}
function qiblaTick(){const q=qiblaInfo(),d=document.getElementById('qdial');if(!d){QB.on=false;return}
  d.style.transform='rotate('+(-QB.h)+'deg)';const al=Math.abs(((QB.h-q.b+540)%360)-180)<4,c=document.getElementById('qb'),t=document.getElementById('qt');
  if(c)c.classList.toggle('al',al);if(t)t.textContent=al?'Tu es face à la Qibla ✓':Math.round(q.b)+'° · '+q.dir;if(al&&!QB.al)buzz(15);QB.al=al}
function qiblaStart(){
  const on=e=>{let h=null;if(typeof e.webkitCompassHeading==='number')h=e.webkitCompassHeading;else if(e.absolute&&e.alpha!=null)h=(360-e.alpha)%360;else if(e.alpha!=null&&e.type==='deviceorientationabsolute')h=(360-e.alpha)%360;if(h==null)return;QB.h=h;if(!QB.raf)QB.raf=requestAnimationFrame(()=>{QB.raf=0;qiblaTick()})};
  const go=()=>{QB.on=true;window.addEventListener('deviceorientationabsolute',on,true);window.addEventListener('deviceorientation',on,true);render()};
  try{if(typeof DeviceOrientationEvent!=='undefined'&&typeof DeviceOrientationEvent.requestPermission==='function'){DeviceOrientationEvent.requestPermission().then(r=>{if(r==='granted')go();else toast('Boussole refusée. Autorise-la dans les réglages de Safari.')}).catch(()=>toast('Boussole indisponible.'))}else if('DeviceOrientationEvent' in window)go();else toast('Boussole indisponible sur cet appareil.')}catch(e){toast('Boussole indisponible.')}}
function vHome(){''')
rep("  <button class=\"btn soft block\" style=\"margin-top:18px\" data-act=\"go\" data-v=\"chal\">${ic('flag')} Défis 30 jours</button>`;\n}","  <button class=\"btn soft block\" style=\"margin-top:18px\" data-act=\"go\" data-v=\"chal\">${ic('flag')} Défis 30 jours</button>\n  ${qiblaCard()}`;\n}")
rep("  case 'prem_open':","  case 'qibon':qiblaStart();break;\n  case 'prem_open':")
rep(".pwe{font-size:11px",".qb{display:flex;gap:16px;align-items:center;padding:16px}.qb svg{width:132px;height:132px;flex:none}.qb .qi{min-width:0}.qb .qi b{font-size:19px;font-family:var(--fd)}.qb.al{box-shadow:0 0 0 2px var(--accent)}\n.pwe{font-size:11px")
open('app.html','w',encoding='utf-8').write(s)

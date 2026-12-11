import re
SP='/tmp/claude-0/-home-claude/1b5ce8c3-8509-5b5b-8cff-c79652a9af1c/scratchpad/'
s=open('app_v8.html').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:90]);s=s.replace(old,new)
tz=open(SP+'atc/node_modules/tz-lookup/tz.js').read().strip()
big=open(SP+'cities.txt').read()
assert '`' not in big and '${' not in big and '</script' not in big
rep("const POOL=CITIES.map(c=>Object.assign({cc:CCP[c.n]},c)).concat(GEO);",
 tz+"\nconst BIG=`"+big+"`.split('\\n').map(l=>{const a=l.split('|');return{n:a[0],cc:a[1],la:+a[2],lo:+a[3],d:a[4]||''}});\nconst POOL=CITIES.map(c=>Object.assign({cc:CCP[c.n]},c)).concat(GEO,BIG);\nfunction tzAt(la,lo){try{const z=tzlookup(la,lo);new Intl.DateTimeFormat('en',{timeZone:z});return z}catch(e){try{return Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e2){return 'Europe/Paris'}}}")
rep("const nz=x=>String(x).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();","const nz=x=>String(x).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[-'\u2019_]+/g,' ').replace(/\\s+/g,' ');")
a=s.index("function offlineCities(q){");b=s.index("\n",a)
s=s[:a]+"""let NZC=null;
function offlineCities(q){const k=nz(q.trim());if(!k)return[];if(!NZC)NZC=POOL.map(c=>nz(c.n));const ks=k.replace(/ /g,''),out=[];
  for(let i=0;i<POOL.length;i++){const n=NZC[i];const sc=n===k?0:n.startsWith(k)?1:n.includes(' '+k)?2:n.includes(k)?3:(ks.length>2&&n.replace(/ /g,'').includes(ks))?4:9;if(sc<9)out.push({sc,i})}
  out.sort((a,b)=>a.sc-b.sc||a.i-b.i);const seen={},res=[];
  for(const x of out){const c=POOL[x.i],key=nz(c.n)+c.cc+Math.round(c.la*10)+Math.round(c.lo*10);if(seen[key])continue;seen[key]=1;res.push(c);if(res.length>=12)break}return res}"""+s[b:]
rep("${esc(c.sub||c.cc||'')} · ${c.la.toFixed(2)}, ${c.lo.toFixed(2)}","${esc(c.sub||((c.d?'Département '+c.d+' · ':'')+(c.cc||'')))} · ${c.la.toFixed(2)}, ${c.lo.toFixed(2)}")
rep("S.loc={n:o.n,la:o.la,lo:o.lo,tz:o.tz||S.loc.tz,cc:o.cc,auto:!!keepAuto}","S.loc={n:o.n,la:o.la,lo:o.lo,tz:o.tz||tzAt(o.la,o.lo),cc:o.cc,auto:!!keepAuto}")
rep("let tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}\n    if(silent&&S.loc.auto","const tz=tzAt(la,lo);\n    if(silent&&S.loc.auto")
rep("let tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}const nr=nearestCity(la,lo),near=nr&&nr.d<40?nr.c:null;\n    setLoc({n:UI.man.n.trim()||(near?near.n:'Lieu personnalisé'),la,lo,tz:tz||S.loc.tz,","const tz=tzAt(la,lo),nr=nearestCity(la,lo),near=nr&&nr.d<40?nr.c:null;\n    setLoc({n:UI.man.n.trim()||(near?near.n:'Lieu personnalisé'),la,lo,tz,")
rep("<p class=\"tiny muted\">Le fuseau horaire de ton appareil est utilisé.</p>","<p class=\"tiny muted\">Le fuseau horaire est déduit des coordonnées.</p>")
rep("placeholder=\"Ex. Lyon, Dakar, Montréal, Istanbul…\"","placeholder=\"Ex. Dieuze, Lyon, Dakar, Montréal…\"")
import re
s=re.sub(r"^(Saint-Denis \(93\)|Saint-Denis \(La Réunion\)|Fort-de-France|Pointe-à-Pitre|Cayenne|Mamoudzou|Nouméa),.*\n","",s,flags=re.M)
rep("const MBY={FR:'UOIF',","const MBY={RE:'UOIF',YT:'UOIF',GP:'UOIF',MQ:'UOIF',GF:'UOIF',NC:'UOIF',PF:'UOIF',PM:'UOIF',FR:'UOIF',")
open('app.html','w').write(s);print(len(s))

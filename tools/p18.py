import json
s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
md=open('/tmp/mdata.json').read().replace('</','<\\/')
# data
i=s.index('<script id="qdata"');j=s.index('</script>',i)+9
s=s[:j]+'\n<script id="mdata" type="application/json">'+md+'</script>'+s[j:]
# CSS
rep(".rdcred{text-align:center;margin:6px 0 96px}",""".rdcred{text-align:center;margin:6px 0 96px}
.mushaf.mm{padding:26px 12px 20px}
.mm .mp{direction:rtl;position:relative}
.mm .ml{display:flex;justify-content:space-between;align-items:center;white-space:nowrap;direction:rtl;line-height:1;height:calc(var(--mfs,22px)*1.95);color:var(--pk);font-feature-settings:normal;font-kerning:none}
.mm .ml.c{justify-content:center;gap:.3em}
.mm .ml.s{justify-content:center;color:var(--pb);height:calc(var(--mfs,22px)*2.3)}
.mm .ml.b{justify-content:center}
.mm .ml span{display:inline-block}
.mm .mp.pre{visibility:hidden}
.mnote{margin:0 0 8px;font-size:12px;text-align:center;color:var(--ink3)}""")
# JS engine : insert before function pageHtml
rep("function pageHtml(pg){","""const MBASE='https://cdn.jsdelivr.net/npm/quran-qcf4@1.1.0/fonts-woff2/';
let _md=null;const mdata=()=>_md||(_md=JSON.parse(document.getElementById('mdata').textContent));
const MFONT={};
function mfont(n){return MFONT[n]||(MFONT[n]=new FontFace(n,`url(${MBASE}${n==='QCF4_QBSML'?n:n+'_W'}.woff2)`).load().then(f=>{document.fonts.add(f);return f}))}
function mushafHtml(pg){
  const e=mdata()[pg-1],pf='QCF4_Hafs_'+e[0];
  return `<div class="mp pre" id="mp" data-pg="${pg}">`+e[1].map(l=>{
    const f=l[2]?(l[2]==='QBSML'?'QCF4_QBSML':'QCF4_Hafs_'+l[2].slice(-2)):pf;
    const ws=l[1].split(' ').map(w=>`<span>${w}</span>`).join('');
    return `<div class="ml ${l[0]==='w'?'w':l[0]}" style="font-family:'${f}'">${ws}</div>`}).join('')+'</div>'}
async function mushafFit(pg){
  const mp=document.getElementById('mp');if(!mp||+mp.dataset.pg!==pg)return;
  try{const e=mdata()[pg-1],need=new Set(['QCF4_Hafs_'+e[0]]);e[1].forEach(l=>{if(l[2])need.add(l[2]==='QBSML'?'QCF4_QBSML':'QCF4_Hafs_'+l[2].slice(-2))});
    await Promise.race([Promise.all([...need].map(mfont)),new Promise((_,rj)=>setTimeout(()=>rj(new Error('timeout')),8000))]);
  }catch(err){UI.mfail=true;render();return}
  if(+(document.getElementById('mp')||{}).dataset?.pg!==pg)return;
  const W=mp.clientWidth;if(!W)return;
  mp.style.setProperty('--mfs','100px');mp.classList.remove('pre');
  const ls=[...mp.querySelectorAll('.ml.w')];let M=0;const nat=ls.map(l=>{l.style.cssText+=';justify-content:flex-start;width:max-content';const w=l.getBoundingClientRect().width;l.style.width='';l.style.justifyContent='';return w});
  nat.forEach(w=>{if(w>M)M=w});if(!M)M=W;
  const fs=Math.max(10,100*W/M*.995);mp.style.setProperty('--mfs',fs+'px');
  ls.forEach((l,i)=>{if(nat[i]/M<.78)l.classList.add('c')});
  mp.querySelectorAll('.ml.s').forEach(l=>{l.style.fontSize=fs*1.25+'px'});
}
function pageHtml(pg){""")
# article render
rep("""<article class="mushaf" style="--qfs:${r.fs||30}px"><div class="mhd" dir="rtl" lang="ar"><span>الجزء ${arN(juz)}</span><span>سورة ${D.s[si][0]}</span></div>${pageHtml(pg)}""","""<article class="mushaf${UI.mfail?'':' mm'}" style="--qfs:${r.fs||30}px"><div class="mhd" dir="rtl" lang="ar"><span>الجزء ${arN(juz)}</span><span>سورة ${D.s[si][0]}</span></div>${UI.mfail?pageHtml(pg):mushafHtml(pg)}""")
rep("""<p class="tiny muted rdcred">Texte hafs ʿan ʿĀṣim · The Noble Qur'an Encyclopedia (quranenc.com), CC BY 4.0, via quran-json.</p>""","""<p class="tiny muted rdcred">${UI.mfail?`Texte hafs ʿan ʿĀṣim · The Noble Qur'an Encyclopedia (quranenc.com), CC BY 4.0, via quran-json.`:`Mushaf de Médine (1441 H) · calligraphie de Uthman Taha · Complexe du Roi Fahd d'impression du Saint Coran.`}</p>""")
open('app.html','w').write(s)
# + hook render/resize/A± masqués (appliqué à la main)
# fix: .mm .ml{font-size:var(--mfs)}

s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# 1. Wording : action en cours, pas au passé
rep("'J\\'ai lu dans mon Coran papier (minuteur)'","'Je lis mon Coran papier (minuteur)'")
rep("<h2 style=\"font-size:24px\">Lire le Quran</h2><p class=\"muted small\" style=\"margin:6px 0 14px\">Pour que ta lecture compte, lance un minuteur, lis, puis déclare tes pages.","<h2 style=\"font-size:24px\">Je lis le Coran</h2><p class=\"muted small\" style=\"margin:6px 0 14px\">Pour que ta lecture compte, lance un minuteur, lis, puis déclare tes pages.")
rep(":'Lire le Quran'}<small>Page",":'Je lis le Coran'}<small>Page")
rep("<h2 style=\"font-size:24px\">Lecture en cours</h2>","<h2 style=\"font-size:24px\">Je lis…</h2>")
# 2. Mushaf papier
import re
i=s.index(".mushaf{background:var(--surface)");j=s.index("\n",i)
s=s[:i]+""".mushaf{--pp:#FBF5E3;--pk:#1c1810;--pg:#B8862B;--pb:#0F5A43;position:relative;margin:2px 0 10px;padding:30px 22px 22px;color:var(--pk);border-radius:6px;border:2.5px solid var(--pb);
  background:radial-gradient(120% 60% at 50% 0,rgba(255,255,255,.55),transparent 60%),linear-gradient(90deg,rgba(60,40,0,.07),transparent 9%,transparent 91%,rgba(60,40,0,.05)),var(--pp);
  box-shadow:inset 0 0 0 5px var(--pp),inset 0 0 0 6.5px var(--pg),0 1px 0 #fff6,0 18px 34px -18px rgba(40,30,0,.55),0 2px 6px rgba(40,30,0,.18)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .mushaf{--pp:#191610;--pk:#EADFC4;--pg:#C9A24F;--pb:#5FB38F;background:radial-gradient(120% 60% at 50% 0,rgba(255,235,190,.06),transparent 60%),linear-gradient(90deg,rgba(0,0,0,.35),transparent 9%,transparent 91%,rgba(0,0,0,.3)),var(--pp);box-shadow:inset 0 0 0 5px var(--pp),inset 0 0 0 6.5px var(--pg),0 18px 34px -18px #000}}
:root[data-theme="dark"] .mushaf{--pp:#191610;--pk:#EADFC4;--pg:#C9A24F;--pb:#5FB38F;background:radial-gradient(120% 60% at 50% 0,rgba(255,235,190,.06),transparent 60%),linear-gradient(90deg,rgba(0,0,0,.35),transparent 9%,transparent 91%,rgba(0,0,0,.3)),var(--pp);box-shadow:inset 0 0 0 5px var(--pp),inset 0 0 0 6.5px var(--pg),0 18px 34px -18px #000}
.mhd{display:flex;justify-content:space-between;align-items:center;margin:-8px 2px 10px;padding-bottom:6px;border-bottom:1px solid color-mix(in srgb,var(--pg) 55%,transparent);font:400 17px 'Amiri Quran','Amiri',serif;color:var(--pb)}
.mushaf .qtx{color:var(--pk);line-height:2.15}
.mushaf .ayn{border:0;width:1.95em;height:1.95em;min-width:0;padding:0;margin:0 .22em;color:var(--pb);font:400 .62em/1 'Amiri Quran','Amiri',serif;background:radial-gradient(circle,var(--pp) 52%,transparent 54%),radial-gradient(circle,transparent 62%,var(--pg) 64% 72%,transparent 74%);box-shadow:none;vertical-align:.12em}
.mushaf .shdr{position:relative;margin:18px 0 12px;padding:10px 34px;border-radius:4px;border:1.5px solid var(--pg);background:linear-gradient(180deg,color-mix(in srgb,var(--pb) 14%,var(--pp)),color-mix(in srgb,var(--pb) 6%,var(--pp)));box-shadow:inset 0 0 0 3px var(--pp),inset 0 0 0 4px color-mix(in srgb,var(--pg) 70%,transparent)}
.mushaf .shdr::before,.mushaf .shdr::after{content:"\\06DE";position:absolute;top:50%;transform:translateY(-52%);font:400 22px 'Amiri Quran','Amiri',serif;color:var(--pg)}
.mushaf .shdr::before{left:10px}.mushaf .shdr::after{right:10px}
.mushaf .shdr b{color:var(--pk);font-size:27px}.mushaf .shdr small{color:var(--pb);opacity:.85;font-weight:700}
.mushaf .bsm2{color:var(--pk)}
.mushaf .qpg{display:grid;place-items:center;width:38px;height:38px;margin:14px auto 0;border-radius:50%;border:1.5px solid var(--pg);box-shadow:inset 0 0 0 3px var(--pp),inset 0 0 0 4px color-mix(in srgb,var(--pg) 60%,transparent);color:var(--pb);font:400 17px 'Amiri Quran','Amiri',serif}"""+s[j:]
# running header + page number font
rep('<article class="mushaf" style="--qfs:${r.fs||30}px">${pageHtml(pg)}','<article class="mushaf" style="--qfs:${r.fs||30}px"><div class="mhd" dir="rtl" lang="ar"><span>الجزء ${arN(juz)}</span><span>سورة ${D.s[si][0]}</span></div>${pageHtml(pg)}')
open('app.html','w').write(s)

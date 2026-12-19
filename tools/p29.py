p='app.html';s=open(p,encoding='utf8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
old_start=s.index("  let wkN=0;const wk=[6,5,4,3,2,1,0].map(")
old_end=s.index("\n",old_start)
new="""  let wkN=0;const wk=[6,5,4,3,2,1,0].map(i=>{const kk=addDays(k,-i),s=kk<S.installDate?0:score(kk);if(s>=.5)wkN++;const pc=Math.round(s*100);return `<div class="wd ${i===0?'today':''} ${pc>=100?'full':''}"><span class="wl">${fmtD(kk,{weekday:'short'}).replace('.','').slice(0,3)}</span><div class="wr" style="--p:${pc}"><b>${pc>=100?ic('check'):fmtD(kk,{day:'numeric'})}</b></div><i class="wp">${pc>0?pc+'%':'·'}</i></div>`}).join('');"""
s=s[:old_start]+new+s[old_end:]
rep('<div class="card wk"><div class="wk-bars">${wk}</div></div>\n  <button class="btn soft block" style="margin-top:18px"','<div class="card wkr"><div class="wk-row">${wk}</div></div>\n  <button class="btn soft block" style="margin-top:18px"')
css="""
.wkr{padding:14px 10px 12px}
.wk-row{display:grid;grid-template-columns:repeat(7,1fr);gap:2px}
.wd{display:flex;flex-direction:column;align-items:center;gap:6px;min-width:0}
.wd .wl{font-size:11px;font-weight:600;color:var(--ink3);text-transform:capitalize}
.wd .wr{width:36px;height:36px;border-radius:50%;background:conic-gradient(var(--accent) calc(var(--p)*1%),var(--surface2) 0);display:grid;place-items:center;position:relative}
.wd .wr::before{content:"";position:absolute;inset:4px;border-radius:50%;background:var(--surface)}
.wd .wr b{position:relative;font-size:13px;font-weight:700;color:var(--ink2);display:grid;place-items:center}
.wd .wr b svg{width:15px;height:15px}
.wd .wp{font-style:normal;font-size:10px;font-weight:600;color:var(--ink3);font-variant-numeric:tabular-nums}
.wd.full .wr{background:var(--accent)}
.wd.full .wr::before{display:none}
.wd.full .wr b{color:var(--accentInk)}
.wd.today .wl{color:var(--ink);font-weight:800}
.wd.today .wr b{color:var(--ink);font-weight:800}
.wd.today.full .wr b{color:var(--accentInk)}
.wd.today .wp{color:var(--ink2)}
"""
rep(".wk{padding:16px 16px 14px}",".wk{padding:16px 16px 14px}"+css)
open(p,'w',encoding='utf8').write(s)

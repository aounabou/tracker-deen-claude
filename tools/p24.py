s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
rep('<button class="tlm" data-act="${mact}" ${mdata}><b>${title}</b><small>${sub} · <span class="xpt">+${xp} XP</span></small></button>',
    '<button class="tlm" data-act="${mact}" ${mdata}><b><span class="tt">${title}</span><i class="xpb">+${xp} XP</i></b><small>${sub}</small></button>')
css='''
/* v26 : XP séparé, heures uniformes */
.agi .tlm{width:100%}
.agi .tlm b{justify-content:space-between;align-items:center}
.agi .tlm b .tt{display:flex;align-items:baseline;gap:8px;min-width:0}
.xpb{flex:none;font-style:normal;font-size:10.5px;font-weight:700;letter-spacing:.01em;color:var(--pfg);background:var(--pbg);padding:2px 7px;border-radius:99px;line-height:1.4;opacity:.9}
.agi.done .xpb{color:var(--ink3);background:transparent;opacity:.8}
.agi .tlt,.agn .tlt,.tli .tlt{font-size:13px;font-weight:700;color:var(--ink2)}
.agn .tlt{color:var(--ink2)}
'''
rep('/* Tuiles pastel */',css+'\n/* Tuiles pastel */')
open('app.html','w').write(s)

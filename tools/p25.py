s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
rep('<b><span class="tt">${title}</span><i class="xpb">+${xp} XP</i></b><small>${sub}</small>','<b><span class="tt">${title}</span></b><small class="sbr"><span>${sub}</span><i class="xpb">+${xp} XP</i></small>')
rep('.agi .tlm b{justify-content:space-between;align-items:center}\n','.agi .tlm small.sbr{display:flex;align-items:center;justify-content:space-between;gap:8px}\n.agi .tlm small.sbr span{min-width:0}\n')
rep('.xpb{flex:none;font-style:normal;font-size:10.5px;font-weight:700;letter-spacing:.01em;color:var(--pfg);background:var(--pbg);padding:2px 7px;border-radius:99px;line-height:1.4;opacity:.9}','.xpb{flex:none;font-style:normal;font-size:10px;font-weight:700;letter-spacing:.01em;color:var(--pfg);background:var(--pbg);padding:1px 6px;border-radius:99px;line-height:1.5;opacity:.9}')
open('app.html','w').write(s)

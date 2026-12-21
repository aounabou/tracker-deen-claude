s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
rep("case 'obgo':case 'obdemo':{const c=CITIES[UI.ob.city]||CITIES[0];S.name=UI.ob.name.trim().slice(0,24);if(!S.loc.auto){","case 'obgo':case 'obdemo':{const was=!!S.onboarded,c=CITIES[UI.ob.city]||CITIES[0];if(!was||UI.ob.name.trim())S.name=UI.ob.name.trim().slice(0,24);if(!was&&!S.loc.auto){")
rep("S.onboarded=true;S.installDate=today();","S.onboarded=true;if(!was)S.installDate=today();")
rep("}else UI.ob.pre.forEach(i=>{S.habits.push(mkHabit(PRESETS[i]))});save();","}else if(!was)UI.ob.pre.forEach(i=>{S.habits.push(mkHabit(PRESETS[i]))});save();")
rep("  case 'prem_open':","  case 'obreplay':UI.view='home';showOnb();UI.ob.name=S.name||'';window.scrollTo(0,0);break;\n  case 'prem_open':")
rep("  ${premCard()}\n","  ${premCard()}\n  <div class=\"card pad stack\" style=\"gap:10px\"><b style=\"font-family:var(--fd);font-size:18px\">Introduction</b><p class=\"muted small\">Revois l'écran d'accueil et le questionnaire. Tes données ne sont pas modifiées.</p><button class=\"btn ghost\" data-act=\"obreplay\">Revoir l'introduction</button></div>\n")
open('app.html','w',encoding='utf-8').write(s)

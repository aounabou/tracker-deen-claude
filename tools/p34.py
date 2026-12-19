p='app.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
# time overrides in hourPlan
rep("items.push({kind:'am',sug:1,start:Math.round((t.fajr+.33)*60),dur:15,done:!!d.am});","items.push({kind:'am',sug:1,start:sugStart('am',t),dur:15,done:!!d.am});")
rep("items.push({kind:'quran',sug:1,start:Math.round((t.fajr+.75)*60),dur:20,done:!!d.quran.done});","items.push({kind:'quran',sug:1,start:sugStart('quran',t),dur:20,done:!!d.quran.done});")
rep("items.push({kind:'pm',sug:1,start:Math.round((t.asr+.33)*60),dur:15,done:!!d.pm});","items.push({kind:'pm',sug:1,start:sugStart('pm',t),dur:15,done:!!d.pm});")
rep("function hourPlan(k){","""const SUGN={am:'Adhkar du matin',quran:'Lecture du Coran',pm:'Adhkar du soir'};
function sugAuto(w,t){return Math.round((w==='am'?t.fajr+.33:w==='quran'?t.fajr+.75:t.asr+.33)*60)}
function sugStart(w,t){const v=S.settings.sug&&S.settings.sug[w];return v?tmin(v):sugAuto(w,t)}
function sugSheet(){const w=SHEET.w,cur=minT(sugStart(w,ptimes(today()))),custom=!!(S.settings.sug&&S.settings.sug[w]);
  return `<h2 style="font-size:24px">${SUGN[w]}</h2><p class="muted small" style="margin:6px 0 14px">${custom?'Tu as choisi cet horaire.':w==='pm'?"Placé automatiquement un peu après l'Asr.":w==='am'?'Placé automatiquement un peu après le Fajr.':'Placé automatiquement après les adhkar du matin.'} Choisis l'heure qui te convient.</p><div class="row-flex" style="gap:10px;margin-bottom:14px"><input type="time" id="sugt" data-bind="sugtime" value="${cur}" aria-label="Heure"></div><div class="stack" style="gap:8px"><button class="btn block" data-act="sugdone">Terminé</button>${custom?`<button class="btn soft block" data-act="sugauto">Revenir à l'horaire automatique</button>`:''}</div>`}
function hourPlan(k){""")
# time column as button for suggestions
rep('<span class="tlt">${minT(it.start)}</span><span class="tlp">${ico}</span><button class="tlm" data-act="${mact}"','${it.sug&&!lock?`<button class="tlt tls" data-act="sugt" data-w="${it.kind}" aria-label="Changer l\'horaire">${minT(it.start)}</button>`:`<span class="tlt">${minT(it.start)}</span>`}<span class="tlp">${ico}</span><button class="tlm" data-act="${mact}"')
rep(".tlt{font-size:12.5px;",".tls{background:none;border:0;padding:0;font-family:inherit;cursor:pointer;text-decoration:underline dotted;text-underline-offset:4px;text-decoration-color:var(--ink3)}\n.tlt{font-size:12.5px;")
# sheet
rep("  else if(SHEET.type==='task')h=taskSheet();","  else if(SHEET.type==='task')h=taskSheet();\n  else if(SHEET.type==='sugt')h=sugSheet();")
# actions
rep("  case 'qpace':","  case 'sugt':openSheet({type:'sugt',w:D.w});break;\n  case 'sugdone':closeSheet();break;\n  case 'sugauto':{const w=SHEET&&SHEET.w;if(w)commit(()=>{if(S.settings.sug)delete S.settings.sug[w]});closeSheet();break}\n  case 'qpace':")
# change handler
rep("else if(b==='htimeset')","else if(b==='sugtime'){const w=SHEET&&SHEET.w;if(w&&/^\\d\\d:\\d\\d$/.test(t.value)){S.settings.sug=S.settings.sug||{};S.settings.sug[w]=t.value;save();render();renderSheet()}}else if(b==='htimeset')")
open(p,'w',encoding='utf8').write(s)

s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
rep('<div class="stack" style="gap:8px"><input type="email" data-bind="acctmail"','<div class="stack" style="gap:8px"><p class="small" id="amsg" role="status" style="margin:0;font-weight:600;color:${UI.amerr?\'#d9534f\':\'var(--accent)\'}">${esc(UI.amsg||\'\')}</p><input type="email" data-bind="acctmail"')
rep("  case 'signup':case 'signin':{","  case 'signup':case 'signin':{UI.amsg='';")
rep("if(!sb){toast('Le serveur est injoignable depuis cet écran.');break}if(!/^\\S+@\\S+\\.\\S+$/.test(m)){toast('Entre une adresse email valide.');break}if(pw.length<8){toast('Mot de passe : 8 caractères minimum.');break}",
"if(!sb){acctMsg(\"Le serveur est injoignable depuis cet écran. Ouvre l'app depuis son adresse GitHub Pages (ou l'app iPhone) pour te connecter.\",1);break}if(!/^\\S+@\\S+\\.\\S+$/.test(m)){acctMsg('Entre une adresse email valide.',1);break}if(pw.length<8){acctMsg('Choisis un mot de passe de 8 caractères minimum.',1);break}acctMsg(a==='signup'?'Création du compte…':'Connexion…');")
rep("toast(r.data&&r.data.session?'Compte créé ✓':'Compte créé. Confirme ton email, puis connecte-toi.')}","acctMsg(r.data&&r.data.session?'Compte créé ✓':'Compte créé. Ouvre l\\'email que tu viens de recevoir, confirme ton adresse, puis reviens te connecter ici.')}")
rep("toast('Connecté ✓')}UI.pw=''}catch(e){toast(/fetch|network|load failed/i.test(e.message||'')?\"Serveur bloqué dans cet aperçu. Ouvre l'app depuis son adresse GitHub Pages.\":esc(e.message||'Connexion impossible'))}})();break}",
"acctMsg('Connecté ✓')}UI.pw=''}catch(e){acctMsg(/fetch|network|load failed/i.test(e.message||'')?\"Serveur bloqué dans cet aperçu. Ouvre l'app depuis son adresse GitHub Pages.\":/Invalid login/i.test(e.message||'')?'Email ou mot de passe incorrect. Si tu viens de créer ton compte, confirme d\\'abord ton email.':/not confirmed/i.test(e.message||'')?'Ton email n\\'est pas encore confirmé. Ouvre le message reçu et clique sur le lien.':(e.message||'Connexion impossible'),1)}})();break}")
rep("function wdgGallery(nx){","function acctMsg(t,err){UI.amsg=t;UI.amerr=!!err;const e=document.getElementById('amsg');if(e){e.textContent=t;e.style.color=err?'#d9534f':'var(--accent)'}toast(esc(t))}\nfunction wdgGallery(nx){")
open('app.html','w',encoding='utf-8').write(s)

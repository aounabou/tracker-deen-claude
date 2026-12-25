# Widgets iPhone (WidgetKit)

Quatre widgets : **Prochaine prière** (petit compte à rebours + écran verrouillé en ligne et rectangulaire), **Horaires de prière** (petit liste, moyen rangée avec compte à rebours, grand deux colonnes, prière en cours surlignée), **Mes tâches** (petit = 1 tâche, moyen = 3) et **Ma journée** (anneau de %). Style clair, sombre automatique.
L'app web calcule les données (`__td.wd()`), le pont natif `TDWidget` les écrit dans un App Group partagé, les widgets les lisent.

## Étapes (Mac + Xcode, une seule fois)
1. `cd mobile && npm install && npm run build && npx cap add ios && bash scripts/patch-native.sh && bash scripts/install-widgets-ios.sh && npx cap sync`
2. `npx cap open ios`
3. Cible **App** : *Signing & Capabilities* → **+ Capability → App Groups** → ajoute `group.app.trackerdeen.mobile`. Dans *Build Settings*, `Code Signing Entitlements` = `App/App.entitlements`. Ajoute `WidgetBridgePlugin.swift` et `MainViewController.swift` à la cible si Xcode ne les a pas pris (glisser dans le dossier App, case « App » cochée).
4. *File → New → Target → Widget Extension*, nom `TDWidgets`, **décoche** « Include Live Activity » et « Include Configuration App Intent ». Supprime les fichiers Swift générés par Xcode et ajoute `ios/App/TDWidgets/TDWidgets.swift` à cette cible.
5. Cible **TDWidgets** : *Signing & Capabilities* → **App Groups** → coche le même `group.app.trackerdeen.mobile`. `Code Signing Entitlements` = `TDWidgets/TDWidgets.entitlements`. *Minimum Deployments* **iOS 16.0** (nécessaire pour l'écran verrouillé).
6. Lance sur ton iPhone, puis écran d'accueil → appui long → **+** → *Tracker Deen*.

Le groupe doit aussi être créé sur developer.apple.com (Identifiers → App Groups) ; Xcode le fait seul avec la signature automatique.

## À savoir
- Ouvre l'app une fois : elle envoie les données. Elles se rafraîchissent à chaque ouverture, à chaque changement (tâche cochée, prière validée) et toutes les 30 min environ.
- Les compteurs « dans 2 h » avancent seuls dans le widget. Les prières sont envoyées pour les 3 prochains jours.
- Fichiers non compilés ici (pas de Mac) : si Xcode signale une erreur, envoie-moi le message.

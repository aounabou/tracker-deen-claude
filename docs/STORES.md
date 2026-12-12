# Mise en ligne App Store + Google Play

## ⚠ Licence des polices du Coran
Le lecteur de Mushaf de Médine utilise les polices QCF4 du Complexe du Roi Fahd. Leur usage commercial et leur redistribution exigent une autorisation écrite (https://qurancomplex.gov.sa). À obtenir AVANT de publier sur les stores avec abonnement. Sinon, repasser sur le texte Hafs libre (CC BY 4.0), déjà prévu en repli.

## 0. Ce qu'il te faut (une seule fois)
- Apple Developer Program (99 $/an) et Google Play Console (25 $ une fois).
- Un Mac avec Xcode pour iOS (ou un service de build cloud type Codemagic). Android se compile sur n'importe quel ordinateur avec Android Studio.
- Un compte RevenueCat (gratuit au départ).
- Une adresse e-mail de contact réelle, et ton nom ou ta société : remplace `[NOM / SOCIÉTÉ À COMPLÉTER]` dans `privacy.html` et `terms.html`, et `CONTACT` dans `index.html`.

## 1. Construire les apps
```
cd mobile
npm install
npm run build
npx cap add ios        # Mac uniquement
npx cap add android
./scripts/patch-native.sh   # permissions + textes caméra/position (une fois)
npm run assets         # icônes + splash : mets resources/icon.png (1024x1024) et resources/splash.png (2732x2732)
npm run ios            # ouvre Xcode
npm run android        # ouvre Android Studio
```
Chaque changement de l'app : copier `app.html` vers `index.html`, puis `npm run sync`.
Dans Xcode : Signing & Capabilities > ton équipe, ajoute la capability **In-App Purchase**. Identifiant d'app : `app.trackerdeen.mobile` (à changer si tu veux ton propre nom de domaine inversé, dans `capacitor.config.json`).

## 2. RevenueCat
1. Crée le projet, ajoute l'app iOS et l'app Android (même identifiant).
2. App Store Connect > Abonnements : crée un groupe et 1 à 2 produits (ex. `premium_monthly`, `premium_yearly`). Google Play > Monétisation > Abonnements : idem.
3. RevenueCat > Products : importe-les, crée l'entitlement **`premium`** et rattache-les. Crée une Offering « default » avec les packages.
4. Copie les clés SDK **publiques** (`appl_…`, `goog_…`) dans `mobile/native/config.js`. Ne mets jamais une clé secrète dans l'app.
5. Teste avec un compte Sandbox (iOS) / testeur de licence (Android).
La carte « Premium » de l'app (Réglages) apparaît seulement dans l'app native et une fois les clés renseignées.

## 3. Pièges de validation à connaître
**Apple**
- 5.1.1(v) Suppression de compte dans l'app : fait (Niveau > Supprimer mon compte).
- 3.1.1 Achats intégrés obligatoires pour tout contenu numérique/abonnement (RevenueCat les utilise). Les produits **physiques** de la boutique peuvent être payés autrement, mais les points ne doivent pas pouvoir s'acheter en argent, ni débloquer du contenu numérique payant.
- Bouton « Restaurer mes achats » : fait.
- Les liens vers la confidentialité et les CGU dans l'app et dans la fiche store : faits (Réglages > Légal). Dans la fiche, utilise l'URL `https://aounabou.github.io/tracker-deen-claude/privacy.html`.
- 4.2 « Fonctionnalité minimale » : une app qui n'est qu'un site est refusée. Ici l'app a des notifications natives, la caméra, le mode hors ligne, les achats : décris-le dans les notes de review.
- Compte de démonstration : donne à la review un e-mail/mot de passe de test dans « Notes pour la review ».
- Données de santé/religion : remplis « App Privacy » honnêtement : e-mail, photos, contenu utilisateur, achats, identifiants ; aucun suivi publicitaire.
- Classification : 4+ ou 9+. Pas de contenu généré par les utilisateurs visible par d'autres.
- Le texte coranique doit être exact : nous utilisons une source reconnue (quranenc.com, CC BY 4.0) et la citons.

**Google Play**
- Formulaire « Sécurité des données » : e-mail, photos, achats ; données chiffrées en transit ; suppression possible. Donne l'URL de suppression de compte (la page de confidentialité l'explique) ; Google demande une URL web : héberge une page courte « Supprimer mon compte » ou utilise `privacy.html#7`.
- Test fermé obligatoire pour les nouveaux comptes personnels : 12 testeurs pendant 14 jours avant la production.
- Cible API 35 minimum (Capacitor 7 le gère).
- Déclaration « Publicité » : non. « Application d'actualités » : non.

## 4. Fiche store (texte prêt à coller)
**Nom** : Tracker Deen
**Sous-titre (30 car.)** : Prière, Coran, habitudes
**Description courte (80)** : Ton quotidien de musulman, avec douceur : prières, Coran, dhikr, habitudes.
**Description** :
Tracker Deen t'aide à tenir tes habitudes d'ibadah et de vie, sans culpabilité.
• Heures de prière selon ta ville et ta méthode de calcul, rappels à l'heure
• Coran en arabe (Hafs), lecture dans l'app, minuteur de lecture
• Adhkar du matin et du soir avec texte complet et prononciation, tasbih
• Agenda heure par heure, tâches, habitudes (travail, sport, santé)
• XP, niveaux et série : plus tu es régulier, plus tu progresses
• Preuves simples (photo du tapis, minuteur) pour des points honnêtes
Premium : options supplémentaires, abonnement géré via ton compte Apple / Google.
**Mots-clés iOS** : prière,salat,coran,dhikr,adhkar,islam,habitudes,ramadan,tasbih,musulman
**Catégorie** : Style de vie (ou Productivité)
**Notes pour la review Apple** : « L'app fonctionne sans compte. Un compte (fourni : …) sert à la boutique et aux points. Photos : uniquement des preuves optionnelles de prière. Suppression de compte : onglet Niveau. »

## 5. Avant de soumettre
- [ ] Mentions légales complétées (nom, contact)
- [ ] Clés RevenueCat renseignées, achat sandbox testé, restauration testée
- [ ] Secret `ANTHROPIC_API_KEY` posé dans Supabase, Site URL Supabase réglée
- [ ] Suppression de compte testée sur un compte de test
- [ ] Captures d'écran (iPhone 6,9", iPad si supporté, Android téléphone)
- [ ] Icône 1024×1024 sans transparence

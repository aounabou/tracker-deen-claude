# Tracker Deen

Habit tracker islamique en français : prières (photo du tapis), Quran (minuteur), adhkar complets, XP / niveaux / points, agenda.

- `index.html` : l'app (un seul fichier). À servir via GitHub Pages pour que la connexion au serveur fonctionne.
- `review.html` : page de relecture des preuves (réservée aux relecteurs).
- `supabase/` : migrations SQL (0001 à 0003) et fonction `review-pending` (relecture IA).
- `versions/`, `tools/` : anciennes versions et scripts de génération.

## Mise en route
1. GitHub : Settings > Pages > Deploy from a branch > `main` / root.
2. Supabase > Authentication > URL Configuration : Site URL = l'adresse GitHub Pages.
3. Supabase > Edge Functions > Secrets : ajouter `ANTHROPIC_API_KEY` (relecture IA des photos).
4. S'inscrire dans l'app, puis ajouter son compte dans la table `admins` pour accéder à `review.html`.

## Coran (lecteur intégré)
Texte arabe Hafs ʿan ʿĀṣim, Mushaf 604 pages. Source : The Noble Qur'an Encyclopedia (quranenc.com), licence CC BY 4.0, via le paquet npm `quran-json` ; pagination via `quran-meta`.

## Mobile et stores
Voir `docs/STORES.md` (build iOS/Android, RevenueCat, checklist Apple/Google, textes de fiche), `mobile/`, `privacy.html`, `terms.html`.

## Mushaf de Médine (lecteur)
Mise en page exacte du Mushaf de Médine (1441 H, 604 pages, 15 lignes) : données de pages MIT de `quran-qcf4` (Mohamad Hajj Rabee). Les **polices QCF4** (calligraphie Uthman Taha, Complexe du Roi Fahd) ne sont **pas** dans ce dépôt : elles sont chargées depuis le CDN npm de `quran-qcf4`. Leur licence interdit la redistribution et l'usage commercial sans autorisation des ayants droit : **obtenir l'autorisation écrite du Complexe du Roi Fahd avant toute publication commerciale** (voir docs/STORES.md). Si les polices ne se chargent pas, l'app retombe sur le texte Hafs (quran-json, CC BY 4.0).

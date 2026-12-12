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

# Backend Supabase (étape 1)

1. Crée un projet sur supabase.com (région UE).
2. Ouvre l'éditeur SQL et exécute `migrations/0001_init.sql`.
3. Active la connexion par email (Authentication > Providers).
4. Les actions arrivent en `pending`. Une relecture (IA ou personne, via la clé service) passe la ligne en `approved` ou `rejected`.
5. Les points ne sont calculés que par `points_balance()` : 0 avant 30 jours consécutifs d'actions approuvées.

Statut : migration écrite, pas encore exécutée ni testée sur une vraie base. L'app (index.html) n'est pas encore branchée sur le serveur.

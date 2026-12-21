-- Offre « À vie » limitée à 100 places : une ligne par achat réel confirmé (webhook RevenueCat).
create table if not exists public.offer_claims (
  id bigserial primary key,
  offer text not null default 'lifetime',
  event_id text not null unique,
  created_at timestamptz not null default now()
);
alter table public.offer_claims enable row level security;
-- Aucune policy : seul le service role (edge functions) lit et écrit.

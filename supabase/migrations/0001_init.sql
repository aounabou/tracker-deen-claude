-- Tracker Deen : base serveur (comptes, preuves, validation, points)
-- À exécuter dans l'éditeur SQL de Supabase. Les points ne sont JAMAIS calculés côté appareil.

create table public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  display_name text,
  tz text not null default 'Europe/Paris',
  created_at timestamptz not null default now()
);

create table public.actions (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  kind text not null check (kind in ('prayer','quran','adhkar','dhikr')),
  subtype text,                                 -- fajr|dhuhr|asr|maghrib|isha | am|pm
  day date not null,                            -- jour calculé côté serveur
  status text not null default 'pending' check (status in ('pending','approved','rejected')),
  xp int not null default 0,                    -- fixé par le serveur, jamais par le client
  proof_path text,                              -- chemin dans le bucket privé "proofs"
  meta jsonb not null default '{}'::jsonb,      -- pages, minutes, nombre de dhikr…
  created_at timestamptz not null default now(),
  reviewed_at timestamptz
);
create index on public.actions (user_id, day) where status = 'approved';

create table public.spends (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  pts int not null check (pts > 0),
  label text not null,
  created_at timestamptz not null default now()
);

-- Horodatage, jour et XP imposés par le serveur à l'insertion.
create function public.actions_before_insert() returns trigger language plpgsql as $$
declare tzname text;
begin
  select tz into tzname from public.profiles where id = new.user_id;
  new.created_at := now();
  new.day := (now() at time zone coalesce(tzname, 'Europe/Paris'))::date;
  new.status := 'pending';
  new.reviewed_at := null;
  new.xp := case new.kind
    when 'prayer' then 20
    when 'quran'  then 25
    when 'adhkar' then 15
    when 'dhikr'  then least(100, coalesce((new.meta->>'count')::int, 0) / 50)
  end;
  -- Garde-fous : 1 page max / 2 min de lecture.
  if new.kind = 'quran' and coalesce((new.meta->>'pages')::int, 0) > coalesce((new.meta->>'minutes')::int, 0) / 2 then
    raise exception 'pages incompatibles avec la durée de lecture';
  end if;
  -- Une preuve photo est obligatoire pour une prière à l'heure et pour un dhikr externe.
  if new.kind in ('prayer') and new.proof_path is null then
    raise exception 'photo obligatoire';
  end if;
  return new;
end $$;
create trigger actions_bi before insert on public.actions
  for each row execute function public.actions_before_insert();

-- Sécurité (RLS) : l'utilisateur crée et lit ses lignes, rien d'autre.
alter table public.profiles enable row level security;
alter table public.actions  enable row level security;
alter table public.spends   enable row level security;

create policy "profil: lecture/écriture perso" on public.profiles
  for all using (id = auth.uid()) with check (id = auth.uid());
create policy "actions: lecture perso" on public.actions
  for select using (user_id = auth.uid());
create policy "actions: insertion perso" on public.actions
  for insert with check (user_id = auth.uid());
create policy "dépenses: lecture perso" on public.spends
  for select using (user_id = auth.uid());
-- Pas de policy update/delete : seule la clé service (relecture photos) peut approuver ou rejeter.

-- Plus longue série de jours consécutifs avec au moins 1 action approuvée.
create function public.best_streak(uid uuid) returns int
language sql stable security definer set search_path = public as $$
  with d as (select distinct day from actions where user_id = uid and status = 'approved'),
       g as (select day - (row_number() over (order by day))::int as grp from d)
  select coalesce(max(c), 0)::int from (select count(*) c from g group by grp) s
$$;

-- Points utilisables : 0 tant que la série de 30 jours n'a pas été atteinte.
create function public.points_balance() returns int
language sql stable security definer set search_path = public as $$
  select case when public.best_streak(auth.uid()) >= 30 then greatest(0,
    (select coalesce(sum(xp), 0) from actions where user_id = auth.uid() and status = 'approved')
    - (select coalesce(sum(pts), 0) from spends where user_id = auth.uid()))
  else 0 end
$$;

-- Dépense atomique (utilisée par la future boutique).
create function public.spend_points(p_pts int, p_label text) returns int
language plpgsql security definer set search_path = public as $$
begin
  if p_pts <= 0 or public.points_balance() < p_pts then raise exception 'points insuffisants'; end if;
  insert into spends (user_id, pts, label) values (auth.uid(), p_pts, p_label);
  return public.points_balance();
end $$;

-- Bucket privé pour les photos (dossier = id de l'utilisateur).
insert into storage.buckets (id, name, public) values ('proofs', 'proofs', false) on conflict do nothing;
create policy "preuves: dépôt perso" on storage.objects for insert
  with check (bucket_id = 'proofs' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "preuves: lecture perso" on storage.objects for select
  using (bucket_id = 'proofs' and (storage.foldername(name))[1] = auth.uid()::text);

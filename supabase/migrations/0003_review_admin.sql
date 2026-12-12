create table public.admins (user_id uuid primary key references auth.users(id) on delete cascade);
alter table public.admins enable row level security;

create function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid())
$$;
revoke all on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

alter table public.actions
  add column ai_verdict jsonb,
  add column reviewer text check (reviewer in ('ai','rule','human')),
  add column review_note text;

create policy "actions: relecture admin (lecture)" on public.actions for select using (public.is_admin());
create policy "actions: relecture admin (maj)" on public.actions for update using (public.is_admin()) with check (public.is_admin());
create policy "profils: lecture admin" on public.profiles for select using (public.is_admin());
create policy "preuves: lecture admin" on storage.objects for select using (bucket_id = 'proofs' and public.is_admin());

create function public.review_action(p_id bigint, p_status text, p_note text default null) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'réservé aux relecteurs'; end if;
  if p_status not in ('approved','rejected') then raise exception 'statut invalide'; end if;
  update actions set status = p_status, reviewer = 'human', review_note = p_note, reviewed_at = now() where id = p_id;
end $$;
revoke all on function public.review_action(bigint, text, text) from public, anon;
grant execute on function public.review_action(bigint, text, text) to authenticated;

create function public.my_status() returns jsonb
language sql stable security definer set search_path = public as $$
  with d as (select distinct day from actions where user_id = auth.uid() and status = 'approved'),
       g as (select day, day - (row_number() over (order by day))::int as grp from d),
       last as (select grp from g order by day desc limit 1)
  select jsonb_build_object(
    'best', public.best_streak(auth.uid()),
    'run', case when (select max(day) from d) >= current_date - 1
             then (select count(*) from g where grp = (select grp from last)) else 0 end,
    'pts', public.points_balance(),
    'xp', public.approved_xp(auth.uid()),
    'pending', (select count(*) from actions where user_id = auth.uid() and status = 'pending'),
    'rejected', (select count(*) from actions where user_id = auth.uid() and status = 'rejected'))
$$;
revoke all on function public.my_status() from public, anon;
grant execute on function public.my_status() to authenticated;

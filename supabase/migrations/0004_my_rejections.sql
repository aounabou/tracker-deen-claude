-- Permet à l'app de savoir quelles actions ont été refusées (et pourquoi) pour retirer la validation locale.
create function public.my_rejections() returns table(id bigint, kind text, subtype text, day date, note text)
language sql stable security definer set search_path = public as $$
  select id, kind, subtype, day, coalesce(review_note, ai_verdict->>'summary', ai_verdict->>'reason')
  from actions
  where user_id = auth.uid() and status = 'rejected' and day >= current_date - 30
  order by id desc limit 100
$$;
revoke all on function public.my_rejections() from public, anon;
grant execute on function public.my_rejections() to authenticated;

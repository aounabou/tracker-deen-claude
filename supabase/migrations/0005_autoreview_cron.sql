-- Relecture automatique : toutes les minutes, s'il y a des actions en attente, on appelle review-pending.
create extension if not exists pg_cron with schema pg_catalog;
create extension if not exists pg_net with schema extensions;

select cron.unschedule(jobid) from cron.job where jobname = 'review-pending-every-minute';
select cron.schedule(
  'review-pending-every-minute',
  '* * * * *',
  $$
  select net.http_post(
    url := 'https://yfhbjyejstnlnqeysmbp.supabase.co/functions/v1/review-pending',
    headers := '{"Content-Type":"application/json"}'::jsonb,
    body := '{}'::jsonb
  )
  where exists (select 1 from public.actions where status = 'pending' and reviewer is null);
  $$
);

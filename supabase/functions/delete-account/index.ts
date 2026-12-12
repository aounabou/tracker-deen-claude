// Suppression de compte demandée depuis l'app (obligatoire Apple 5.1.1(v) et Google Play).
// Efface : photos (storage), actions, dépenses, profil, rôle admin, puis l'utilisateur Auth.
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';

const cors = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
};

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors });
  try {
    const url = Deno.env.get('SUPABASE_URL')!;
    const authHeader = req.headers.get('Authorization') ?? '';
    const asUser = createClient(url, Deno.env.get('SUPABASE_ANON_KEY')!, { global: { headers: { Authorization: authHeader } } });
    const { data: u, error: ue } = await asUser.auth.getUser();
    if (ue || !u?.user) return new Response(JSON.stringify({ error: 'unauthorized' }), { status: 401, headers: cors });
    const uid = u.user.id;

    const admin = createClient(url, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!);

    // 1. Photos : dossier proofs/<uid>/
    const { data: files } = await admin.storage.from('proofs').list(uid, { limit: 1000 });
    if (files?.length) await admin.storage.from('proofs').remove(files.map((f) => `${uid}/${f.name}`));
    // 2. Lignes (ordre indifférent si pas de FK bloquante ; on tente tout)
    for (const t of ['spends', 'actions', 'admins']) await admin.from(t).delete().eq('user_id', uid);
    await admin.from('profiles').delete().eq('id', uid);
    // 3. Compte Auth
    const { error } = await admin.auth.admin.deleteUser(uid);
    if (error) throw error;
    return new Response(JSON.stringify({ ok: true }), { headers: { ...cors, 'Content-Type': 'application/json' } });
  } catch (e) {
    return new Response(JSON.stringify({ error: String(e) }), { status: 500, headers: cors });
  }
});

import { createClient } from "https://esm.sh/@supabase/supabase-js@2.45.4";
// Places restantes de l'offre « À vie ». Public, lecture seule.
const TOTAL = 100;
const cors = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type" };
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  try {
    const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const { count, error } = await sb.from("offer_claims").select("id", { count: "exact", head: true }).eq("offer", "lifetime");
    if (error) throw error;
    const sold = count ?? 0;
    return new Response(JSON.stringify({ total: TOTAL, sold, left: Math.max(0, TOTAL - sold) }), { headers: { ...cors, "Content-Type": "application/json", "Cache-Control": "public, max-age=30" } });
  } catch (e) {
    return new Response(JSON.stringify({ error: "indisponible" }), { status: 500, headers: { ...cors, "Content-Type": "application/json" } });
  }
});

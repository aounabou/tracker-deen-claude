import { createClient } from "https://esm.sh/@supabase/supabase-js@2.45.4";
// Webhook RevenueCat : compte chaque achat « À vie » réel (un event_id = une place).
// Dans RevenueCat > Integrations > Webhooks : URL de cette fonction + en-tête Authorization = valeur du secret RC_WEBHOOK_SECRET.
Deno.serve(async (req) => {
  const secret = Deno.env.get("RC_WEBHOOK_SECRET");
  if (!secret || req.headers.get("authorization") !== secret) return new Response("forbidden", { status: 403 });
  try {
    const body = await req.json();
    const ev = body?.event;
    if (!ev) return new Response("ok");
    const pid = String(ev.product_id || "").toLowerCase();
    const buy = ev.type === "NON_RENEWING_PURCHASE" || ev.type === "INITIAL_PURCHASE";
    if (buy && pid.includes("lifetime") && ev.environment !== "SANDBOX") {
      const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
      await sb.from("offer_claims").upsert({ offer: "lifetime", event_id: String(ev.id) }, { onConflict: "event_id", ignoreDuplicates: true });
    }
    return new Response("ok");
  } catch (e) { return new Response("error", { status: 500 }); }
});

// Supabase Edge Function "notify" (deploy with "Verify JWT" turned OFF).
// GET  -> { publicKey } for the portal's "Turn on notifications" button (keys are made on first use).
// POST { id } -> sends a push for that client_docs row, at most once (called by the client_docs trigger).
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false },
});
const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};
const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors, "Content-Type": "application/json" } });

async function getKeys() {
  const found = await db.from("push_keys").select("*").eq("id", 1).maybeSingle();
  if (found.data) return found.data;
  const k = webpush.generateVAPIDKeys();
  await db.from("push_keys").insert({ id: 1, public_key: k.publicKey, private_key: k.privateKey });
  const again = await db.from("push_keys").select("*").eq("id", 1).single(); // in case two calls raced
  if (again.error) throw again.error;
  return again.data;
}

// deno-lint-ignore no-explicit-any
function message(doc: any) {
  const d = doc.data || {};
  if (doc.kind === "report") {
    const items = Array.isArray(d.items) ? d.items : [];
    const flagged = items.filter((i: { status: string }) => i.status === "soon" || i.status === "urgent");
    const urgent = flagged.some((i: { status: string }) => i.status === "urgent");
    const where = d.address || "your home";
    const n = flagged.length;
    return {
      title: urgent ? "Action needed at your home" : "Your visit report is ready",
      body: n
        ? `We checked ${where}. ${n} item${n > 1 ? "s need" : " needs"} your OK.`
        : `We checked ${where}. Everything looked good.`,
      tag: "report-" + doc.id,
    };
  }
  if (doc.kind === "statement") {
    const total = Number(d.total) || 0;
    return {
      title: "Your statement is ready",
      body: `${d.period || "Your statement"}${total ? ": $" + total.toFixed(2) + " due" : ""}.`,
      tag: "statement-" + doc.id,
    };
  }
  return null;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  try {
    const keys = await getKeys();
    if (req.method === "GET") return json({ publicKey: keys.public_key });

    const { id } = await req.json();
    if (!id) return json({ skip: "no id" }, 400);
    const { data: doc } = await db.from("client_docs").select("*").eq("id", id).maybeSingle();
    if (!doc) return json({ skip: "no such document" });
    const msg = message(doc);
    if (!msg) return json({ skip: "not a report or statement" });
    const logged = await db.from("push_log").insert({ doc_id: id });
    if (logged.error) return json({ skip: "already sent" });

    const { data: access } = await db.from("client_access").select("email").eq("home_id", doc.home_id);
    const emails = [...new Set((access || []).map((a: { email: string }) => String(a.email).toLowerCase()))];
    if (!emails.length) return json({ sent: 0 });
    const { data: subs } = await db.from("push_subs").select("*").in("email", emails);

    webpush.setVapidDetails("mailto:hello@hearthhomewatch.com", keys.public_key, keys.private_key);
    let sent = 0;
    for (const s of subs || []) {
      try {
        await webpush.sendNotification(
          { endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } },
          JSON.stringify({ ...msg, url: "/portal" }),
        );
        sent++;
      } catch (e) {
        const code = (e as { statusCode?: number }).statusCode;
        if (code === 404 || code === 410) await db.from("push_subs").delete().eq("endpoint", s.endpoint);
      }
    }
    return json({ sent });
  } catch (e) {
    return json({ error: String(e) }, 500);
  }
});

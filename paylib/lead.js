// POST /api/lead {source, name, mobile, ...} -> saves one lead row in Dhruv's Google Sheet.
// The sheet's Apps Script web-app link lives only in the Cloudflare secret LEAD_HOOK (never in this public repo).
// Called by the app (free summary, mobile check, report checkout/creation) and by the Lovable website
// (enquiries and orders). Sent as text/plain so browsers skip the CORS preflight.
import { json, preflight } from "./shared.js";

const SOURCES = ["free_summary", "mobile_check", "checkout", "paid", "report", "website_enquiry", "website_order", "website_paid", "chat"];
const FIELDS = ["name", "mobile", "email", "dob", "time", "place", "gender", "kind", "amount", "payment_id", "order_id", "lang", "message", "page"];

export function cleanLead(b) {
  if (!b || typeof b !== "object" || !SOURCES.includes(b.source)) return null;
  const out = { source: b.source };
  for (const k of FIELDS) if (b[k] != null && b[k] !== "") out[k] = String(b[k]).replace(/[\r\n\t]+/g, " ").slice(0, k === "message" ? 1000 : 120);
  if (out.mobile) out.mobile = out.mobile.replace(/\D/g, "").replace(/^(91|0)(?=\d{10}$)/, "");
  if (!/^\d{10}$/.test(out.mobile || "") && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(out.email || "")) return null; // need a way to reach them
  return out;
}

// Forward to the Google Sheet. Never throws: a missing or broken sheet must not break payments or reports.
export async function saveLead(env, lead) {
  if (!env.LEAD_HOOK || !lead) return false;
  try {
    const r = await fetch(env.LEAD_HOOK, { method: "POST", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(lead) });
    return r.ok;
  } catch { return false; }
}

export const onRequestOptions = preflight;
export async function onRequestPost({ request, env, ctx }) {
  let b; try { b = JSON.parse(await request.text()); } catch { return json({ error: "bad request" }, 400); }
  const lead = cleanLead(b);
  if (!lead) return json({ error: "bad request" }, 400);
  const p = saveLead(env, lead);
  if (ctx) ctx.waitUntil(p); else await p;
  return json({ ok: true });
}

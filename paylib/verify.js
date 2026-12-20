// POST /api/verify {order_id, payment_id, signature} -> checks Razorpay's signature with the
// secret key, reads the order's own notes (so the client can't change mobile/kind), and returns
// a signed unlock code for "mobile|kind|dob".
import { FEES, json, preflight, rzpAuth, hmacHex, signCode } from "./shared.js";
import { cleanLead, saveLead } from "./lead.js";

export const onRequestOptions = preflight;
export async function onRequestPost({ request, env, ctx }) {
  let b; try { b = await request.json(); } catch { return json({ error: "bad request" }, 400); }
  const { order_id, payment_id, signature } = b || {};
  if (!order_id || !payment_id || !signature) return json({ error: "bad request" }, 400);
  const want = await hmacHex(env.RAZORPAY_KEY_SECRET, `${order_id}|${payment_id}`);
  if (want !== String(signature).toLowerCase()) return json({ error: "payment not verified" }, 400);
  const r = await fetch(`https://api.razorpay.com/v1/orders/${encodeURIComponent(order_id)}`, { headers: { Authorization: rzpAuth(env) } });
  if (!r.ok) return json({ error: "payment not verified" }, 502);
  const o = await r.json();
  const { mobile, kind, dob } = o.notes || {};
  if (!FEES[kind] || o.amount !== FEES[kind] * 100) return json({ error: "payment not verified" }, 400);
  const code = await signCode(env, `${mobile}|${kind}|${dob}`);
  // Paid lead -> Google Sheet (name and place come from the order notes; the payment itself is already checked above).
  const p = saveLead(env, cleanLead({ source: "paid", mobile, dob, kind, name: o.notes.name, place: o.notes.place,
    amount: o.amount / 100, payment_id, order_id }));
  if (ctx) ctx.waitUntil(p);
  return json({ code, mobile, kind, dob });
}

// POST /api/verify {order_id, payment_id, signature} -> checks Razorpay's signature with the
// secret key, reads the order's own notes (so the client can't change mobile/kind), and returns
// a signed unlock code for "mobile|kind|dob".
import { FEES, json, preflight, rzpAuth, hmacHex, signCode } from "../../paylib/shared.js";

export const onRequestOptions = preflight;
export async function onRequestPost({ request, env }) {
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
  return json({ code, mobile, kind, dob });
}

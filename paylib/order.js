// POST /api/order {mobile, kind, dob} -> creates a Razorpay order for the fixed fee.
import { FEES, json, preflight, rzpAuth, okMobile, okDob } from "./shared.js";

export const onRequestOptions = preflight;
export async function onRequestPost({ request, env }) {
  let b; try { b = await request.json(); } catch { return json({ error: "bad request" }, 400); }
  const { mobile, kind, dob } = b || {};
  const name = String(b?.name || "").slice(0, 80), place = String(b?.place || "").slice(0, 80); // for the lead sheet only
  if (!FEES[kind] || !okMobile(mobile) || !okDob(dob)) return json({ error: "bad request" }, 400);
  const r = await fetch("https://api.razorpay.com/v1/orders", {
    method: "POST",
    headers: { Authorization: rzpAuth(env), "Content-Type": "application/json" },
    body: JSON.stringify({ amount: FEES[kind] * 100, currency: "INR", receipt: `bd_${Date.now()}`, notes: { mobile, kind, dob, name, place } }),
  });
  const o = await r.json();
  if (!r.ok) return json({ error: "payment setup failed" }, 502);
  return json({ order_id: o.id, amount: o.amount, key_id: env.RAZORPAY_KEY_ID });
}

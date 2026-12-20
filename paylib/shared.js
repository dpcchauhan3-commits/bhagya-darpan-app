// Shared helpers for the payment API (Cloudflare Pages Functions, free plan).
// Secrets live only in Cloudflare's environment variables, never in this public repo:
//   RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET, SIGNING_KEY (the backup text from admin.html),
//   LEAD_HOOK (optional: the Google Sheet Apps Script web-app link that stores leads, see leads/README.md)
export const FEES = { bd: 399, qa: 299, both: 599 }; // rupees — must match config.js

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
};
export const json = (body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", ...CORS } });
export const preflight = () => new Response(null, { status: 204, headers: CORS });

export function rzpAuth(env) {
  return "Basic " + btoa(`${env.RAZORPAY_KEY_ID}:${env.RAZORPAY_KEY_SECRET}`);
}

const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");

export async function hmacHex(secret, msg) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return hex(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(msg)));
}

// Same signature the app checks (ECDSA P-256 / SHA-256 over "mobile|kind|dob"), made with Dhruv's key.
export async function signCode(env, msg) {
  const j = JSON.parse(env.SIGNING_KEY);
  const key = await crypto.subtle.importKey("jwk", { kty: "EC", crv: "P-256", x: j.x, y: j.y, d: j.d, ext: true },
    { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  return b64u(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, key, new TextEncoder().encode(msg)));
}

export const okMobile = (m) => /^\d{10}$/.test(m || "");
export const okDob = (d) => /^\d{4}-\d{2}-\d{2}$/.test(d || "");

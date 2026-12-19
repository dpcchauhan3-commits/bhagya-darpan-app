// POST /api/chat {q, lang, facts, history} -> {answer}
// Optional AI mode for Ankmitra. Uses Cloudflare Workers AI through the Worker "AI" binding (free daily allowance,
// no API key, no monthly cost). Turn on: add "ai": { "binding": "AI" } to wrangler.jsonc (or Worker Settings > Bindings > Workers AI as "AI"),
// then set AI_CHAT: true in config.js. If the daily free allowance runs out, the app falls back to its own rules.
import { json, preflight } from "./shared.js";

export const onRequestOptions = preflight;
export async function onRequestPost({ request, env }) {
  if (!env.AI) return json({ error: "ai off" }, 503);
  let b; try { b = await request.json(); } catch { return json({ error: "bad request" }, 400); }
  const q = String(b?.q || "").slice(0, 500).trim();
  if (!q || !b.facts || typeof b.facts !== "object") return json({ error: "bad request" }, 400);
  const hi = b.lang === "hi";
  const f = b.facts, fees = f.fees || { bd: 399, qa: 299, both: 599 };
  const facts = JSON.stringify({ lagna: f.lagna, moon: f.moon, nakshatra: f.nakshatra, dasha: f.dasha, moolank: f.moolank, bhagyank: f.bhagyank,
    name_number: f.name_number, lucky: f.lucky, avoid: f.avoid, nature: f.nature, strengths: f.strengths, challenges: f.challenges,
    remedy: f.remedy, personal_years: f.personal_years, areas: f.areas }).slice(0, 6000);
  const system = `You are Ankmitra, the friendly astrology and numerology helper of "astronumerologybydhruv" (Dhruv Chaauhan).
Answer ONLY from the client's chart facts below; never invent planets, dates, or predictions that are not in them. Never give exact months or years: say those are worked out in the paid reports.
Keep answers short (max 90 words), warm and respectful, ${hi ? "in simple Hindi (Devanagari)" : "in simple English"}.
No medical, legal or financial guarantees; for serious health or legal matters advise a professional.
Where it fits, end with one gentle suggestion: Prashna Uttar ₹${fees.qa} (exact timing + remedy for their question), Bhagya Darpan ₹${fees.bd} (full 20-page book), or the Combo ₹${fees.both} for both (save ₹${fees.bd + fees.qa - fees.both}).
Client chart facts: ${facts}`;
  const hist = (Array.isArray(b.history) ? b.history : []).slice(-6)
    .filter(m => m && (m.role === "user" || m.role === "assistant")).map(m => ({ role: m.role, content: String(m.content || "").slice(0, 600) }));
  try {
    const r = await env.AI.run(env.AI_MODEL || "@cf/meta/llama-3.1-8b-instruct-fast", {
      messages: [{ role: "system", content: system }, ...hist, { role: "user", content: q }], max_tokens: 300, temperature: 0.4 });
    return json({ answer: String(r?.response || "").trim() });
  } catch (e) { return json({ error: "ai busy" }, 503); }
}

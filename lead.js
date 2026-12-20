// Sends a lead (who used the app) to Dhruv's Google Sheet through the Worker's /api/lead.
// Fire-and-forget: never blocks or breaks the app. The same lead is sent at most once a day per phone.
window.bdLead = function (lead) {
  try {
    const C = window.BD_CONFIG || {};
    if (C.LEADS === false) return;
    const base = (C.API_BASE || "").replace(/\/$/, "");
    if (!base && location.hostname.endsWith("github.io")) return; // no API on GitHub Pages without API_BASE
    const day = new Date().toISOString().slice(0, 10);
    const key = "bd_lead_" + [lead.source, lead.mobile, lead.dob, lead.kind, day].join("_");
    if (localStorage.getItem(key)) return;
    localStorage.setItem(key, "1");
    const body = JSON.stringify({ ...lead, lang: lead.lang || localStorage.getItem("ui") || "", page: location.pathname });
    fetch(base + "/api/lead", { method: "POST", headers: { "Content-Type": "text/plain" }, body, keepalive: true })
      .catch(() => localStorage.removeItem(key));
  } catch (e) { /* never break the app */ }
};

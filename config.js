// ===== Settings Dhruv can change =====
window.BD_CONFIG = {
  // Payment: client pays by UPI, sends screenshot on WhatsApp, gets a signed unlock code from Dhruv (admin.html).
  UPI_ID: "dpc.chauhan3-1@okaxis",
  UPI_NAME: "Dhruv Chaauhan",
  WHATSAPP: "918487045673",
  FEES: { bd: 399, qa: 299, both: 599 }, // rupees
  // Public key that checks unlock codes. Dhruv makes the key pair once in admin.html on his own phone
  // (the private key never leaves that phone) and sends this public key. Empty = no payment step (free trial).
  PUBLIC_KEY: "MYu8zYBXsXEy6QiOCSyZ6Chwh1X7X_MfitbxNZW-YMc.cKvlA0T12QNuv_yH2bTJclEGlYNHo_fr-bQxYupiS7g",
  // Automatic payment (Razorpay). Key ID is public (starts with rzp_live_ or rzp_test_); the secret key
  // goes ONLY into Cloudflare's settings. Empty = manual UPI + unlock code flow above.
  RAZORPAY_KEY_ID: "rzp_live_UDrmNGhmzSniyJ",
  // Where the payment API runs. Empty = same site (Cloudflare Pages). On GitHub Pages, put the pages.dev link here.
  API_BASE: "https://bhagya-darpan-app.dpc-chauhan3.workers.dev",
  // Ankmitra chat bot: false = free built-in answers on the phone (default). true = questions the built-in rules
  // can't answer also go to Cloudflare Workers AI (free daily allowance) via paylib/chat.js (worker.js); needs API_BASE on GitHub Pages.
  AI_CHAT: false,
  // Leads: name, mobile and birth details of people who use the app go to Dhruv's Google Sheet via API_BASE/api/lead
  // (Cloudflare secret LEAD_HOOK). false = send nothing.
  LEADS: true,
  PYODIDE: "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/",
};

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
  PYODIDE: "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/",
};

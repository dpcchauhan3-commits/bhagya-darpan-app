// ===== Settings Dhruv can change =====
window.BD_CONFIG = {
  // Payment: client pays by UPI, sends screenshot on WhatsApp, gets an unlock code from Dhruv (admin.html).
  PAYMENT_ON: true,
  UPI_ID: "",                    // e.g. "dhruv@okicici"  (pay button is hidden until this is filled)
  UPI_NAME: "Dhruv Chaauhan",
  WHATSAPP: "918487045673",
  FEES: { bd: 0, qa: 0, both: 0 }, // rupees; 0 = not set yet
  // Secret used to make unlock codes. Change it to any private word; admin.html must use the same.
  SECRET: "lXA338IL929oMiyB",
  PYODIDE: "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/",
};

// Bhagya Darpan phone app: everything runs on the client's phone (Pyodide), nothing is sent to any server.
const C = window.BD_CONFIG;
const BASE = new URL(".", location.href).href;
const QUESTIONS = [
  ["career", "career", "When will I get a good job, growth or promotion?", "मुझे अच्छी नौकरी, तरक्की या पदोन्नति कब मिलेगी?"],
  ["business", "business", "Will my business succeed, and when is a good time to start or expand?", "क्या मेरा व्यवसाय सफल होगा, और शुरू या विस्तार करने का अच्छा समय कब है?"],
  ["wealth", "wealth", "How will my financial condition be, and when will money grow?", "मेरी आर्थिक स्थिति कैसी रहेगी, और धन-वृद्धि कब होगी?"],
  ["debt", "debt", "When will I be free from loans and debt?", "मुझे कर्ज़ और लोन से मुक्ति कब मिलेगी?"],
  ["marriage", "marriage", "When will I get married? Love or arranged?", "मेरी शादी कब होगी? प्रेम विवाह या अरेंज्ड?"],
  ["married_life", "married_life", "How will my married life and family harmony be?", "मेरा वैवाहिक जीवन और पारिवारिक सामंजस्य कैसा रहेगा?"],
  ["children", "children", "When will I be blessed with a child?", "मुझे संतान सुख कब मिलेगा?"],
  ["property", "property", "When can I buy a house, land or vehicle?", "मैं मकान, ज़मीन या वाहन कब खरीद पाऊँगा/पाऊँगी?"],
  ["foreign", "foreign", "Is there a chance to go abroad for study, work or settlement?", "क्या पढ़ाई, काम या बसने के लिए विदेश जाने का योग है?"],
  ["health", "health", "What should I take care of in my health?", "मुझे अपने स्वास्थ्य में किन बातों का ध्यान रखना चाहिए?"],
  ["education", "education", "Will I succeed in my studies and exams?", "क्या मुझे पढ़ाई और परीक्षा में सफलता मिलेगी?"],
  ["legal", "legal", "Will my court case or dispute be resolved in my favour?", "क्या मेरा कोर्ट केस या विवाद मेरे पक्ष में सुलझेगा?"],
  ["digital", "digital", "Will I succeed on YouTube, social media or online work?", "क्या मुझे यूट्यूब, सोशल मीडिया या ऑनलाइन काम में सफलता मिलेगी?"],
  ["general", "general", "What direction should my life take in the next 3 years?", "अगले 3 वर्षों में मेरे जीवन की दिशा क्या होनी चाहिए?"],
].map(([id, topic, en, hi]) => ({ id, topic, en, hi }));
const OCC = [["student", "Student", "विद्यार्थी"], ["job", "Salaried job", "नौकरी"], ["business", "Business", "व्यवसाय"],
  ["trader", "Stock market / forex trading", "शेयर बाज़ार / फ़ॉरेक्स ट्रेडिंग"], ["homemaker", "Homemaker", "गृहिणी"],
  ["professional", "Self-employed professional", "स्व-रोज़गार पेशेवर"], ["retired", "Retired", "सेवानिवृत्त"], ["other", "", ""]];
// Present concern: with the birth chart and running dasha it decides the personal upay plan (keys match CONCERN in engine/upay.py)
const CONCERNS = [["", "Not sure – choose from my chart", "पता नहीं – कुंडली से चुनें"], ["health", "Health", "स्वास्थ्य"], ["stress", "Stress or sleep", "तनाव या नींद"],
  ["debt", "Loans or debt", "कर्ज़ या लोन"], ["wealth", "Money and savings", "धन व बचत"], ["career", "Job and career", "नौकरी व करियर"], ["business", "Business", "व्यवसाय"],
  ["marriage", "Getting married", "विवाह"], ["married_life", "Married life and family peace", "वैवाहिक जीवन व पारिवारिक शांति"], ["children", "Having a child", "संतान"],
  ["education", "Studies and exams", "पढ़ाई व परीक्षा"], ["property", "House, land or vehicle", "मकान, ज़मीन या वाहन"], ["legal", "Dispute or court case", "विवाद या कोर्ट केस"],
  ["foreign", "Going abroad", "विदेश यात्रा"], ["digital", "YouTube or online work", "यूट्यूब या ऑनलाइन काम"]];
const ENGINE_FILES = ["build_client.py", "pages.py", "child_pages.py", "trade_block.py", "qa_build.py", "style.css", "vargas.json",
  "engine/__init__.py", "engine/astro.py", "engine/engine.py", "engine/knowledge.py", "engine/report_blocks.py", "engine/rules_data.py", "engine/upay.py"];
const FONT_CSS = `@font-face{font-family:"Source Sans 3";src:url(${BASE}fonts/SourceSans3.ttf);font-weight:200 900}
@font-face{font-family:"Cormorant Garamond";src:url(${BASE}fonts/CormorantGaramond.ttf);font-weight:300 700}
@font-face{font-family:"Noto Serif Devanagari";src:url(${BASE}fonts/NotoSerifDevanagari.ttf);font-weight:100 900}`;

const T = {
 hi: { title:"भाग्य दर्पण", tag:"आपकी ज्योतिष-अंकशास्त्र रिपोर्ट, एक क्लिक में", install:"📲 ऐप इंस्टॉल करें",
   s1:"1. जन्म विवरण", name:"पूरा नाम (अंग्रेज़ी में)", namehi:"नाम हिंदी में", opt:"(वैकल्पिक)", gender:"लिंग", male:"पुरुष", female:"महिला",
   dob:"जन्म तिथि", tob:"जन्म समय", timenote:"सटीक जन्म समय से लग्न सही आता है; जन्म प्रमाणपत्र या परिवार से पुष्टि करें।",
   pob:"जन्म स्थान (शहर/गाँव लिखें)", manual:"स्थान नहीं मिल रहा? अक्षांश-देशांतर स्वयं लिखें", mobile:"मोबाइल नंबर", occ:"व्यवसाय", concern:"अभी की मुख्य चिंता", concernnote:"उपाय आपके ग्रह, चल रही दशा और इसी चिंता के अनुसार चुने जाते हैं।",
   remember:"मेरा विवरण इसी फ़ोन में याद रखें", s2:"2. रिपोर्ट चुनें", bd:"भाग्य दर्पण (पूरी रिपोर्ट)", qa:"प्रश्न उत्तर",
   repnote:"भाग्य दर्पण = लगभग 20 पृष्ठ की पूरी ज्योतिष-अंकशास्त्र पुस्तक। प्रश्न उत्तर = आपके चुने 4 प्रश्नों के उत्तर, समय-काल और उपाय सहित।",
   pickq:"अधिकतम 4 प्रश्न चुनें", replang:"रिपोर्ट की भाषा", code:"अनलॉक कोड",
   payh:"3. शुल्क भुगतान", autonote:"'रिपोर्ट बनाएँ' दबाने पर सुरक्षित भुगतान (UPI / कार्ड / नेटबैंकिंग) खुलेगा। भुगतान होते ही रिपोर्ट अपने आप बनेगी।", havecode:"मेरे पास अनलॉक कोड है", e_pay:"भुगतान पूरा नहीं हुआ। कृपया फिर से प्रयास करें।", e_payv:"भुगतान मिला पर जाँच नहीं हो पाई। भुगतान की ID के साथ WhatsApp पर संपर्क करें: ", paying:"भुगतान की जाँच हो रही है…", paybtn:"💳 UPI से भुगतान करें", wabtn:"📩 भुगतान का स्क्रीनशॉट WhatsApp पर भेजें",
   paynote:"भुगतान के बाद स्क्रीनशॉट भेजें; ध्रुव जी आपको अनलॉक कोड भेजेंगे। कोड डालकर रिपोर्ट बनाएँ।",
   go:"✨ रिपोर्ट बनाएँ", making:"बन रही है…", open:"📄 खोलें और PDF सेव करें", privacy:"🔒 रिपोर्ट आपके फ़ोन में ही बनती है। आपका नाम, मोबाइल और जन्म विवरण केवल ध्रुव जी के पास सुरक्षित रहता है ताकि वे आपकी सहायता कर सकें; किसी और को नहीं दिया जाता।",
   e_place:"कृपया सूची से जन्म स्थान चुनें।", e_q:"प्रश्न उत्तर के लिए कम से कम 1 प्रश्न चुनें।", e_rep:"कम से कम एक रिपोर्ट और एक भाषा चुनें।",
   e_mob:"कृपया 10 अंकों का मोबाइल नंबर लिखें।", e_code:"अनलॉक कोड गलत है। भुगतान के बाद ध्रुव जी से कोड लें।", e_gen:"रिपोर्ट नहीं बन पाई। कृपया फिर से प्रयास करें।",
   loading:"रिपोर्ट इंजन लोड हो रहा है (पहली बार लगभग 1 मिनट)…", loaded:"✓ रिपोर्ट इंजन तैयार", nores:"कोई स्थान नहीं मिला",
   bdn:"भाग्य दर्पण", qan:"प्रश्न उत्तर", printhint:"PDF के लिए: प्रिंट में 'Save as PDF' चुनें।" },
 en: { title:"Bhagya Darpan", tag:"Your astro-numerology report in one click", install:"📲 Install app",
   s1:"1. Birth details", name:"Full name", namehi:"Name in Hindi", opt:"(optional)", gender:"Gender", male:"Male", female:"Female",
   dob:"Date of birth", tob:"Time of birth", timenote:"An exact birth time gives the correct Lagna; check the birth certificate or with family.",
   pob:"Place of birth (type city / village)", manual:"Place not found? Enter latitude and longitude", mobile:"Mobile number", occ:"Occupation", concern:"Main concern right now", concernnote:"Your remedies are chosen from your planets, running dasha and this concern.",
   remember:"Remember my details on this phone", s2:"2. Choose report", bd:"Bhagya Darpan (full report)", qa:"Prashna Uttar (Q&A)",
   repnote:"Bhagya Darpan = a ~20-page astrology and numerology book. Prashna Uttar = answers to up to 4 questions you pick, with timing and remedies.",
   pickq:"Pick up to 4 questions", replang:"Report language", code:"Unlock code",
   payh:"3. Pay the fee", autonote:"When you tap 'Create report', a secure payment (UPI / card / netbanking) opens. Your report is made as soon as you pay.", havecode:"I have an unlock code", e_pay:"Payment was not completed. Please try again.", e_payv:"Payment received but could not be checked. Message us on WhatsApp with this payment ID: ", paying:"Checking your payment…", paybtn:"💳 Pay by UPI", wabtn:"📩 Send payment screenshot on WhatsApp",
   paynote:"After paying, send the screenshot; Dhruv ji will send you an unlock code. Enter it and create your report.",
   go:"✨ Create my report", making:"Creating…", open:"📄 Open & save PDF", privacy:"🔒 The report is made on this phone. Your name, mobile and birth details are kept only by Dhruv so he can help you; never shared or sold.",
   e_place:"Please pick your birth place from the list.", e_q:"Pick at least 1 question for Prashna Uttar.", e_rep:"Choose at least one report and one language.",
   e_mob:"Please enter a 10-digit mobile number.", e_code:"Wrong unlock code. Get your code from Dhruv ji after paying.", e_gen:"Could not create the report. Please try again.",
   loading:"Loading the report engine (about 1 minute the first time)…", loaded:"✓ Report engine ready", nores:"No place found",
   bdn:"Bhagya Darpan", qan:"Prashna Uttar", printhint:"For a PDF: choose 'Save as PDF' in the print screen." }
};
let L = localStorage.getItem("ui") || "hi", PLACE = null;
const $ = id => document.getElementById(id);
const reps = () => [...document.querySelectorAll("input[name=rep]:checked")].map(i => i.value);
const kindKey = () => { const r = reps(); return r.length === 2 ? "both" : r[0] || "bd"; };
const mobile10 = () => $("mobile").value.replace(/\D/g, "").slice(-10);

function paint() {
  document.documentElement.lang = L;
  document.querySelectorAll("[data-t]").forEach(e => e.textContent = T[L][e.dataset.t]);
  document.querySelectorAll(".lang button").forEach(b => b.classList.toggle("on", b.dataset.l === L));
  renderQs(); renderOcc(); renderPay();
}
document.querySelectorAll(".lang button").forEach(b => b.onclick = () => { L = b.dataset.l; localStorage.setItem("ui", L); paint(); });
function renderOcc() {
  const cur = $("occupation").value || "other";
  $("occupation").innerHTML = OCC.map(o => `<option value="${o[0]}">${(L === "en" ? o[1] : o[2]) || (L === "en" ? "Other" : "अन्य")}</option>`).join("");
  $("occupation").value = cur;
  const con = $("concern").value;
  $("concern").innerHTML = CONCERNS.map(o => `<option value="${o[0]}">${L === "en" ? o[1] : o[2]}</option>`).join("");
  $("concern").value = con;
}
function renderQs() {
  const sel = new Set([...document.querySelectorAll("#qs input:checked")].map(i => i.value));
  $("qs").innerHTML = QUESTIONS.map(q => `<label><input type="checkbox" value="${q.id}" ${sel.has(q.id) ? "checked" : ""}><span>${q[L]}</span></label>`).join("");
  $("qs").querySelectorAll("input").forEach(i => i.onchange = limitQs); limitQs();
}
function limitQs() {
  const n = document.querySelectorAll("#qs input:checked").length;
  $("qcount").textContent = `(${n}/4)`;
  document.querySelectorAll("#qs label").forEach(l => { const i = l.querySelector("input"); i.disabled = !i.checked && n >= 4; l.classList.toggle("dis", i.disabled); });
}
document.querySelectorAll("input[name=rep]").forEach(i => i.addEventListener("change", () => {
  $("qbox").classList.toggle("hide", !document.querySelector("input[name=rep][value=qa]").checked); renderPay(); }));

// ---- payment ----
function renderPay() {
  $("paybox").classList.toggle("hide", !PAYMENT_ON);
  if (!PAYMENT_ON) return;
  const fee = C.FEES[kindKey()] || 0;
  $("amt").textContent = fee ? `₹ ${fee}` : "";
  const names = reps().map(r => T.en[r + "n"]).join(" + ");
  $("manual").classList.toggle("hide", AUTO_PAY); $("autopay").classList.toggle("hide", !AUTO_PAY);
  $("upi").classList.toggle("hide", !(C.UPI_ID && fee));
  $("upi").href = `upi://pay?pa=${encodeURIComponent(C.UPI_ID)}&pn=${encodeURIComponent(C.UPI_NAME)}&am=${fee}&cu=INR&tn=${encodeURIComponent(names)}`;
  const msg = `Namaste Dhruv ji, I paid ₹${fee || ""} for ${names}. Name: ${$("name").value || ""}, Mobile: ${mobile10()}. Screenshot attached.`;
  $("wa").href = `https://wa.me/${C.WHATSAPP}?text=${encodeURIComponent(msg)}`;
}
["name", "mobile"].forEach(id => $(id).addEventListener("input", renderPay));
// Unlock code = ECDSA P-256 signature of "mobile|kind" made with Dhruv's private key (only on his phone).
// The app holds only the public key, so nobody can make codes from the app's code.
const PAYMENT_ON = !!C.PUBLIC_KEY;
const b64u = s => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/").replace(/\s/g, "")), c => c.charCodeAt(0));
async function codeOk(code, mob, kind, dob) {
  if (!code || !code.trim()) return false;
  for (const msg of [`${mob}|${kind}|${dob}`, `${mob}|${kind}`]) if (await sigOk(code, msg)) return true;
  return false;
}
async function sigOk(code, msg) {
  try {
    const [x, y] = C.PUBLIC_KEY.split(".");
    const key = await crypto.subtle.importKey("jwk", { kty: "EC", crv: "P-256", x, y, ext: true }, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
    return await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, key, b64u(code.trim()), new TextEncoder().encode(msg));
  } catch (e) { return false; }
}

// ---- automatic payment: Razorpay checkout + our free Cloudflare function signs the unlock code ----
// Auto pay needs the payment API: same site on Cloudflare Pages, or API_BASE when opened from GitHub Pages.
const AUTO_PAY = PAYMENT_ON && !!C.RAZORPAY_KEY_ID && (!!C.API_BASE || !location.hostname.endsWith("github.io"));
const API = (C.API_BASE || "").replace(/\/$/, "");
const paidKey = (m, k, d) => `bd_paid_${m}_${k}_${d}`;
function loadRzp() {
  return window.Razorpay ? Promise.resolve() : new Promise((ok, no) => {
    const s = document.createElement("script"); s.src = "https://checkout.razorpay.com/v1/checkout.js"; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
}
async function post(path, body) {
  const r = await fetch(API + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || r.status); return j;
}
async function payNow(mob, kind, dob) {
  await loadRzp();
  const o = await post("/api/order", { mobile: mob, kind, dob, name: $("name").value.trim(), place: PLACE ? PLACE.place : "" });
  const resp = await new Promise((ok, no) => {
    const rz = new Razorpay({ key: o.key_id || C.RAZORPAY_KEY_ID, order_id: o.order_id, amount: o.amount, currency: "INR",
      name: C.UPI_NAME || "Bhagya Darpan", description: reps().map(r => T.en[r + "n"]).join(" + "),
      prefill: { contact: "+91" + mob, name: $("name").value.trim() }, theme: { color: "#2b2370" },
      handler: ok, modal: { ondismiss: () => no(new Error("dismissed")) } });
    rz.on("payment.failed", () => {}); // checkout shows its own retry screen
    rz.open();
  });
  $("loading").textContent = T[L].paying;
  try {
    const v = await post("/api/verify", { order_id: resp.razorpay_order_id, payment_id: resp.razorpay_payment_id, signature: resp.razorpay_signature });
    localStorage.setItem(paidKey(mob, kind, dob), v.code); return v.code;
  } catch (e) { const er = new Error("verify"); er.pid = resp.razorpay_payment_id; throw er; }
  finally { $("loading").textContent = ""; }
}

// ---- birth place search (free Open-Meteo geocoding, no key) ----
let tmr;
$("placeq").addEventListener("input", () => {
  PLACE = null; $("picked").classList.add("hide");
  clearTimeout(tmr); const q = $("placeq").value.trim(); if (q.length < 2) { $("places").classList.add("hide"); return; }
  tmr = setTimeout(() => searchPlace(q), 350);
});
async function geo(q, lang) {
  const r = await fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(q)}&count=8&language=${lang}&format=json`);
  return (await r.json()).results || [];
}
async function searchPlace(q) {
  try {
    const [en, hi] = await Promise.all([geo(q, "en"), geo(q, "hi").catch(() => [])]);
    const hiById = Object.fromEntries(hi.map(x => [x.id, x]));
    const box = $("places");
    if (!en.length) { box.innerHTML = `<div>${T[L].nores}</div>`; box.classList.remove("hide"); return; }
    box.innerHTML = ""; en.forEach(p => {
      const d = document.createElement("div");
      d.textContent = [p.name, p.admin2, p.admin1, p.country].filter(Boolean).join(", ");
      d.onclick = () => pickPlace(p, hiById[p.id]); box.appendChild(d);
    });
    box.classList.remove("hide");
  } catch (e) { /* offline: manual lat/lon still works */ }
}
function pickPlace(p, h) {
  const en = [p.name, p.admin1].filter(Boolean).join(", ");
  const hi = h ? [h.name, h.admin1].filter(Boolean).join(", ") : en;
  PLACE = { place: en, place_hi: hi, lat: p.latitude, lon: p.longitude, timezone: p.timezone || "Asia/Kolkata" };
  $("placeq").value = en; $("places").classList.add("hide");
  $("picked").textContent = `✓ ${en} (${p.latitude.toFixed(2)}, ${p.longitude.toFixed(2)})`; $("picked").classList.remove("hide");
}
// UTC offset (hours) of a time zone at a local date-time, e.g. 5.5 for India, handles DST abroad
function tzHours(tz, date, time) {
  try {
    const guess = Date.UTC(...date.split("-").map((v, i) => i === 1 ? v - 1 : +v), ...time.split(":").map(Number));
    const f = new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" });
    let off = 0;
    for (let k = 0; k < 2; k++) {
      const p = Object.fromEntries(f.formatToParts(new Date(guess - off * 3600e3)).map(x => [x.type, x.value]));
      off = (Date.UTC(+p.year, p.month - 1, +p.day, +p.hour, +p.minute) - (guess - off * 3600e3)) / 3600e3;
    }
    return off;
  } catch (e) { return 5.5; }
}

// ---- remember on this phone only ----
const FIELDS = ["name", "name_hi", "date", "time", "mobile", "occupation"];
function saveLocal() {
  if (!$("remember").checked) { localStorage.removeItem("me"); return; }
  const me = Object.fromEntries(FIELDS.map(k => [k, $(k).value]));
  me.gender = document.querySelector("input[name=gender]:checked").value; me.PLACE = PLACE;
  localStorage.setItem("me", JSON.stringify(me));
}
function loadLocal() {
  const me = JSON.parse(localStorage.getItem("me") || "null"); if (!me) return;
  FIELDS.forEach(k => { if (me[k] != null) $(k).value = me[k]; });
  document.querySelector(`input[name=gender][value=${me.gender || "M"}]`).checked = true;
  if (me.PLACE) { PLACE = me.PLACE; $("placeq").value = PLACE.place; $("picked").textContent = `✓ ${PLACE.place}`; $("picked").classList.remove("hide"); }
  $("remember").checked = true;
}

// ---- report engine (Pyodide) ----
let measureDoc = null;
function setupMeasure() {
  const f = document.createElement("iframe");
  f.style.cssText = "position:absolute;left:-10000px;top:0;width:260mm;height:400mm;border:0;visibility:hidden";
  document.body.appendChild(f);
  measureDoc = f.contentDocument;
  measureDoc.open(); measureDoc.write(`<!doctype html><html><head><meta charset="utf-8"><style>${FONT_CSS}</style><style id="c"></style></head><body></body></html>`); measureDoc.close();
  return Promise.all(["Source Sans 3", "Cormorant Garamond", "Noto Serif Devanagari"].flatMap(fam =>
    [400, 600, 700].map(w => measureDoc.fonts.load(`${w} 12px "${fam}"`, "Aaप्रश्न"))));
}
// Called from Python (qa_build card packing): same formula as the Chrome measurement it replaces
window.measureCards = (css, bodyClass, inner) => {
  measureDoc.getElementById("c").textContent = css;
  measureDoc.body.className = bodyClass;
  measureDoc.body.innerHTML = inner;
  const mm = measureDoc.getElementById("w").offsetWidth / 180;
  const hs = [...measureDoc.querySelectorAll(".qa")].map(e => (e.offsetHeight / mm + 4).toFixed(1)).join(",");
  measureDoc.body.innerHTML = "";
  return hs;
};
let enginePromise = null;
function loadEngine() {
  if (enginePromise) return enginePromise;
  $("loading").textContent = T[L].loading;
  enginePromise = (async () => {
    await new Promise((ok, bad) => { const s = document.createElement("script"); s.src = C.PYODIDE + "pyodide.js"; s.onload = ok; s.onerror = bad; document.head.appendChild(s); });
    const [py] = await Promise.all([loadPyodide({ indexURL: C.PYODIDE }), setupMeasure()]);
    py.FS.mkdirTree("/tmp/bd/engine"); py.FS.mkdirTree("/tmp/bd/out"); py.FS.mkdirTree("/app");
    const get = async (u) => new Uint8Array(await (await fetch(u)).arrayBuffer());
    await Promise.all([
      ...ENGINE_FILES.map(async f => py.FS.writeFile("/tmp/bd/" + f, await get(BASE + "engine/" + f))),
      ...["ephem.py", "astronomy.py", "runner.py"].map(async f => py.FS.writeFile("/app/" + f, await get(BASE + "py/" + f))),
    ]);
    py.runPython("import sys; sys.path.insert(0, '/app'); import runner");
    $("loading").textContent = T[L].loaded;
    return py;
  })();
  enginePromise.catch(() => { enginePromise = null; $("loading").textContent = "⚠️ " + T[L].e_gen; });
  return enginePromise;
}
function finishHtml(html) {
  html = html.replaceAll("file:///mnt/project-files/logo/final_seal_loshu/", BASE + "img/").replaceAll("file:///tmp/bd/", BASE + "img/");
  const bar = `<style>${FONT_CSS} @media screen{body{background:#555}.page{margin:10px auto;box-shadow:0 2px 8px #0006}#pbar{position:sticky;top:0;z-index:9;background:#1e1048;color:#f0d58a;padding:10px;text-align:center;font:600 15px system-ui}#pbar button{font:700 16px system-ui;padding:10px 18px;border:0;border-radius:8px;background:#c9a24a;color:#1e1048;margin-left:8px}} @media print{#pbar{display:none}}</style>`;
  const tool = `<div id="pbar">${T[L].printhint}<button onclick="print()">🖨️ PDF</button></div><script>document.fonts.ready.then(()=>setTimeout(()=>print(),600))<\/script>`;
  return html.replace("</head>", bar + "</head>").replace(/<body([^>]*)>/, `<body$1>${tool}`);
}

// ---- create ----
$("f").onsubmit = async (ev) => {
  ev.preventDefault(); $("err").textContent = ""; $("results").innerHTML = "";
  const lat = parseFloat($("lat").value), lon = parseFloat($("lon").value);
  if (!PLACE && !isNaN(lat) && !isNaN(lon)) PLACE = { place: $("placeq").value || "—", place_hi: "", lat, lon, timezone: "Asia/Kolkata" };
  if (!PLACE) { $("err").textContent = T[L].e_place; return; }
  const rs = reps(), langs = [...document.querySelectorAll("input[name=rl]:checked")].map(i => i.value);
  const qs = [...document.querySelectorAll("#qs input:checked")].map(i => i.value);
  if (!rs.length || !langs.length) { $("err").textContent = T[L].e_rep; return; }
  if (rs.includes("qa") && !qs.length) { $("err").textContent = T[L].e_q; return; }
  if (mobile10().length !== 10) { $("err").textContent = T[L].e_mob; return; }
  if (PAYMENT_ON) {
    const mob = mobile10(), kind = kindKey(), dob = $("date").value;
    let code = $("code").value.trim() || localStorage.getItem(paidKey(mob, kind, dob)) || "";
    if (!(await codeOk(code, mob, kind, dob))) {
      if (!AUTO_PAY || $("code").value.trim()) { $("err").textContent = T[L].e_code; return; }
      $("go").disabled = true;
      window.bdLead && bdLead({ source: "checkout", name: $("name").value.trim(), mobile: mob, dob, time: $("time").value,
        place: PLACE ? PLACE.place : "", kind, amount: C.FEES[kind] });
      try { code = await payNow(mob, kind, dob); }
      catch (e) { $("go").disabled = false; $("err").textContent = e.pid ? T[L].e_payv + e.pid : T[L].e_pay; return; }
      if (!(await codeOk(code, mob, kind, dob))) { $("go").disabled = false; $("err").textContent = T[L].e_code; return; }
    }
  }
  saveLocal();
  const occ = OCC.find(o => o[0] === $("occupation").value) || OCC[7];
  const today = new Date().toISOString().slice(0, 10);
  const name = $("name").value.trim(), born = new Date($("date").value);
  const age = (Date.now() - born) / (365.25 * 864e5);
  const cl = { name, name_hi: $("name_hi").value.trim() || name, date: $("date").value, time: $("time").value,
    tz: tzHours(PLACE.timezone, $("date").value, $("time").value), lat: PLACE.lat, lon: PLACE.lon,
    place: PLACE.place, place_hi: PLACE.place_hi || PLACE.place, gender: document.querySelector("input[name=gender]:checked").value,
    mobile: mobile10(), name_num: name, report_date: today, ...(occ[1] ? { occupation: occ[1], occupation_hi: occ[2] } : {}), ...($("concern").value ? { concern: $("concern").value } : {}), ...(age < 12 ? { child: true } : {}) };
  const qlist = QUESTIONS.filter(q => qs.includes(q.id)).slice(0, 4).map(q => ({ q: q.en, q_hi: q.hi, topic: q.topic, ...(["marriage", "children"].includes(q.id) ? { years: 7 } : {}) }));
  window.bdLead && bdLead({ source: "report", name, mobile: cl.mobile, dob: cl.date, time: cl.time, place: cl.place, gender: cl.gender,
    kind: kindKey(), message: qlist.map(q => q.q).join(" | ") });
  $("go").disabled = true; const res = $("results"); res.innerHTML = "";
  try {
    const py = await loadEngine();
    const make = py.globals.get("runner").make;
    for (const rep of rs) for (const lang of langs) {
      const w = document.createElement("div"); w.className = "wait";
      w.innerHTML = `<span class="spin"></span>${T[L][rep + "n"]} · ${lang === "hi" ? "हिंदी" : "English"} — ${T[L].making}`; res.appendChild(w);
      await new Promise(r => setTimeout(r, 50));  // let the spinner paint
      try {
        const html = finishHtml(make(JSON.stringify(cl), rep, lang, JSON.stringify(qlist), today));
        const url = URL.createObjectURL(new Blob([html], { type: "text/html" }));
        const a = document.createElement("a"); a.href = url; a.target = "_blank";
        a.innerHTML = `📄 <span>${T[L][rep + "n"]} · ${lang === "hi" ? "हिंदी" : "English"}<br><small style="font-weight:400">${T[L].open}</small></span>`;
        w.replaceWith(a);
      } catch (e) { console.error(e); w.textContent = "⚠️ " + T[L].e_gen; }
    }
  } catch (e) { console.error(e); $("err").textContent = T[L].e_gen; }
  $("go").disabled = false;
};

// ---- install as app (Android Chrome) ----
let deferred;
window.addEventListener("beforeinstallprompt", e => { e.preventDefault(); deferred = e; $("install").classList.remove("hide"); });
$("install").onclick = async () => { if (!deferred) return; deferred.prompt(); await deferred.userChoice; deferred = null; $("install").classList.add("hide"); };
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js");

$("date").max = new Date().toISOString().slice(0, 10);
paint(); loadLocal(); renderPay();
setTimeout(loadEngine, 300);   // start loading the engine in the background right away

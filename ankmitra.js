// Ankmitra (अंकमित्र) – free chat helper. Answers questions about the client's free summary and the reports,
// and guides them to the right paid report. Works fully on the phone (rule-based, no cost, no data sent).
// Optional: if config.js sets AI_CHAT: true and the Cloudflare function /api/chat is deployed, questions the
// rules can't answer go to a free Cloudflare Workers AI model with the client's summary facts.
(() => {
  const NAME = { hi: "अंकमित्र", en: "Ankmitra" };
  const F = () => C.FEES;
  const SAVE = () => F().bd + F().qa - F().both;
  let facts = null, factsLang = null, client = null, opened = false, history = [];

  // ---------- topics and keywords (English, Hindi, Hinglish) ----------
  const AREAS = {
    career: "job career naukri nokri promotion service office salary interview govt sarkari नौकरी करियर पदोन्नति तरक्की सरकारी वेतन",
    business: "business vyapar vyapaar dhandha dhanda shop startup partnership company बिज़नेस बिजनेस व्यापार व्यवसाय धंधा दुकान साझेदारी",
    wealth: "money wealth paisa paise dhan finance income loan debt karz karza karj saving profit rich पैसा धन कर्ज़ कर्ज लोन आय बचत आर्थिक",
    marriage: "marriage marry shaadi shadi vivah wedding love rishta spouse husband wife partner शादी विवाह प्रेम रिश्ता पति पत्नी जीवनसाथी",
    married_life: "married life family harmony vaivahik ghar-pariwar वैवाहिक परिवार",
    property: "property house home ghar makan makaan land zameen plot flat vehicle car bike gaadi मकान घर ज़मीन जमीन वाहन गाड़ी प्लॉट",
    foreign: "foreign abroad videsh visa canada usa uk australia overseas settle विदेश वीज़ा",
    health: "health swasthya bimari illness disease sehat hospital रोग स्वास्थ्य बीमारी सेहत",
    education: "education study studies exam padhai padai result college school neet jee upsc पढ़ाई परीक्षा शिक्षा",
    children: "child children baby santan santaan pregnancy संतान बच्चा बच्चे",
    general: "future life direction bhavishya jeevan भविष्य जीवन दिशा",
  };
  const INTENTS = [
    ["greet", /^(hi+|hello|hey|namaste|namaskar|pranam|jai|नमस्ते|नमस्कार|प्रणाम|राम राम)\b/i],
    ["thanks", /(thank|thanks|dhanyavad|dhanyawad|shukriya|धन्यवाद|शुक्रिया)/i],
    ["price", /(price|cost|fee|fees|charge|kitna|kitne|rate|rupee|rs\b|₹|399|299|599|698|कितना|कितने|शुल्क|कीमत|दाम|रुपये)/i],
    ["compare", /(differen|which report|kaun ?sa|konsa|kaunsi|best report|compare|combo|both|dono|कौन सा|कौनसा|अंतर|दोनों|कॉम्बो)/i],
    ["buy", /(buy|purchase|order|kharid|lena hai|chahiye|pay|payment|upi|खरीद|लेना|भुगतान|ऑर्डर)/i],
    ["gem", /(gem|stone|ratna|ratn|rudraksh|crystal|bracelet|रत्न|रुद्राक्ष|पत्थर|ब्रेसलेट)/i],
    ["remedy", /(remed|upay|upaay|mantra|puja|pooja|totka|उपाय|मंत्र|पूजा|टोटका)/i],
    ["mobile", /(mobile|phone number|number check|मोबाइल|फ़ोन नंबर|फोन नंबर)/i],
    ["lucky", /(lucky|shubh|ank\b|anka|number|colou?r|day|शुभ|अंक|रंग|दिन)/i],
    ["name", /(name|naam|spelling|नाम|वर्तनी)/i],
    ["dasha", /(dasha|dasa|mahadasha|antardasha|period|samay kharab|दशा|महादशा|अंतर्दशा)/i],
    ["nature", /(nature|personality|swabhav|svabhav|strength|weakness|स्वभाव|व्यक्तित्व|शक्ति|कमज़ोरी)/i],
    ["accuracy", /(accura|sahi|correct|trust|guarantee|true|sach|सही|सच|गारंटी|भरोसा)/i],
    ["privacy", /(privacy|data|safe|secure|surakshit|सुरक्षित|डेटा)/i],
    ["pdf", /(pdf|download|print|save|डाउनलोड|प्रिंट)/i],
    ["contact", /(contact|whatsapp|call|dhruv|talk|baat|consult|संपर्क|बात|कॉल|ध्रुव)/i],
    ["when", /(when|kab|kitne (din|saal|mahine)|which year|kis saal|कब|किस साल|कितने साल)/i],
  ];
  const has = (q, words) => words.split(/\s+/).some(w => w && q.includes(w));
  const area = q => { let best = null, n = 0; for (const [k, w] of Object.entries(AREAS)) { const c = w.split(/\s+/).filter(x => x && q.includes(x)).length; if (c > n) { n = c; best = k; } } return best; };
  const intents = q => INTENTS.filter(([, re]) => re.test(q)).map(([k]) => k);
  const DOT = { G: "🟢", A: "🟡", R: "🔴" };
  const QID = { married_life: "married_life", wealth: "wealth", debt: "debt" };

  // ---------- replies ----------
  const tx = (en, hi) => L === "hi" ? hi : en;
  const nm = () => client ? (L === "hi" ? (client.name_hi || client.name) : client.name).split(" ")[0] : "";
  const ctaBtns = (kinds, q) => kinds.map(k => ({ k, q }));
  const priceLine = () => tx(`Bhagya Darpan ₹${F().bd} · Prashna Uttar ₹${F().qa} · Combo (both) ₹${F().both} – save ₹${SAVE()}.`,
    `भाग्य दर्पण ₹${F().bd} · प्रश्न उत्तर ₹${F().qa} · कॉम्बो (दोनों) ₹${F().both} – ₹${SAVE()} की बचत।`);
  const needFacts = () => ({ text: tx("For answers from <b>your own chart</b>, first tap <b>“Create my free summary”</b> (fill birth details above). It takes about a minute and is free. Then ask me again!",
    "<b>आपकी अपनी कुंडली</b> से उत्तर के लिए पहले ऊपर जन्म विवरण भरकर <b>“मेरी निःशुल्क रिपोर्ट बनाएँ”</b> दबाएँ। लगभग 1 मिनट, बिल्कुल निःशुल्क। फिर मुझसे पूछें!"), go: "free" });

  function answer(raw) {
    const q = raw.toLowerCase().trim();
    const it = intents(q), ar = area(q);
    if (!q) return null;
    if (ar && ar !== "general" || (ar === "general" && !it.length)) return areaReply(ar, it.includes("when"));
    if (it.includes("compare") || (it.includes("price") && it.includes("buy"))) return compareReply();
    if (it.includes("price")) return { text: tx(`Our prices: ${priceLine()}<br>The 3-page summary is <b>free</b>.`, `हमारे शुल्क: ${priceLine()}<br>3 पृष्ठ का सार <b>निःशुल्क</b> है।`), btns: ctaBtns(["both", "bd", "qa"]) };
    if (it.includes("buy")) return { text: tx(`Great! Pick your report below – the Combo gives you both books for ₹${F().both} instead of ₹${F().bd + F().qa}. Payment is by UPI / card inside the app, and the PDF is made instantly on your phone.`,
      `बढ़िया! नीचे अपनी रिपोर्ट चुनें – कॉम्बो में दोनों पुस्तकें ₹${F().bd + F().qa} की जगह ₹${F().both} में। भुगतान ऐप में UPI / कार्ड से, और PDF तुरंत आपके फ़ोन पर बनती है।`), btns: ctaBtns(["both", "bd", "qa"]) };
    if (it.includes("gem")) return gemReply();
    if (it.includes("mobile")) return mobileReply();
    if (it.includes("remedy")) return remedyReply();
    if (it.includes("dasha")) return dashaReply();
    if (it.includes("name")) return nameReply();
    if (it.includes("lucky")) return luckyReply();
    if (it.includes("nature")) return natureReply();
    if (it.includes("accuracy")) return { text: tx("All calculations are exact (Lahiri ayanamsa, Vimshottari dasha, Chaldean numerology) and every statement shows its reason from your chart. Predictions are traditional guidance, not a guarantee – an exact birth time matters most.",
      "सभी गणनाएँ सटीक हैं (लाहिरी अयनांश, विंशोत्तरी दशा, कैल्डियन अंकशास्त्र) और हर बात का कारण आपकी कुंडली से दिया जाता है। फलादेश पारंपरिक मार्गदर्शन है, गारंटी नहीं – सही जन्म समय सबसे ज़रूरी है।") };
    if (it.includes("privacy")) return { text: tx("Your details never leave your phone – the reports and my answers are made on this phone. Nothing is stored on any server.", "आपका विवरण आपके फ़ोन से बाहर नहीं जाता – रिपोर्ट और मेरे उत्तर इसी फ़ोन पर बनते हैं। किसी सर्वर पर कुछ सेव नहीं होता।") };
    if (it.includes("pdf")) return { text: tx("Tap the report link, then the 🖨️ PDF button and choose <b>“Save as PDF”</b>. You can share it on WhatsApp after that.", "रिपोर्ट लिंक दबाएँ, फिर 🖨️ PDF बटन और <b>“Save as PDF”</b> चुनें। उसके बाद WhatsApp पर भेज सकते हैं।") };
    if (it.includes("contact")) return contactReply();
    if (it.includes("thanks")) return { text: tx(`Happy to help${nm() ? ", " + nm() : ""}! 🙏 When you are ready, the Combo (₹${F().both}) gives the full picture.`, `मदद करके ख़ुशी हुई${nm() ? ", " + nm() + " जी" : ""}! 🙏 जब तैयार हों, कॉम्बो (₹${F().both}) से पूरी तस्वीर मिलेगी।`), btns: ctaBtns(["both"]) };
    if (it.includes("greet")) return hello();
    if (it.includes("when")) return areaReply("general", true);
    return null;
  }
  function hello() {
    const who = nm();
    return { text: facts
      ? tx(`Namaste ${who}! 🙏 I am <b>Ankmitra</b>. I have read your free summary (${facts.lagna} Lagna, Moolank ${facts.moolank}). Ask me about career, money, marriage, health, gemstone, remedies…`,
           `नमस्ते ${who} जी! 🙏 मैं <b>अंकमित्र</b> हूँ। मैंने आपका निःशुल्क सार पढ़ लिया है (${facts.lagna} लग्न, मूलांक ${facts.moolank})। करियर, धन, विवाह, स्वास्थ्य, रत्न, उपाय – कुछ भी पूछें…`)
      : tx("Namaste! 🙏 I am <b>Ankmitra</b>, your numerology & astrology friend. I can explain our reports and, after your <b>free summary</b>, answer questions from your own chart.",
           "नमस्ते! 🙏 मैं <b>अंकमित्र</b> हूँ, आपका ज्योतिष व अंकशास्त्र मित्र। मैं हमारी रिपोर्ट समझा सकता हूँ और आपके <b>निःशुल्क सार</b> के बाद आपकी अपनी कुंडली से उत्तर दे सकता हूँ।"),
      chips: true, go: facts ? null : "free" };
  }
  function areaReply(k, when) {
    if (!facts) return needFacts();
    const a = facts.areas[k] || facts.areas.general || null;
    if (!a) {
      const list = Object.values(facts.areas).map(x => `${DOT[x.verdict]} ${x.label}`).join("<br>");
      return { text: tx(`Here is how your main life areas look for the next 3 years:<br>${list}<br>Exact months and remedies for any of these are in <b>Prashna Uttar (₹${F().qa})</b>.`,
        `अगले 3 वर्षों में आपके मुख्य जीवन क्षेत्र:<br>${list}<br>इनमें से किसी का सटीक समय और उपाय <b>प्रश्न उत्तर (₹${F().qa})</b> में।`), btns: ctaBtns(["qa", "both"]) };
    }
    const why = a.why && a.why[0] ? `<br><i>${tx("Why", "क्यों")}:</i> ${a.why[0]}` : "";
    const head = tx(`<b>${a.label}</b>: your chart shows ${DOT[a.verdict]} <b>${a.verdict_txt}</b>.`, `<b>${a.label}</b>: आपकी कुंडली में ${DOT[a.verdict]} <b>${a.verdict_txt}</b>।`);
    const tail = when
      ? tx(`<br>The <b>exact months and years</b> are worked out from your dasha + Jupiter/Saturn transits in <b>Prashna Uttar (₹${F().qa})</b> – with a year-by-year table and a remedy.`,
           `<br><b>सटीक महीने और वर्ष</b> आपकी दशा + गुरु/शनि गोचर से <b>प्रश्न उत्तर (₹${F().qa})</b> में निकाले जाते हैं – वर्षवार तालिका और उपाय सहित।`)
      : tx(`<br>Want to know <b>when</b>, and what to do? Prashna Uttar (₹${F().qa}) answers exactly this, or take the Combo ₹${F().both} (save ₹${SAVE()}).`,
           `<br>जानना है <b>कब</b>, और क्या करें? प्रश्न उत्तर (₹${F().qa}) ठीक यही बताता है, या कॉम्बो ₹${F().both} लें (₹${SAVE()} बचत)।`);
    const extra = a.verdict === "R" ? tx(" A delayed result is not a “no” – the right remedy and timing change a lot.", " विलंब का मतलब “नहीं” नहीं है – सही उपाय और समय से बहुत कुछ बदलता है।") : "";
    return { text: head + why + extra + tail, btns: ctaBtns(["qa", "both"], QID[k] || k) };
  }
  function compareReply() {
    return { text: tx(`<b>Bhagya Darpan (₹${F().bd})</b> – your full ~20-page life book: charts, yogas, dasha, career, wealth, health, numerology, gemstone, Lal Kitab, Vastu, 2027–29 roadmap.<br><b>Prashna Uttar (₹${F().qa})</b> – up to 4 questions you choose, each with a clear answer, exact time windows and a remedy.<br><b>Combo (₹${F().both})</b> – both together; separately they cost ₹${F().bd + F().qa}, so you save ₹${SAVE()}. Most clients take the Combo.`,
      `<b>भाग्य दर्पण (₹${F().bd})</b> – लगभग 20 पृष्ठ की पूरी जीवन पुस्तक: कुंडली, योग, दशा, करियर, धन, स्वास्थ्य, अंकशास्त्र, रत्न, लाल किताब, वास्तु, 2027–29 रोडमैप।<br><b>प्रश्न उत्तर (₹${F().qa})</b> – आपके चुने 4 प्रश्न, हर एक का स्पष्ट उत्तर, सटीक समय और उपाय।<br><b>कॉम्बो (₹${F().both})</b> – दोनों एक साथ; अलग-अलग ₹${F().bd + F().qa} लगते, यानी ₹${SAVE()} की बचत। अधिकतर क्लाइंट कॉम्बो लेते हैं।`), btns: ctaBtns(["both", "bd", "qa"]) };
  }
  function gemReply() {
    if (!facts) return needFacts();
    if (facts.child) return { text: tx("Classical texts give no gemstone rule for young children, so we don't suggest one now; the full report gives a mantra and colour plan instead.", "छोटे बच्चों के लिए शास्त्रों में रत्न का नियम नहीं है, इसलिए अभी रत्न नहीं; पूरी रिपोर्ट में मंत्र व रंग योजना दी जाती है।"), btns: ctaBtns(["bd"]) };
    return { text: tx(`Your Lagna lord is <b>${facts.gem_planet}</b>. ${facts.gem_ok ? "Its stone passes the first check in your chart" : "Its stone is not advised right now – a mantra works better for you"}. A gemstone is never chosen from Lagna alone: the full report checks D1 + D9 strength, which finger, metal, weight and the day to wear it, plus Rudraksha and bracelet. That is in <b>Bhagya Darpan (₹${F().bd})</b>.`,
      `आपके लग्नेश <b>${facts.gem_planet}</b> हैं। ${facts.gem_ok ? "इनका रत्न आपकी कुंडली की पहली जाँच में उत्तीर्ण है" : "इनका रत्न अभी उचित नहीं – आपके लिए मंत्र बेहतर है"}। रत्न केवल लग्न से नहीं चुना जाता: पूरी रिपोर्ट में D1 + D9 बल, कौन-सी उँगली, धातु, वज़न, धारण का दिन, साथ ही रुद्राक्ष और ब्रेसलेट दिए हैं। यह <b>भाग्य दर्पण (₹${F().bd})</b> में है।`), btns: ctaBtns(["bd", "both"]) };
  }
  function remedyReply() {
    if (!facts) return needFacts();
    return { text: tx(`Start with this one from your summary: ${facts.remedy}<br>Your full set (Lal Kitab upay, daily/weekly pooja, mantra count, Vastu fixes) is in Bhagya Darpan; question-wise remedies are in Prashna Uttar.`,
      `अपने सार से यह उपाय शुरू करें: ${facts.remedy}<br>पूरे उपाय (लाल किताब, दैनिक/साप्ताहिक पूजा, मंत्र संख्या, वास्तु सुधार) भाग्य दर्पण में; प्रश्न अनुसार उपाय प्रश्न उत्तर में।`), btns: ctaBtns(["bd", "both"]) };
  }
  function dashaReply() {
    if (!facts) return needFacts();
    return { text: tx(`You are running <b>${facts.dasha}</b> (Mahadasha – Antardasha). ${facts.challenges[1] || ""}<br>The full 2027–2029 roadmap, period by period with transits, is in Bhagya Darpan (₹${F().bd}).`,
      `आपकी <b>${facts.dasha}</b> दशा (महादशा – अंतर्दशा) चल रही है। ${facts.challenges[1] || ""}<br>2027–2029 का पूरा रोडमैप, अवधि-दर-अवधि गोचर सहित, भाग्य दर्पण (₹${F().bd}) में है।`), btns: ctaBtns(["bd", "both"]) };
  }
  function nameReply() {
    if (!facts) return needFacts();
    return { text: tx(`Your name number (Chaldean) is <b>${facts.name_number}</b>, ruled by ${facts.name_planet}. Your lucky numbers are ${facts.lucky.join(", ")}. Name-spelling suggestions with a before/after comparison are in Bhagya Darpan (₹${F().bd}).`,
      `आपका नामांक (कैल्डियन) <b>${facts.name_number}</b> है, स्वामी ${facts.name_planet}। आपके शुभ अंक ${facts.lucky.join(", ")} हैं। नाम वर्तनी सुझाव (पहले/बाद तुलना सहित) भाग्य दर्पण (₹${F().bd}) में।`), btns: ctaBtns(["bd"]) };
  }
  function luckyReply() {
    if (!facts) return needFacts();
    return { text: tx(`Moolank <b>${facts.moolank}</b>, Bhagyank <b>${facts.bhagyank}</b>. Lucky numbers: <b>${facts.lucky.join(", ")}</b>; avoid ${facts.avoid.join(", ") || "–"}. Personal years: 2027 = ${facts.personal_years["2027"]}, 2028 = ${facts.personal_years["2028"]}, 2029 = ${facts.personal_years["2029"]}.${facts.missing.length ? ` Missing in your Lo Shu grid: ${facts.missing.join(", ")} – how to add them is in the full report.` : ""}`,
      `मूलांक <b>${facts.moolank}</b>, भाग्यांक <b>${facts.bhagyank}</b>। शुभ अंक: <b>${facts.lucky.join(", ")}</b>; टालें ${facts.avoid.join(", ") || "–"}। व्यक्तिगत वर्ष: 2027 = ${facts.personal_years["2027"]}, 2028 = ${facts.personal_years["2028"]}, 2029 = ${facts.personal_years["2029"]}।${facts.missing.length ? ` लो-शू में अनुपस्थित अंक: ${facts.missing.join(", ")} – इन्हें जोड़ने की विधि पूरी रिपोर्ट में।` : ""}`), btns: ctaBtns(["bd"]) };
  }
  function mobileReply() {
    const link = document.querySelector('a[href*="mobile.html"]') ? "mobile.html" : null;
    const lk = facts ? tx(` From your chart, the best mobile totals are <b>${facts.lucky.join(", ")}</b> and you should avoid ${facts.avoid.join(", ") || "–"}.`, ` आपकी कुंडली के अनुसार श्रेष्ठ मोबाइल योग <b>${facts.lucky.join(", ")}</b> हैं और ${facts.avoid.join(", ") || "–"} से बचें।`) : "";
    return { text: tx("Check your mobile number for free in our Mobile Numerology tool – it shows if your number suits you, why, and which total and last digits are best." + lk,
      "हमारे मोबाइल अंकशास्त्र टूल में अपना नंबर निःशुल्क जाँचें – यह बताता है कि नंबर आपके अनुकूल है या नहीं, क्यों, और कौन-सा योग व अंतिम अंक श्रेष्ठ हैं।" + lk), link };
  }
  function natureReply() {
    if (!facts) return needFacts();
    return { text: tx(`<b>Nature (Moolank ${facts.moolank}):</b> ${facts.nature}.<br><b>Strengths:</b> ${facts.strengths.slice(0, 2).join(" · ")}<br><b>Watch:</b> ${facts.challenges[0] || ""}`,
      `<b>स्वभाव (मूलांक ${facts.moolank}):</b> ${facts.nature}।<br><b>शक्तियाँ:</b> ${facts.strengths.slice(0, 2).join(" · ")}<br><b>ध्यान दें:</b> ${facts.challenges[0] || ""}`), btns: ctaBtns(["bd"]) };
  }
  function contactReply() {
    const msg = encodeURIComponent(`Namaste Dhruv ji, I have a question about my Bhagya Darpan report.`);
    return { text: tx(`You can WhatsApp Dhruv ji directly: <a href="https://wa.me/${C.WHATSAPP}?text=${msg}" target="_blank" rel="noopener">wa.me/${C.WHATSAPP}</a>`,
      `आप ध्रुव जी को सीधे WhatsApp कर सकते हैं: <a href="https://wa.me/${C.WHATSAPP}?text=${msg}" target="_blank" rel="noopener">wa.me/${C.WHATSAPP}</a>`) };
  }
  function fallback() {
    return { text: tx("I didn't fully get that 🙏 Try one of these, or ask about career, money, marriage, health, gemstone or remedies.",
      "मैं पूरी तरह समझ नहीं पाया 🙏 इनमें से कुछ चुनें, या करियर, धन, विवाह, स्वास्थ्य, रत्न या उपाय के बारे में पूछें।"), chips: true, wa: true };
  }

  // ---------- optional AI (Cloudflare Workers AI free tier) ----------
  async function ai(q) {
    if (!C.AI_CHAT || !facts) return null;
    try {
      const r = await fetch((C.API_BASE || "").replace(/\/$/, "") + "/api/chat", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ q: q.slice(0, 500), lang: L, facts, history: history.slice(-6) }) });
      if (!r.ok) return null;
      const j = await r.json();
      return j.answer ? { text: esc(j.answer).replace(/\n/g, "<br>"), btns: ctaBtns(["both", "qa"]) } : null;
    } catch (e) { return null; }
  }
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // ---------- UI ----------
  const css = `#am-fab{position:fixed;right:14px;bottom:16px;z-index:50;border:0;border-radius:28px;padding:12px 16px;background:linear-gradient(180deg,#2B1660,#170B33);color:#FBEBC0;font:700 15px system-ui;box-shadow:0 3px 12px rgba(0,0,0,.3);cursor:pointer}
#am-fab .dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#3f9a5a;margin-left:6px}
#am{position:fixed;inset:auto 0 0 0;z-index:60;max-width:560px;margin:0 auto;height:min(78vh,620px);background:#FBF6EC;border:1px solid #D9915A;border-radius:16px 16px 0 0;box-shadow:0 -4px 20px rgba(0,0,0,.25);display:flex;flex-direction:column}
#am header{padding:10px 14px;text-align:left;display:flex;align-items:center;gap:10px;border-radius:16px 16px 0 0}
#am header b{font-size:17px}#am header small{display:block;color:#d9c9ff;font-size:12px;font-weight:400}#am header button{margin-left:auto;background:none;border:0;color:#FBEBC0;font-size:24px;cursor:pointer}
#am .log{flex:1;overflow-y:auto;padding:12px}
#am .m{max-width:88%;padding:9px 12px;border-radius:12px;margin:6px 0;font-size:14.5px;line-height:1.45}
#am .b{background:#fff;border:1px solid #e6d6ac;border-top-left-radius:3px}
#am .u{background:#2B1660;color:#fff;margin-left:auto;border-top-right-radius:3px}
#am .acts{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 8px}
#am .acts button,#am .acts a{border:1px solid #D9915A;background:#fffdf7;color:#2B1660;border-radius:16px;padding:6px 11px;font:600 13px system-ui;cursor:pointer;text-decoration:none}
#am .acts .buy{background:linear-gradient(90deg,#E2BE6A,#D9915A);border-color:#D9915A}
#am form{display:flex;gap:6px;padding:8px;border-top:1px solid #e6d6ac}
#am input{flex:1;padding:10px 12px;font-size:16px;border:1px solid #d9c08a;border-radius:20px;background:#fff}
#am form button{border:0;border-radius:20px;padding:0 16px;background:#2B1660;color:#FBEBC0;font-weight:700;font-size:16px}`;
  const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  const fab = document.createElement("button"); fab.id = "am-fab"; fab.type = "button"; document.body.appendChild(fab);
  const box = document.createElement("div"); box.id = "am"; box.className = "hide";
  box.innerHTML = `<header style="background:radial-gradient(circle at 30% 0,#2B1660,#170B33);color:#FBEBC0"><span style="font-size:26px">🔮</span><div><b id="am-n"></b><small id="am-s"></small></div><button type="button" aria-label="close">×</button></header>
<div class="log" id="am-log"></div><form id="am-f"><input id="am-i" autocomplete="off" maxlength="300"><button>➤</button></form>`;
  document.body.appendChild(box);
  const log = box.querySelector("#am-log");
  const paintUI = () => {
    fab.innerHTML = `💬 ${NAME[L]}<span class="dot"></span>`;
    box.querySelector("#am-n").textContent = NAME[L];
    box.querySelector("#am-s").textContent = tx("Free chat · your astro-numerology friend", "निःशुल्क चैट · आपका ज्योतिष-अंक मित्र");
    box.querySelector("#am-i").placeholder = tx("Ask about career, money, marriage…", "करियर, धन, विवाह के बारे में पूछें…");
  };
  document.querySelectorAll(".lang button").forEach(b => b.addEventListener("click", paintUI));
  paintUI();
  box.querySelector("header button").onclick = () => { box.classList.add("hide"); fab.classList.remove("hide"); };
  fab.onclick = () => open();

  const CHIPS = () => facts
    ? [[tx("My career", "मेरा करियर"), "career"], [tx("Money", "धन"), "money"], [tx("Marriage", "विवाह"), "marriage"], [tx("Health", "स्वास्थ्य"), "health"], [tx("Gemstone", "रत्न"), "gemstone"], [tx("Remedy", "उपाय"), "remedy"], [tx("Which report?", "कौन-सी रिपोर्ट?"), "which report"]]
    : [[tx("Which report is best?", "कौन-सी रिपोर्ट सही है?"), "which report"], [tx("Prices", "शुल्क"), "price"], [tx("Is it accurate?", "क्या सही होती है?"), "accurate"], [tx("Mobile number check", "मोबाइल नंबर जाँच"), "mobile"], [tx("Is my data safe?", "डेटा सुरक्षित?"), "privacy"]];
  const LABEL = { bd: () => tx(`Bhagya Darpan ₹${F().bd}`, `भाग्य दर्पण ₹${F().bd}`), qa: () => tx(`Prashna Uttar ₹${F().qa}`, `प्रश्न उत्तर ₹${F().qa}`),
    both: () => tx(`⭐ Combo ₹${F().both} (save ₹${SAVE()})`, `⭐ कॉम्बो ₹${F().both} (₹${SAVE()} बचत)`) };

  function say(cls, html) { const d = document.createElement("div"); d.className = "m " + cls; d.innerHTML = html; log.appendChild(d); log.scrollTop = log.scrollHeight; return d; }
  function acts(r) {
    const a = document.createElement("div"); a.className = "acts";
    (r.btns || []).forEach(({ k, q }) => { const b = document.createElement("button"); b.type = "button"; b.className = "buy"; b.textContent = LABEL[k](); b.onclick = () => choose(k, q); a.appendChild(b); });
    if (r.go === "free") { const b = document.createElement("button"); b.type = "button"; b.className = "buy"; b.textContent = tx("🎁 Get my free summary", "🎁 मेरा निःशुल्क सार"); b.onclick = goFree; a.appendChild(b); }
    if (r.link) { const l = document.createElement("a"); l.href = r.link; l.textContent = tx("📱 Check my mobile number", "📱 मेरा मोबाइल नंबर जाँचें"); a.appendChild(l); }
    if (r.wa) { const l = document.createElement("a"); l.href = `https://wa.me/${C.WHATSAPP}`; l.target = "_blank"; l.rel = "noopener"; l.textContent = tx("WhatsApp Dhruv ji", "ध्रुव जी को WhatsApp"); a.appendChild(l); }
    if (r.chips) CHIPS().forEach(([lab, q]) => { const b = document.createElement("button"); b.type = "button"; b.textContent = lab; b.onclick = () => ask(q, lab); a.appendChild(b); });
    if (a.children.length) { log.appendChild(a); log.scrollTop = log.scrollHeight; }
  }
  function reply(r) { say("b", r.text); acts(r); history.push({ role: "assistant", content: r.text.replace(/<[^>]+>/g, "") }); }
  async function ask(q, shown) {
    say("u", esc(shown || q)); history.push({ role: "user", content: q });
    let r = answer(q);
    if (!r) { const w = say("b", "…"); r = (await ai(q)) || fallback(); w.remove(); }
    setTimeout(() => reply(r), 250);
  }
  // Pre-select the report (and the question) in the form, then scroll to it.
  function choose(kind, qid) {
    document.querySelectorAll("input[name=rep]").forEach(i => { i.checked = kind === "both" || i.value === kind; i.dispatchEvent(new Event("change")); });
    if (qid && kind !== "bd") {
      const qi = document.querySelector(`#qs input[value="${qid}"]`);
      if (qi && !qi.checked && document.querySelectorAll("#qs input:checked").length < 4) { qi.checked = true; qi.dispatchEvent(new Event("change")); }
    }
    box.classList.add("hide"); fab.classList.remove("hide");
    document.querySelector("input[name=rep]").closest(".card").scrollIntoView({ behavior: "smooth" });
  }
  function goFree() { box.classList.add("hide"); fab.classList.remove("hide"); const f = document.getElementById("freebox"); (f || document.body).scrollIntoView({ behavior: "smooth" }); }
  function open(fromSummary) {
    box.classList.remove("hide"); fab.classList.add("hide");
    if (!opened) { opened = true; reply(hello()); }
    else if (fromSummary && facts && !log.dataset.f) { log.dataset.f = 1; reply(hello()); }
    setTimeout(() => box.querySelector("#am-i").focus(), 100);
  }
  box.querySelector("#am-f").onsubmit = e => { e.preventDefault(); const i = box.querySelector("#am-i"); const q = i.value.trim(); if (!q) return; i.value = ""; ask(q); };

  window.Ankmitra = {
    setFacts(f, cl) { if (!facts || f.lang === L || factsLang !== L) { facts = f; factsLang = f.lang; } client = cl; },
    open, nudge() { fab.animate([{ transform: "scale(1)" }, { transform: "scale(1.12)" }, { transform: "scale(1)" }], { duration: 700, iterations: 3 }); },
    _answer: answer, // for tests
  };
})();

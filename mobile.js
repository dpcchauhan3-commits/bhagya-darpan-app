// Free mobile number numerology check (runs only in the phone browser, nothing is sent anywhere).
// Rules match the full Bhagya Darpan report engine (build_client.py): Moolank/Bhagyank, planet friendship
// table (rules_data.py FRIENDS/ENEMIES), Cheiro compound numbers, Lo Shu missing digits.
(function (root) {
const NUM_PLANET = { 1: "Su", 2: "Mo", 3: "Ju", 4: "Ra", 5: "Me", 6: "Ve", 7: "Ke", 8: "Sa", 9: "Ma" };
const PNAME = { Su: ["Sun", "सूर्य"], Mo: ["Moon", "चंद्र"], Ju: ["Jupiter", "गुरु"], Ra: ["Rahu", "राहु"], Me: ["Mercury", "बुध"],
  Ve: ["Venus", "शुक्र"], Ke: ["Ketu", "केतु"], Sa: ["Saturn", "शनि"], Ma: ["Mars", "मंगल"] };
const FRIENDS = { Su: ["Mo", "Ma", "Ju"], Mo: ["Su", "Me"], Ma: ["Su", "Mo", "Ju"], Me: ["Su", "Ve"], Ju: ["Su", "Mo", "Ma"],
  Ve: ["Me", "Sa"], Sa: ["Me", "Ve"], Ra: ["Me", "Ve", "Sa"], Ke: ["Ma", "Ju"] };
const ENEMIES = { Su: ["Ve", "Sa"], Mo: [], Ma: ["Me"], Me: ["Mo"], Ju: ["Me", "Ve"], Ve: ["Su", "Mo"], Sa: ["Su", "Mo", "Ma"],
  Ra: ["Su", "Mo", "Ma"], Ke: ["Mo", "Ve"] };
// What each digit's planet brings to the phone owner (EN, HI).
const GIFT = {
  1: ["authority, government work, name and self-confidence", "अधिकार, सरकारी कार्य, नाम और आत्मविश्वास"],
  2: ["public dealing, family peace and emotional support", "जन-संपर्क, पारिवारिक शांति और भावनात्मक सहयोग"],
  3: ["knowledge, respect, guidance and blessings of elders", "ज्ञान, सम्मान, मार्गदर्शन और बड़ों का आशीर्वाद"],
  4: ["sudden openings, technology and foreign links, but also confusion", "अचानक अवसर, तकनीक और विदेश संपर्क, पर भ्रम भी"],
  5: ["communication, business deals, sales and networking", "संवाद, व्यापारिक सौदे, बिक्री और नेटवर्किंग"],
  6: ["comfort, attraction, creativity and good relationships", "सुख-सुविधा, आकर्षण, रचनात्मकता और अच्छे संबंध"],
  7: ["intuition, research and spirituality, with some detachment", "अंतर्ज्ञान, शोध और आध्यात्मिकता, कुछ विरक्ति के साथ"],
  8: ["hard work and discipline, with delays and pressure", "परिश्रम और अनुशासन, देरी और दबाव के साथ"],
  9: ["energy, courage, property and quick action", "ऊर्जा, साहस, संपत्ति और तेज़ निर्णय"],
};
// Cheiro compound numbers 10-52: tone only (meanings are in the full report).
const COMP_TONE = { 10: "G", 11: "R", 12: "R", 13: "A", 14: "A", 15: "G", 16: "R", 17: "G", 18: "R", 19: "G", 20: "A", 21: "G", 22: "R",
  23: "G", 24: "G", 25: "G", 26: "R", 27: "G", 28: "R", 29: "R", 30: "A", 31: "A", 32: "G", 33: "G", 34: "G", 35: "R", 36: "G", 37: "G",
  38: "R", 39: "A", 40: "A", 41: "G", 42: "G", 43: "R", 44: "R", 45: "G", 46: "G", 47: "R", 48: "A", 49: "A", 50: "G", 51: "A", 52: "R" };
// Traditional clash pairs (adjacent digits, either order).
const PAIRS = {
  "14": ["Sun–Rahu (eclipse): ego clashes, trouble with seniors or government", "सूर्य–राहु (ग्रहण): अहंकार टकराव, वरिष्ठ/सरकार से परेशानी"],
  "17": ["Sun–Ketu (eclipse): loss of recognition, low confidence", "सूर्य–केतु (ग्रहण): पहचान में कमी, आत्मविश्वास घटता है"],
  "24": ["Moon–Rahu (eclipse): worry, confusion, mood swings", "चंद्र–राहु (ग्रहण): चिंता, भ्रम, मन अस्थिर"],
  "27": ["Moon–Ketu (eclipse): restlessness, emotional distance", "चंद्र–केतु (ग्रहण): बेचैनी, भावनात्मक दूरी"],
  "18": ["Sun–Saturn: struggle with authority and father figures", "सूर्य–शनि: अधिकारियों व पिता-तुल्य लोगों से संघर्ष"],
  "28": ["Moon–Saturn: sadness, delays in money and peace of mind", "चंद्र–शनि: उदासी, धन व मानसिक शांति में देरी"],
  "48": ["Rahu–Saturn: sudden obstacles, legal or debt pressure", "राहु–शनि: अचानक बाधाएँ, कानूनी या कर्ज़ का दबाव"],
};
const red = n => { while (n > 9) n = String(n).split("").reduce((a, d) => a + +d, 0); return n; };
const dsum = n => String(n).split("").reduce((a, d) => a + +d, 0);
const compOf = total => { let c = total; while (c > 52) c = dsum(c); return c >= 10 ? c : null; };
function nfriend(a, b) {
  const pa = NUM_PLANET[a], pb = NUM_PLANET[b];
  if (a === b || FRIENDS[pa].includes(pb)) return "G";
  if (ENEMIES[pa].includes(pb)) return "R";
  return "A";
}
function birthNumbers(dob) { // dob "YYYY-MM-DD"
  const [y, m, d] = dob.split("-").map(Number);
  const moolank = red(d);
  const digits = `${String(d).padStart(2, "0")}${String(m).padStart(2, "0")}${y}`;
  const bhagyank = red(digits.split("").reduce((a, x) => a + +x, 0));
  const lucky = [...new Set([...[1, 2, 3, 4, 5, 6, 7, 8, 9].filter(n => nfriend(moolank, n) === "G"), moolank, bhagyank])].sort();
  const avoid = [1, 2, 3, 4, 5, 6, 7, 8, 9].filter(n => nfriend(moolank, n) === "R" && !lucky.includes(n));
  const grid = digits.split("").map(Number).filter(Boolean).concat([bhagyank]);
  const missing = [1, 2, 3, 4, 5, 6, 7, 8, 9].filter(n => !grid.includes(n));
  // Best totals: lucky for Moolank and not hostile to Bhagyank; those friendly to both first.
  let best = lucky.filter(n => nfriend(bhagyank, n) !== "R");
  if (!best.length) best = lucky.slice();
  best.sort((a, b) => (nfriend(bhagyank, b) === "G") - (nfriend(bhagyank, a) === "G") || a - b);
  return { moolank, bhagyank, lucky, avoid, best, missing };
}
function pairsIn(num) {
  const out = [];
  for (let i = 0; i < num.length - 1; i++) {
    const p = num[i] + num[i + 1], k = [...p].sort().join("");
    if (PAIRS[k]) out.push({ at: i, pair: p, key: k });
  }
  return out;
}
function analyse(dob, mobile) {
  const B = birthNumbers(dob);
  const num = mobile.replace(/\D/g, "").slice(-10);
  const digits = num.split("").map(Number);
  const total = digits.reduce((a, d) => a + d, 0), rootN = red(total), comp = compOf(total);
  const reasons = []; let score = 50;
  const add = (pts, tone, en, hi) => { score += pts; reasons.push({ tone, en, hi }); };
  const P = n => PNAME[NUM_PLANET[n]];
  // 1. Total vs Moolank and Bhagyank
  const fm = nfriend(B.moolank, rootN), fb = nfriend(B.bhagyank, rootN);
  add({ G: 20, A: 0, R: -20 }[fm], fm,
    `Total ${total} → ${rootN} (${P(rootN)[0]}) is ${{ G: "friendly", A: "neutral", R: "hostile" }[fm]} to your Moolank ${B.moolank} (${P(B.moolank)[0]}).`,
    `योग ${total} → ${rootN} (${P(rootN)[1]}) आपके मूलांक ${B.moolank} (${P(B.moolank)[1]}) के लिए ${{ G: "मित्र", A: "सम (तटस्थ)", R: "शत्रु" }[fm]} है।`);
  add({ G: 12, A: 0, R: -12 }[fb], fb,
    `It is ${{ G: "friendly", A: "neutral", R: "hostile" }[fb]} to your Bhagyank ${B.bhagyank} (${P(B.bhagyank)[0]}).`,
    `यह आपके भाग्यांक ${B.bhagyank} (${P(B.bhagyank)[1]}) के लिए ${{ G: "मित्र", A: "सम (तटस्थ)", R: "शत्रु" }[fb]} है।`);
  if ((rootN === 4 || rootN === 8) && !B.lucky.includes(rootN))
    add(-8, "R", `${rootN} (${P(rootN)[0]}) as a phone total tends to bring delays and ups and downs.`, `मोबाइल का योग ${rootN} (${P(rootN)[1]}) देरी और उतार-चढ़ाव देता है।`);
  // 2. Compound number
  if (comp) { const ct = COMP_TONE[comp];
    add({ G: 6, A: 0, R: -6 }[ct], ct, `Compound ${comp} (Cheiro) is ${{ G: "fortunate", A: "mixed", R: "a warning number" }[ct]}.`,
      `कीरो के अनुसार संयुक्त अंक ${comp} ${{ G: "शुभ", A: "मिश्रित", R: "चेतावनी वाला" }[ct]} है।`); }
  // 3. Zeros
  const zeros = digits.filter(d => d === 0).length;
  if (zeros === 0) add(4, "G", "No zero: energy flows without blocks.", "कोई शून्य नहीं: ऊर्जा बिना रुकावट बहती है।");
  else if (zeros >= 2) add(zeros >= 3 ? -12 : -6, "R", `${zeros} zeros: zero blocks the energy of the digit next to it and slows results.`, `${zeros} शून्य: शून्य पास के अंक की ऊर्जा रोकता है और परिणाम धीमे करता है।`);
  else reasons.push({ tone: "A", en: "One zero: acceptable.", hi: "एक शून्य: स्वीकार्य।" });
  if (num.includes("00")) add(-4, "R", "'00' together: a strong block.", "'00' साथ में: बड़ी रुकावट।");
  // 4. Clash pairs
  const pr = pairsIn(num), seen = new Set(); let pp = 0;
  pr.forEach(p => { if (seen.has(p.key)) return; seen.add(p.key); pp += 5; reasons.push({ tone: "R", en: `Pair ${p.pair}: ${PAIRS[p.key][0]}.`, hi: `जोड़ा ${p.pair}: ${PAIRS[p.key][1]}।` }); });
  score -= Math.min(pp, 20);
  // 5. Heavy repeats of 0/2/4/8
  [0, 2, 4, 8].forEach(d => { if (num.includes(String(d).repeat(3))) add(-6, "R", `'${String(d).repeat(3)}': too much ${d === 0 ? "zero" : P(d)[0]} energy.`, `'${String(d).repeat(3)}': ${d === 0 ? "शून्य" : P(d)[1]} की अति।`); });
  // 6. Last digit
  const last = digits[9];
  if (last === 0) add(-8, "R", "Ends in 0: results start well and then fade.", "अंत में 0: काम शुरू होकर अटक जाते हैं।");
  else if (last === B.moolank || last === B.bhagyank) add(10, "G", `Ends in ${last}: your own Moolank/Bhagyank – very good.`, `अंत में ${last}: आपका अपना मूलांक/भाग्यांक – बहुत शुभ।`);
  else if (B.lucky.includes(last)) add(8, "G", `Ends in ${last} (${P(last)[0]}): a lucky digit for you.`, `अंत में ${last} (${P(last)[1]}): आपके लिए शुभ अंक।`);
  else if (B.avoid.includes(last)) add(-8, "R", `Ends in ${last} (${P(last)[0]}): a digit you should avoid.`, `अंत में ${last} (${P(last)[1]}): आपके लिए अशुभ अंक।`);
  else reasons.push({ tone: "A", en: `Ends in ${last}: neutral for you.`, hi: `अंत में ${last}: आपके लिए तटस्थ।` });
  // 7. Lo Shu missing digits filled
  const filled = B.missing.filter(n => digits.includes(n));
  if (filled.length) add(Math.min(filled.length * 2, 6), "G", `Adds digits missing in your Lo Shu grid: ${filled.join(", ")}.`, `आपके लो-शू ग्रिड के अनुपस्थित अंक जोड़ता है: ${filled.join(", ")}।`);
  score = Math.max(0, Math.min(100, score));
  const verdict = score >= 70 ? "G" : score >= 50 ? "A" : "R";
  return { B, num, total, root: rootN, comp, score, verdict, reasons, gift: GIFT[rootN], ideal: idealTotals(B), last3: last3Options(B) };
}
function idealTotals(B) { // realistic 10-digit sums (30-62) with a fortunate compound
  const range = Array.from({ length: 33 }, (_, i) => 30 + i);
  return B.best.slice(0, 3).map(r => {
    const g = range.filter(t => red(t) === r && COMP_TONE[compOf(t)] === "G");
    return { root: r, totals: (g.length ? g : range.filter(t => red(t) === r && COMP_TONE[compOf(t)] !== "R")).slice(0, 3) };
  });
}
function last3Options(B) {
  const ok = d => d !== 0 && !B.avoid.includes(d) && ((d !== 4 && d !== 8) || B.lucky.includes(d));
  const out = [];
  for (let a = 1; a <= 9; a++) for (let b = 1; b <= 9; b++) for (let c = 1; c <= 9; c++) {
    const s = `${a}${b}${c}`;
    if (![a, b, c].every(ok) || pairsIn(s).length || !B.lucky.includes(c) || !B.best.includes(red(a + b + c))) continue;
    const rank = (c === B.moolank) * 4 + (c === B.bhagyank) * 3 + [a, b, c].filter(d => B.missing.includes(d)).length * 2
      + new Set([a, b, c]).size + (B.best[0] === red(a + b + c)) * 2;
    out.push({ s, rank });
  }
  out.sort((x, y) => y.rank - x.rank);
  const pick = [], ends = {};
  for (const o of out) { const e = o.s[2]; if ((ends[e] || 0) >= 2) continue; ends[e] = (ends[e] || 0) + 1; pick.push(o.s); if (pick.length === 5) break; }
  return pick;
}
root.MobileNum = { analyse, birthNumbers, PNAME, NUM_PLANET, GIFT, PAIRS, red };
if (typeof module !== "undefined") module.exports = root.MobileNum;
})(typeof window !== "undefined" ? window : globalThis);

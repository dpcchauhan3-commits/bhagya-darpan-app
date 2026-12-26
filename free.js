// Free 3-page summary (Bhagya Darpan teaser). Runs on the phone like the paid reports, no payment step.
// Uses globals from app.js (C, L, T, $, PLACE, OCC, tzHours, mobile10, loadEngine, finishHtml, BASE).
(() => {
  const FT = {
    hi: { fh: "🎁 निःशुल्क सार रिपोर्ट (3 पृष्ठ)", fnote: "ऊपर जन्म विवरण भरें और अपनी कुंडली + अंकशास्त्र का निःशुल्क सार पाएँ। कोई भुगतान नहीं।",
      fbtn: "🎁 मेरी निःशुल्क रिपोर्ट बनाएँ", fname: "निःशुल्क सार", e_need: "कृपया नाम, जन्म तिथि, समय और स्थान भरें।",
      fafter: "पसंद आई? पूरी रिपोर्ट नीचे चुनें: भाग्य दर्पण ₹{bd}, प्रश्न उत्तर ₹{qa}, या दोनों कॉम्बो ₹{both} (₹{save} की बचत)।",
      fchat: "💬 अंकमित्र से अपनी रिपोर्ट के बारे में पूछें" },
    en: { fh: "🎁 Free summary report (3 pages)", fnote: "Fill your birth details above and get a free summary of your chart + numerology. No payment.",
      fbtn: "🎁 Create my free summary", fname: "Free summary", e_need: "Please fill name, date, time and place of birth.",
      fafter: "Liked it? Choose a full report below: Bhagya Darpan ₹{bd}, Prashna Uttar ₹{qa}, or both as a Combo ₹{both} (save ₹{save}).",
      fchat: "💬 Ask Ankmitra about your report" },
  };
  const ft = k => FT[L][k].replace(/\{(\w+)\}/g, (_, x) => x === "save" ? (C.FEES.bd + C.FEES.qa - C.FEES.both) : C.FEES[x]);
  const EXTRA = ["summary_build.py"];

  const card = document.createElement("section");
  card.className = "card"; card.id = "freebox";
  card.innerHTML = `<h2 id="fh"></h2><div class="note" id="fnote" style="margin:0 0 10px"></div>
    <button type="button" class="btn" id="fbtn"></button><div class="err" id="ferr"></div><div id="fres"></div>
    <div class="note hide" id="fafter"></div>`;
  const s2 = document.querySelector("input[name=rep]").closest(".card");
  s2.parentNode.insertBefore(card, s2);
  const paintFree = () => { ["fh", "fnote", "fbtn"].forEach(id => $(id).textContent = ft(id)); $("fafter").textContent = ft("fafter"); };
  document.querySelectorAll(".lang button").forEach(b => b.addEventListener("click", paintFree));
  paintFree();

  function client() {
    const lat = parseFloat($("lat").value), lon = parseFloat($("lon").value);
    let pl = PLACE;
    if (!pl && !isNaN(lat) && !isNaN(lon)) pl = { place: $("placeq").value || "—", place_hi: "", lat, lon, timezone: "Asia/Kolkata" };
    const name = $("name").value.trim();
    if (!pl || name.length < 2 || !$("date").value || !$("time").value) return null;
    const occ = OCC.find(o => o[0] === $("occupation").value) || OCC[7];
    const age = (Date.now() - new Date($("date").value)) / (365.25 * 864e5);
    return { name, name_hi: $("name_hi").value.trim() || name, date: $("date").value, time: $("time").value,
      tz: tzHours(pl.timezone, $("date").value, $("time").value), lat: pl.lat, lon: pl.lon,
      place: pl.place, place_hi: pl.place_hi || pl.place, gender: document.querySelector("input[name=gender]:checked").value,
      mobile: mobile10(), name_num: name, report_date: new Date().toISOString().slice(0, 10),
      ...(occ[1] ? { occupation: occ[1], occupation_hi: occ[2] } : {}), ...($("concern").value ? { concern: $("concern").value } : {}), ...(age < 12 ? { child: true } : {}) };
  }
  let extraDone = null;
  async function engine() {
    const py = await loadEngine();
    if (!extraDone) extraDone = Promise.all(EXTRA.map(async f => {
      const b = new Uint8Array(await (await fetch(BASE + "engine/" + f)).arrayBuffer());
      py.FS.writeFile("/tmp/bd/" + f, b);
    })).catch(e => { extraDone = null; throw e; });
    await extraDone;
    return py;
  }

  $("fbtn").onclick = async () => {
    $("ferr").textContent = ""; $("fres").innerHTML = "";
    const cl = client();
    if (!cl) { $("ferr").textContent = ft("e_need"); return; }
    const langs = [...document.querySelectorAll("input[name=rl]:checked")].map(i => i.value);
    if (!langs.length) langs.push(L);
    $("fbtn").disabled = true;
    window.bdLead && bdLead({ source: "free_summary", name: cl.name, mobile: cl.mobile, dob: cl.date, time: cl.time, place: cl.place, gender: cl.gender });
    try {
      const py = await engine();
      const fn = py.globals.get("runner").summary;
      for (const lang of langs) {
        const w = document.createElement("div"); w.className = "wait"; $("fres").appendChild(w);
        w.innerHTML = `<span class="spin"></span>${ft("fname")} · ${lang === "hi" ? "हिंदी" : "English"} — ${T[L].making}`;
        await new Promise(r => setTimeout(r, 50));
        try {
          const r = JSON.parse(fn(JSON.stringify(cl), lang, JSON.stringify(C.FEES)));
          window.Ankmitra && window.Ankmitra.setFacts(r.facts, cl);
          const url = URL.createObjectURL(new Blob([finishHtml(r.html)], { type: "text/html" }));
          const a = document.createElement("a"); a.href = url; a.target = "_blank";
          a.innerHTML = `🎁 <span>${ft("fname")} · ${lang === "hi" ? "हिंदी" : "English"}<br><small style="font-weight:400">${T[L].open}</small></span>`;
          w.replaceWith(a);
        } catch (e) { console.error(e); w.textContent = "⚠️ " + T[L].e_gen; }
      }
      $("fafter").classList.remove("hide");
      if (window.Ankmitra) {
        const b = document.createElement("button"); b.type = "button"; b.className = "ghost"; b.style.marginTop = "8px";
        b.textContent = ft("fchat"); b.onclick = () => window.Ankmitra.open(true); $("fres").appendChild(b);
        window.Ankmitra.nudge();
      }
    } catch (e) { console.error(e); $("ferr").textContent = T[L].e_gen; }
    $("fbtn").disabled = false;
  };
  // results links in #fres use the same look as the paid ones
  const st = document.createElement("style");
  st.textContent = "#fres a{display:flex;align-items:center;gap:10px;padding:13px;margin:8px 0;border-radius:10px;background:var(--ind2);color:var(--gold2);text-decoration:none;font-weight:700}#fres .wait{padding:13px;margin:8px 0;border-radius:10px;background:#f4eedc;color:var(--ind2)}#freebox{border-left-color:#B87333;background:linear-gradient(180deg,#fff,#FBF1DC)}";
  document.head.appendChild(st);
})();

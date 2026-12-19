"""Free summary ("Bhagya Darpan – Free Summary", 3 pages) + facts for the Ankmitra chat bot.

    python3 summary_build.py client.json en|hi [fees.json]

Reuses the full report (build_client.py) and the Q&A engine (qa_build.py) without changing them, so the
summary always agrees with the paid reports. Writes:
  out/SUM_<slug>_<lang>.html  – 3-page teaser that ends with the 399 / 299 / 599 offer
  out/BOT_<slug>_<lang>.json  – short facts the Ankmitra bot answers from (no timing windows: those are paid)
"""
import sys, os, re, json, runpy, tempfile

SRC = "/tmp/bd"
CLIENT, LANG = sys.argv[1], sys.argv[2]
FEES = {"bd": 399, "qa": 299, "both": 599}
if len(sys.argv) > 3 and sys.argv[3]:
    FEES.update(json.load(open(sys.argv[3])))
APP_URL = "https://dpcchauhan3-commits.github.io/bhagya-darpan-app/"
BOT = "Ankmitra"

# ---- 1. full report namespace (all charts, numbers, strengths, remedies) ----
argv0 = sys.argv[:]
sys.argv = ["build_client.py", CLIENT, LANG]
B = runpy.run_path(f"{SRC}/build_client.py", run_name="__main__")
CL = B["CL"]
try: os.unlink(f"{SRC}/out/{CL['slug']}_{LANG}.html")
except OSError: pass

# ---- 2. Q&A engine: per-topic verdicts (only the part above the HTML section is run) ----
qf = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, dir=f"{SRC}/out")
json.dump({"client": os.path.abspath(CLIENT), "date": B["NOW"].strftime("%Y-%m-%d"), "years": 3, "questions": []}, qf); qf.close()
qsrc = open(f"{SRC}/qa_build.py", encoding="utf-8").read().split("# ---------------- HTML ----------------")[0]
sys.argv = ["qa_build.py", qf.name, LANG]
Q = {"__name__": "qa_engine", "__file__": f"{SRC}/qa_build.py"}
try: exec(compile(qsrc, f"{SRC}/qa_build.py", "exec"), Q)
finally: os.unlink(qf.name)
sys.argv = argv0

t, box, ul, table, h1 = B["t"], B["box"], B["ul"], B["table"], B["h1"]
G, A, R = B["G"], B["A"], B["R"]
DOT = {"G": G, "A": A, "R": R}
PNAME, SIGNS, NAKSHATRAS, NUM_TRAIT = B["PNAME"], B["SIGNS"], B["NAKSHATRAS"], B["NUM_TRAIT"]
c, NAME, DOB_TXT = B["c"], B["NAME"], B["DOB_TXT"]
moolank, bhagyank, kua = B["moolank"], B["bhagyank"], B["kua"]
lucky, avoid = B["lucky"], B["avoid"]
md_now, ad_now = B["md_now"], B["ad_now"]
child, student = B["child"], B["student"]
tot, root = B["tot"], B["root"]
LOGO = B["LOGO"]
P = lambda p: t(*PNAME[p])
S = lambda s: t(*SIGNS[s - 1])
mi, mp = B["mi"], B["mp"]; li, lp = B["li"], B["lp"]

if child: TOPICS = ["education", "health", "general"]
elif student: TOPICS = ["education", "career", "foreign", "health", "general"]
else: TOPICS = ["career", "business", "wealth", "marriage" if not CL.get("married") else "married_life", "property", "foreign", "health"]
AN = {k: Q["analyse"](k) for k in TOPICS}
VERD = {"G": ("Strong", "प्रबल"), "A": ("Possible with effort", "प्रयास से संभव"), "R": ("Delayed – needs remedy", "विलंब – उपाय आवश्यक")}

NOPG = lambda x: re.sub(r"\s*\((page|पृष्ठ) [0-9–]+\)", "", x)
# ---- pages ----
pages, pn = [], [0]
CSS = B["CSS"] + """
/* lighter gold + copper on purple (user, 2026-12-19) */
.page{background:#FBF6EC}.page::before{border-color:#E2BE6A}
.hdr{border-bottom-color:#D9915A}.ftr{border-top-color:#E2BE6A}
h1,h3{color:#2B1660}.sub{color:#B87333}
th{background:#2B1660;color:#FBEBC0}tr:nth-child(even) td{background:#FBF1DC}
.box{border-color:#E8D3A0;border-left:3pt solid #B87333;background:#FFFDF8;box-shadow:inset 3pt 0 0 -1.5pt #E2BE6A}
.box.ind{background:linear-gradient(135deg,#2B1660,#170B33);color:#FBEBC0;border-color:#D9915A}.box.ind h3{color:#E2BE6A}
.loshu td{border-color:#D9915A}
"""
CSS += """
.free{display:inline-block;background:linear-gradient(90deg,#E2BE6A,#D9915A);color:#170B33;font-weight:800;border-radius:2mm;padding:.4mm 2.5mm;font-size:9pt;letter-spacing:.5pt}
.lock{color:#9a8bb5;font-size:9pt}
.offer{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;margin:2mm 0 3mm}
.offer .o{border:0.8pt solid #E2BE6A;border-radius:2mm;padding:3mm;background:#fffdf7;position:relative}
.offer .o h3{margin-bottom:1mm}.offer .o .pr{font-size:20pt;font-weight:800;color:#2a1a5e;font-family:"Cormorant Garamond",serif}
.offer .o ul{font-size:9pt;padding-left:4mm}.offer .best{background:linear-gradient(160deg,#2B1660,#170B33);color:#FBEBC0;border:1.5pt solid #D9915A}
.offer .best h3,.offer .best .pr{color:#E2BE6A}.offer .rib{position:absolute;top:-3mm;right:3mm;background:linear-gradient(90deg,#B87333,#D9915A);color:#fff;font-size:8pt;font-weight:700;padding:.5mm 2mm;border-radius:1mm}
.strike{text-decoration:line-through;color:#cbb98c;font-size:11pt;margin-right:2mm}
.save{background:#eaf5ec;border:0.8pt solid #3f9a5a;border-radius:2mm;padding:2.5mm 4mm;margin-bottom:3mm;font-size:10.5pt}
.cta{display:flex;gap:4mm;align-items:center}.cta img{width:26mm}.cta .q{text-align:center;font-size:8pt}
"""

def page(body):
    pn[0] += 1
    hd = (f'<div class="hdr"><img src="file://{LOGO}D_seal_loshu_icon_transparent.png"><span>{t("Bhagya Darpan","भाग्य दर्पण")} <span class="free">{t("FREE SUMMARY","निःशुल्क सार")}</span></span>'
          f'<span class="hr">{NAME} · {DOB_TXT}</span></div>'
          f'<div class="ftr"><span>astronumerologybydhruv · Dhruv Chaauhan · 8487045673</span><span>{pn[0]} / 3</span></div>')
    pages.append(f'<section class="page">{hd}<div class="body">{body}</div></section>')

# Page 1: who you are
details = table([
    [t("Name", "नाम"), NAME],
    [t("Birth", "जन्म"), f'{DOB_TXT}, {t(B["TIME_TXT"], B["TIME_HI"])} IST'],
    [t("Place", "स्थान"), B["PLACE"]],
    [t("Lagna (Ascendant)", "लग्न"), f'{S(c.lagna)} · {t(*NAKSHATRAS[li])}-{lp}'],
    [t("Moon sign · Nakshatra", "राशि · नक्षत्र"), f'{S(c.sign["Mo"])} · {t(*NAKSHATRAS[mi])}-{mp}'],
    [t("Running dasha", "चल रही दशा"), f'{P(md_now)} – {P(ad_now)}'],
    [t("Moolank · Bhagyank · Kua", "मूलांक · भाग्यांक · कुआ"), f"{moolank} · {bhagyank} · {kua}"],
    [t("Name number (Chaldean)", "नामांक (कैल्डियन)"), f"{B['name_use']} = {tot}/{root}"],
    [t("Lucky numbers · Avoid", "शुभ अंक · अशुभ"), f'{", ".join(map(str, lucky))} · {", ".join(map(str, avoid)) or "–"}'],
], cls="kv")
nature = (f'<p><b>{t("Moolank", "मूलांक")} {moolank}:</b> {t(*NUM_TRAIT[moolank])}.</p>'
          f'<p><b>{t("Bhagyank", "भाग्यांक")} {bhagyank}:</b> {t(*NUM_TRAIT[bhagyank])}.</p>'
          f'<p><b>{t("Lagna", "लग्न")} {S(c.lagna)}:</b> {t("lord", "स्वामी")} {P(B["E"].lord[1])} {t("in the", "")} {B["H"](c.house[B["E"].lord[1]])} {t("house", "भाव में")}.</p>')
page(h1("Your Free Summary", "आपका निःशुल्क सार", "Birth chart + numerology in 3 pages · made from the same engine as the full report",
        "3 पृष्ठों में कुंडली + अंकशास्त्र · पूरी रिपोर्ट वाले ही इंजन से")
     + f'<div class="grid2"><div>{details}</div><div>{B["chart_svg"](*B["vchart"]("D1"), t("Lagna Chart (D1)", "लग्न कुंडली (D1)"))}</div></div>'
     + box(t("Your nature in brief", "संक्षेप में आपका स्वभाव"), nature)
     + '<div class="grid2">' + box(t("Your Lo Shu grid", "आपका लो-शू ग्रिड"), B["grid"]
         + f'<p class="note">{t("Missing numbers", "अनुपस्थित अंक")}: <b>{", ".join(map(str, B["missing_nums"])) or "–"}</b> · '
         + t("how to add them (21-day plan, crystals, name spelling) is in the full report 🔒", "इन्हें जोड़ने की विधि (21-दिवसीय योजना, क्रिस्टल, नाम वर्तनी) पूरी रिपोर्ट में 🔒") + '</p>')
     + box(t("Your lucky elements", "आपके शुभ तत्व"), ul([
         t(f"<b>Lucky numbers:</b> {', '.join(map(str, lucky))}", f"<b>शुभ अंक:</b> {', '.join(map(str, lucky))}"),
         t(f"<b>Numbers to avoid:</b> {', '.join(map(str, avoid)) or '–'}", f"<b>टालें:</b> {', '.join(map(str, avoid)) or '–'}"),
         t(f"<b>Lucky dates:</b> {', '.join(str(d) for d in range(1, 32) if B['red'](d) in lucky)}", f"<b>शुभ तिथियाँ:</b> {', '.join(str(d) for d in range(1, 32) if B['red'](d) in lucky)}"),
         t(f"<b>Power day:</b> {B['DAY'][B['NUM_PLANET'][moolank]][0]}", f"<b>शक्ति दिवस:</b> {B['DAY'][B['NUM_PLANET'][moolank]][1]}"),
         t("<b>Best mobile-number total:</b> see the free Mobile Numerology check in the app", "<b>मोबाइल नंबर का श्रेष्ठ योग:</b> ऐप में निःशुल्क मोबाइल अंकशास्त्र जाँच देखें")])) + '</div>'
     + f'<p class="note">{t("Calculations: Lahiri ayanamsa, Vimshottari dasha, Chaldean numerology. Guidance, not a guarantee.", "गणना: लाहिरी अयनांश, विंशोत्तरी दशा, कैल्डियन अंकशास्त्र। मार्गदर्शन, गारंटी नहीं।")}</p>')

# Page 2: life at a glance (strengths and challenges in full, one remedy, the rest locked)
lock = f'<span class="lock">🔒 {t("in full report", "पूरी रिपोर्ट में")}</span>'
area_rows = [[t(*AN[k]["T"]["n"]), f'{DOT[AN[k]["verdict"]]} {t(*VERD[AN[k]["verdict"]])}', f'<span class="lock">🔒 {t("exact months + remedy", "सटीक महीने + उपाय")}</span>'] for k in TOPICS]
pyrs = " · ".join(f"{y} = {B['py'](y)}" for y in (2027, 2028, 2029))
page(h1("Your Life at a Glance", "एक नज़र में आपका जीवन", f"{SIGNS[c.lagna-1][0]} Lagna · Moolank {moolank} · Bhagyank {bhagyank}",
        f"{SIGNS[c.lagna-1][1]} लग्न · मूलांक {moolank} · भाग्यांक {bhagyank}")
     + f'<div class="grid2">{box(t("Your top strengths", "आपकी प्रमुख शक्तियाँ"), ul([NOPG(x) for x in B["strengths"]]))}{box(t("Your main challenges", "आपकी मुख्य चुनौतियाँ"), ul([NOPG(x) for x in B["chal"]]))}</div>'
     + box(t("Your life areas – next 3 years", "आपके जीवन क्षेत्र – अगले 3 वर्ष"),
           table(area_rows, head=[t("Area", "क्षेत्र"), t("Outlook", "दृष्टि"), t("When exactly?", "ठीक कब?")]))
     + box(t("One remedy to start today", "आज से शुरू करें यह एक उपाय"), ul([NOPG(B["rem3"][1])]), "ind")
     + box(t("Also worked out for you, inside the full report", "पूरी रिपोर्ट में आपके लिए और भी"),
           ul([t("Best gemstone after D1 + D9 check, Rudraksha, mantra and pooja plan", "D1 + D9 जाँच के बाद श्रेष्ठ रत्न, रुद्राक्ष, मंत्र व पूजा योजना") + " " + lock,
               t("Lo Shu grid, missing numbers and name-spelling suggestions", "लो-शू ग्रिड, अनुपस्थित अंक व नाम वर्तनी सुझाव") + " " + lock,
               t("Lal Kitab upay, Vastu guide, career and wealth blueprint", "लाल किताब उपाय, वास्तु, करियर व धन ब्लूप्रिंट") + " " + lock,
               t("2027–2029 roadmap: dasha + transit, period by period", "2027–2029 रोडमैप: दशा + गोचर, अवधि-दर-अवधि") + " " + lock]))
     + f'<p class="note">{t("Personal years", "व्यक्तिगत वर्ष")}: {pyrs}. {DOT["G"]} {t("strong", "प्रबल")} &nbsp;{DOT["A"]} {t("with effort", "प्रयास से")} &nbsp;{DOT["R"]} {t("delayed", "विलंब")}</p>')

# Page 3: the offer
sep = FEES["bd"] + FEES["qa"]; saving = sep - FEES["both"]
offer = f'''<div class="offer">
<div class="o"><h3>{t("Bhagya Darpan", "भाग्य दर्पण")}</h3><div class="pr">₹{FEES["bd"]}</div>{ul([t("~20-page astro-numerology book", "लगभग 20 पृष्ठ की पुस्तक"), t("All charts, yogas, doshas, dasha", "सभी कुंडलियाँ, योग, दोष, दशा"), t("Gemstone, Rudraksha, mantra, Lal Kitab, Vastu", "रत्न, रुद्राक्ष, मंत्र, लाल किताब, वास्तु"), t("Name correction + Lo Shu", "नाम सुधार + लो-शू"), t("2027–2029 roadmap", "2027–2029 रोडमैप")])}</div>
<div class="o"><h3>{t("Prashna Uttar", "प्रश्न उत्तर")}</h3><div class="pr">₹{FEES["qa"]}</div>{ul([t("Your 4 questions answered", "आपके 4 प्रश्नों के उत्तर"), t("Exact time windows (month–year)", "सटीक समय (माह–वर्ष)"), t("Year-by-year outlook", "वर्षवार दृष्टि"), t("Remedy for each question", "हर प्रश्न का उपाय")])}</div>
<div class="o best"><span class="rib">{t("BEST VALUE", "सबसे फ़ायदेमंद")}</span><h3>{t("Combo: both reports", "कॉम्बो: दोनों रिपोर्ट")}</h3><div class="pr"><span class="strike">₹{sep}</span>₹{FEES["both"]}</div>{ul([t("Full book + your 4 answers", "पूरी पुस्तक + आपके 4 उत्तर"), t(f"You save ₹{saving}", f"आपकी बचत ₹{saving}"), t("English and Hindi PDFs", "हिंदी और अंग्रेज़ी PDF"), t("Same birth details, no re-entry", "वही जन्म विवरण, दोबारा भरना नहीं")])}</div>
</div>'''
cta = f'''<div class="cta"><div style="flex:1">{ul([t(f"Open the app: <b>{APP_URL}</b>", f"ऐप खोलें: <b>{APP_URL}</b>"),
    t("Your details are already filled – choose the report and pay securely (UPI / card).", "आपका विवरण पहले से भरा है – रिपोर्ट चुनें और सुरक्षित भुगतान करें (UPI / कार्ड)।"),
    t(f"Questions first? Ask <b>{BOT}</b>, our free chat helper in the app, or WhatsApp 8487045673.", f"पहले कुछ पूछना है? ऐप में हमारे निःशुल्क चैट सहायक <b>{BOT}</b> से पूछें, या WhatsApp 8487045673।")])}</div>
<div class="q"><img src="file:///tmp/bd/qr_app.png"><br>{t("Open the app", "ऐप खोलें")}</div></div>'''
page(h1("Unlock Your Complete Guidance", "अपना संपूर्ण मार्गदर्शन खोलें", "This summary shows WHAT is in your chart. The full reports show WHEN, WHY and WHAT TO DO.",
        "यह सार बताता है कि कुंडली में क्या है। पूरी रिपोर्ट बताती है कब, क्यों और क्या करें।")
     + offer
     + f'<div class="save">{t(f"Bought separately: ₹{FEES['bd']} + ₹{FEES['qa']} = <b>₹{sep}</b>. As a combo: <b>₹{FEES['both']}</b> – you save <b>₹{saving}</b> and get both books together.", f"अलग-अलग: ₹{FEES['bd']} + ₹{FEES['qa']} = <b>₹{sep}</b>। कॉम्बो में: <b>₹{FEES['both']}</b> – <b>₹{saving}</b> की बचत और दोनों पुस्तकें एक साथ।")}</div>'
     + box(t("How to get it", "कैसे प्राप्त करें"), cta)
     + '<div class="grid2">' + box(t("Ask anything in Prashna Uttar", "प्रश्न उत्तर में कुछ भी पूछें"), ul([
         t("When will I get a job, promotion or growth?", "नौकरी, पदोन्नति या तरक्की कब मिलेगी?"),
         t("When will I marry? Love or arranged?", "शादी कब होगी? प्रेम या अरेंज्ड?"),
         t("When will money grow and loans end?", "धन कब बढ़ेगा और कर्ज़ कब खत्म होगा?"),
         t("Can I buy a house, or go abroad?", "क्या मकान ले पाऊँगा, या विदेश जा पाऊँगा?")]))
     + box(t("Follow Divine Aura for daily remedies", "दैनिक उपायों के लिए Divine Aura फ़ॉलो करें"),
           f'<div class="cta" style="justify-content:space-around"><div class="q"><img src="file:///tmp/bd/qr_yt.png"><br>YouTube @divineaura.55</div><div class="q"><img src="file:///tmp/bd/qr_ig.png"><br>Instagram @divine__aura23</div></div>') + '</div>'
     + f'<p class="note">{t("Traditional guidance based on Vedic astrology and numerology, not a guarantee. Free will and effort shape outcomes.", "वैदिक ज्योतिष और अंकशास्त्र पर आधारित पारंपरिक मार्गदर्शन, गारंटी नहीं। परिणाम प्रयास और कर्म से बनते हैं।")}</p>')

os.makedirs(f"{SRC}/out", exist_ok=True)
out = f"{SRC}/out/SUM_{CL['slug']}_{LANG}.html"
open(out, "w", encoding="utf-8").write(f'<!doctype html><html lang="{LANG}"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{LANG}">{"".join(pages)}</body></html>')

# ---- facts for Ankmitra (plain text, no timing windows) ----
plain = lambda s: re.sub(r"\s*\((page|पृष्ठ) [0-9–]+\)", "", re.sub(r"<[^>]+>", "", s)).strip()
gem = B["gems"][0]
facts = {
    "name": CL["name"], "name_hi": CL.get("name_hi", CL["name"]), "lang": LANG, "child": bool(child), "student": bool(student),
    "lagna": S(c.lagna), "moon": S(c.sign["Mo"]), "nakshatra": t(*NAKSHATRAS[mi]), "sun": S(c.sign["Su"]),
    "dasha": f"{P(md_now)} – {P(ad_now)}", "md": P(md_now), "ad": P(ad_now),
    "moolank": moolank, "bhagyank": bhagyank, "kua": kua, "name_number": f"{tot}/{root}", "name_planet": P(B["NUM_PLANET"][root]),
    "lucky": lucky, "avoid": avoid, "nature": plain(t(*NUM_TRAIT[moolank])), "path": plain(t(*NUM_TRAIT[bhagyank])),
    "strengths": [plain(x) for x in B["strengths"]], "challenges": [plain(x) for x in B["chal"]],
    "remedy": plain(B["rem3"][1]), "mantra_planet": P(md_now), "mantra": B["MANTRA"][md_now],
    "gem_planet": P(gem["p"]), "gem_ok": bool(gem["ok"]) and not child,
    "missing": list(B.get("missing_nums", [])),
    "personal_years": {str(y): B["py"](y) for y in (2027, 2028, 2029)},
    "areas": {k: {"label": t(*AN[k]["T"]["n"]), "verdict": AN[k]["verdict"], "verdict_txt": t(*VERD[AN[k]["verdict"]]),
                  "why": [plain(x[1]) for x in AN[k]["astro"][:2]]} for k in TOPICS},
    "fees": FEES,
}
json.dump(facts, open(f"{SRC}/out/BOT_{CL['slug']}_{LANG}.json", "w", encoding="utf-8"), ensure_ascii=False)
print(out)

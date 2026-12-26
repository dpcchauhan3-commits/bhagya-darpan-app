"""Client-agnostic Bhagya Darpan builder: python3 build_client.py client.json en|hi
Every page is generated from the one-time birth data in client.json via the rules engine."""
import sys, json, datetime as dt
sys.path.insert(0, "/tmp/bd")
from engine.astro import Chart, vargas, PLANETS, transit_signs, nakshatra
from engine.engine import Engine, rel
from engine.rules_data import *
from engine.knowledge import *
from engine.upay import NAAM, plan_html

CL = json.load(open(sys.argv[1])); LANG = sys.argv[2]
LOGO = "/mnt/project-files/logo/final_seal_loshu/"
def t(en, hi): return en if LANG == "en" else hi
chart = Chart(CL["name"], CL["date"], CL["time"], CL.get("tz", 5.5), CL["lat"], CL["lon"])
VJ = vargas(chart)
E = Engine(chart, VJ)
NOW = dt.datetime.strptime(CL.get("report_date", "2026-12-16"), "%Y-%m-%d")
c = chart
NAME = t(CL["name"], CL["name_hi"])
bd = c.local
MON_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
DOB_TXT = t(bd.strftime("%d %B %Y"), f"{bd.day:02d} {MON_HI[bd.month-1]} {bd.year}")
TIME_TXT = bd.strftime("%I:%M %p").lstrip("0")
TIME_HI = ("सुबह " if bd.hour < 12 else "दोपहर " if bd.hour < 17 else "शाम " if bd.hour < 20 else "रात ") + f"{(bd.hour-1)%12+1}:{bd.minute:02d}"
PLACE = t(CL["place"], CL["place_hi"])

# ---------------- layout helpers (same look as the sample report) ----------------
POS = {1:(150,82),2:(75,40),3:(38,80),4:(75,150),5:(38,222),6:(75,262),7:(150,220),8:(225,262),9:(262,222),10:(225,150),11:(262,80),12:(225,40)}
SIGNPOS = {1:(150,128),2:(75,14),3:(14,75),4:(108,150),5:(14,228),6:(75,290),7:(150,176),8:(225,290),9:(288,228),10:(192,150),11:(288,75),12:(225,14)}
AB = {"Su": ("Su", "सू"), "Mo": ("Mo", "चं"), "Ma": ("Ma", "मं"), "Me": ("Me", "बु"), "Ju": ("Ju", "गु"), "Ve": ("Ve", "शु"), "Sa": ("Sa", "श"), "Ra": ("Ra", "रा"), "Ke": ("Ke", "के")}
def lbl(p):
    s = t(*AB[p])
    if c.retro.get(p) and p not in ("Ra", "Ke"): s += t("(R)", "(व)")
    return s
def chart_svg(lagna_sign, planets, title):
    s = ['<svg viewBox="-4 -4 308 308" class="chart"><rect x="0" y="0" width="300" height="300" fill="#fffaf0" stroke="#b8902f" stroke-width="2"/>',
         '<g stroke="#b8902f" stroke-width="1.3"><line x1="0" y1="0" x2="300" y2="300"/><line x1="300" y1="0" x2="0" y2="300"/>',
         '<polygon points="150,0 300,150 150,300 0,150" fill="none"/></g>']
    for h in range(1, 13):
        sign = (lagna_sign - 1 + h - 1) % 12 + 1
        x, y = SIGNPOS[h]; s.append(f'<text x="{x}" y="{y+4}" class="sg">{sign}</text>')
        x, y = POS[h]; labs = planets.get(sign, [])
        if h == 1: labs = [t("Asc", "लग्न")] + labs
        if len(labs) > 4: labs = [" ".join(labs[i:i+2]) for i in range(0, len(labs), 2)]
        for i, l in enumerate(labs):
            yy = y + (i - (len(labs) - 1) / 2) * 15
            s.append(f'<text x="{x}" y="{yy+4}" class="pl">{l}</text>')
    s.append('</svg>')
    return f'<div class="chartbox">{"".join(s)}<div class="ctitle">{title}</div></div>'
def vchart(name):
    d = {}
    for k in PLANETS: d.setdefault(VJ[name][k], []).append(lbl(k) if name == "D1" else t(*AB[k]))
    return VJ[name]["La"], d

CSS = open("/tmp/bd/style.css").read()
pages = []; pn = [0]
def page(body, cls="", header=True, cont=False):
    """cont=True adds a continuation page ("19A") so later page numbers and page references stay the same."""
    if not cont: pn[0] += 1
    hd = ""
    if header:
        hd = (f'<div class="hdr"><img src="file://{LOGO}D_seal_loshu_icon_transparent.png"><span>{t("Bhagya Darpan","भाग्य दर्पण")}</span>'
              f'<span class="hr">{NAME} · {DOB_TXT}</span></div>'
              f'<div class="ftr"><span>astronumerologybydhruv · Dhruv Chaauhan · 8487045673</span><span>{pn[0]}{"A" if cont else ""}</span></div>')
    pages.append(f'<section class="page {cls}">{hd}<div class="body">{body}</div></section>')
def fit(html, rows, room):
    """Shrink a page's content slightly when its longest table has more rows than the page has room for."""
    return f'<div style="zoom:{max(0.8, room / rows):.3f}">{html}</div>' if rows > room else html
def h1(en, hi, sub_en="", sub_hi=""):
    sub = t(sub_en, sub_hi)
    return f'<h1>{t(en,hi)}</h1>' + (f'<div class="sub">{sub}</div>' if sub else '')
def table(rows, head=None, cls=""):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>" if head else ""
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="{cls}">{h}{b}</table>'
def box(title, body, cls=""): return f'<div class="box {cls}"><h3>{title}</h3>{body}</div>'
def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
G, A, R = '<span class="dot g"></span>', '<span class="dot a"></span>', '<span class="dot r"></span>'
exec(open("/tmp/bd/engine/report_blocks.py").read())
def P(p): return t(*PNAME[p])
def S(s): return t(*SIGNS[s - 1])
def H(h): return t(f"{h}{'st' if h==1 else 'nd' if h==2 else 'rd' if h==3 else 'th'}", f"{h}वें")
def dms(x): return f"{int(x % 30)}°{int((x % 1) * 60):02d}'"
DIG = {"exalted": ("exalted", "उच्च"), "debilitated": ("debilitated", "नीच"), "moolatrikona": ("moolatrikona", "मूलत्रिकोण"), "own": ("own sign", "स्वराशि"),
       "friend": ("friendly sign", "मित्र राशि"), "enemy": ("enemy sign", "शत्रु राशि"), "neutral": ("neutral sign", "सम राशि")}
def dig(p): return t(*DIG[E.dignity(p)]) if p not in ("Ra", "Ke") else "–"

# ---------------- numerology ----------------
def red(n):
    while n > 9: n = sum(map(int, str(n)))
    return n
moolank = red(bd.day); bhagyank = red(sum(map(int, bd.strftime("%d%m%Y"))))
ysum = red(sum(map(int, str(bd.year)[-2:])))  # Kua uses last two digits of year
male = CL.get("gender", "M") == "M"
if bd.year < 2000: kua = red(10 - ysum if male else ysum + 5) if (10 - ysum if male else ysum + 5) > 0 else 9
else: kua = red(9 - ysum if male else ysum + 6) or 9
if kua == 5: kua = 2 if male else 8
kua = kua or 9
dob_digits = [int(x) for x in bd.strftime("%d%m%Y") if x != "0"]
grid_digits = dob_digits + [bhagyank] + ([kua] if CL.get("loshu_kua") else [])
cnt = {n: grid_digits.count(n) for n in range(1, 10)}
missing_nums = [n for n in range(1, 10) if cnt[n] == 0]
def py(year): return red(bd.day + bd.month + sum(map(int, str(year))))
def nfriend(a, b):
    pa, pb = NUM_PLANET[a], NUM_PLANET[b]
    if a == b or pb in FRIENDS.get(pa, []): return "G"
    if pb in ENEMIES.get(pa, []): return "R"
    return "A"
lucky = sorted({n for n in range(1, 10) if nfriend(moolank, n) == "G"} | {moolank, bhagyank})
avoid = sorted(n for n in range(1, 10) if nfriend(moolank, n) == "R" and n not in lucky)
neutral = [n for n in range(1, 10) if n not in lucky and n not in avoid]
name_use = CL.get("name_num", CL["name"])
def name_score(nm):
    tot, root, comp = Engine.chaldean(nm)
    s = 0
    if comp: s += {"G": 3, "A": 0, "R": -3}[comp[2]]
    s += {"G": 2, "A": 0, "R": -3}[nfriend(moolank, root)]
    if NUM_PLANET[root] == E.lord[1]: s += 2
    if root in (4, 8): s -= 1
    return tot, root, comp, s
def variants(nm):
    parts = nm.split(); out = set()
    for i, w in enumerate(parts):
        for j, ch in enumerate(w):
            if ch.lower() in "aeiou":
                out.add(" ".join(parts[:i] + [w[:j+1] + ch.lower() + w[j+1:]] + parts[i+1:]))
        out.add(" ".join(parts[:i] + [w + "a"] + parts[i+1:]))
        out.add(" ".join(parts[:i] + [w + "h"] + parts[i+1:]))
    return out
base = name_score(name_use)
cands = sorted(((name_score(v), v) for v in variants(name_use)), key=lambda x: -x[0][3])
sugg, seen_roots = [], {base[1]}
for sc, v in cands:
    if sc[3] > base[3] and sc[1] not in seen_roots:
        sugg.append((v, sc)); seen_roots.add(sc[1])
    if len(sugg) == 3: break
mob = CL.get("mobile", "").replace(" ", "")
mob_total = sum(map(int, mob)) if mob else 0
mob_root = red(mob_total) if mob else 0

# ---------------- transits: key ingress dates ----------------
def ingresses(start, end, bodies=("Sa", "Ju", "Ra")):
    out = []; prev = transit_signs(start - dt.timedelta(hours=5.5)); d = start
    while d < end:
        d += dt.timedelta(days=2)
        cur = transit_signs(d - dt.timedelta(hours=5.5))
        for b in bodies:
            if cur[b] != prev[b]: out.append((d, b, cur[b]))
        prev = cur
    return out
ING = ingresses(dt.datetime(2027, 1, 1), dt.datetime(2030, 1, 1))
FC = E.forecast_pd(NOW, dt.datetime(2030, 1, 1))
md_now, ad_now, pd_now = c.running(NOW)
age = (NOW - bd).days // 365
student = CL.get("occupation", "").lower().startswith("stud") or age < 21
child = bool(CL.get("child")) or age < 12
trader = any(k in CL.get("occupation", "").lower() for k in ("trad", "stock", "forex", "share market"))
yg = E.yogas(); ds = E.doshas()

# ================= Page 1: cover =================
pages.append(f'''<section class="page cover">
<img class="seal" src="file://{LOGO}D_seal_loshu_full_transparent.png">
<div class="ttl"><div class="big">{t("BHAGYA DARPAN","भाग्य दर्पण")}</div>
<div class="tag">{t("Your Astro-Numerology Life Blueprint 2027–2029","आपका ज्योतिष-अंकशास्त्र जीवन ब्लूप्रिंट 2027–2029")}</div></div>
<div class="client"><div class="orn">✦ ✦ ✦</div><div class="nm">{t("Prepared for " + CL["name"], CL["name_hi"] + " के लिए तैयार")}</div>
<div class="dt">{DOB_TXT} · {t(TIME_TXT, TIME_HI)} IST · {PLACE}</div></div>
<div class="contact"><div class="by">Dhruv Chaauhan</div><div class="ph">☎ 8487045673</div></div>
</section>'''); pn[0] += 1

# ================= Page 2: details + contents =================
mi, mp = nakshatra(c.lon_["Mo"]); li, lp = nakshatra(c.asc)
tot, root, comp = Engine.chaldean(name_use)
details = table([
 [t("Full name", "पूरा नाम"), NAME],
 [t("Birth", "जन्म"), f'{t(bd.strftime("%A"), ["सोमवार","मंगलवार","बुधवार","गुरुवार","शुक्रवार","शनिवार","रविवार"][bd.weekday()])}, {DOB_TXT}, {t(TIME_TXT, TIME_HI)} IST'],
 [t("Place", "स्थान"), f'{PLACE} ({CL["lat"]:.2f}° N, {CL["lon"]:.2f}° E)'],
 [t("Lagna (Ascendant)", "लग्न"), f'{S(c.lagna)} {dms(c.asc)} · {t(*NAKSHATRAS[li])}-{lp}'],
 [t("Moon sign · Nakshatra", "राशि · नक्षत्र"), f'{S(c.sign["Mo"])} · {t(*NAKSHATRAS[mi])}-{mp}'],
 [t("Sun sign (sidereal)", "सूर्य राशि"), f'{S(c.sign["Su"])} {dms(c.lon_["Su"])}'],
 [t("Current dasha", "वर्तमान दशा"), f'{P(md_now)} – {P(ad_now)} – {P(pd_now)}'],
 [t("Moolank · Bhagyank · Kua", "मूलांक · भाग्यांक · कुआ"), f"{moolank} · {bhagyank} · {kua}"],
 [t("Name number (Chaldean)", "नामांक (कैल्डियन)"), f"{name_use} = {tot}/{root} ({P(NUM_PLANET[root])})"],
 [t("Lucky · Neutral · Avoid", "शुभ · तटस्थ · अशुभ"), f'{", ".join(map(str,lucky))} · {", ".join(map(str,neutral))} · {", ".join(map(str,avoid)) or "–"}'],
] + ([[t("Occupation", "व्यवसाय"), t(CL["occupation"], CL.get("occupation_hi", CL["occupation"]))]] if CL.get("occupation") else []), cls="kv")
CONTENTS = [("3", ("Your life at a glance", "एक नज़र में आपका जीवन")), ("4–8", ("Vedic Astrology Master Report", "वैदिक ज्योतिष मास्टर रिपोर्ट")),
 ("9", ("Career & Education Blueprint" if student else "Career Success Blueprint", "करियर एवं शिक्षा ब्लूप्रिंट" if student else "करियर सफलता ब्लूप्रिंट")),
 ("10", ("Sports, Talent & Future Fields", "खेल, प्रतिभा एवं भविष्य के क्षेत्र") if child else ("Wealth & Debt-Free Plan", "धन एवं ऋण-मुक्ति योजना")), ("11", ("Health & Lifestyle Guide", "स्वास्थ्य एवं जीवनशैली")),
 ("12–14", ("Chaldean Numerology & Lo Shu Grid", "कैल्डियन अंकशास्त्र एवं लो-शू ग्रिड")), ("15–16", ("Gemstones, Rudraksha, Mantras & Pooja", "रत्न, रुद्राक्ष, मंत्र एवं पूजा")),
 ("17", ("Lal Kitab Remedies", "लाल किताब उपाय")), ("18", ("Vastu Guide", "वास्तु मार्गदर्शिका")), ("19", ("2027–2029 Life Roadmap", "2027–2029 जीवन रोडमैप")),
 ("20", ("Success Planner & Journal", "सफलता प्लानर एवं जर्नल")), ("21", ("Your Personal Upay Plan", "आपकी व्यक्तिगत उपाय योजना"))]
contents = table([[n, t(*c_)] for n, c_ in CONTENTS], head=[t("Page", "पृष्ठ"), t("Chapter", "अध्याय")])
how = t("<p>Every statement shows its reason from your chart or numbers. Calculations use Lahiri ayanamsa and are exact; interpretations are traditional guidance (BPHS, Phaladeepika, Saravali, Jataka Parijata, KP, Lal Kitab, Cheiro), not guarantees. <b>Green</b> = favourable, <b>amber</b> = mixed, <b>red</b> = take care.</p>",
        "<p>हर कथन आपकी कुंडली या अंकों के कारण के साथ है। गणना लाहिरी अयनांश से सटीक है; फलादेश पारंपरिक मार्गदर्शन है (बृहत् पाराशर, फलदीपिका, सारावली, जातक पारिजात, KP, लाल किताब, कीरो), गारंटी नहीं। <b>हरा</b> = शुभ, <b>पीला</b> = मिश्रित, <b>लाल</b> = सावधानी।</p>")
page(h1("Personal Details", "व्यक्तिगत विवरण", "Birth data entered once · used in every chapter", "एक बार दर्ज जन्म विवरण · हर अध्याय में प्रयोग")
     + f'<div class="grid2"><div>{details}{box(t("How to read your report","रिपोर्ट कैसे पढ़ें"), how)}</div><div>{contents}</div></div>')

# ================= Page 3: summary =================
PRI = ["mahapurusha", "lakshmi", "raja", "yogakaraka", "gajakesari", "dhana", "bhagya", "viparita", "parivartana", "saraswati", "kahala", "sankha", "parvata",
       "amala", "adhi", "neechabhanga", "digbala", "vargottama", "budhaditya", "chandramangala", "durudhara", "sunapha", "anapha", "ubhayachari", "vesi", "vasi"]
good = sorted([y for y in yg if y["tone"] == "G"], key=lambda y: PRI.index(y["key"]) if y["key"] in PRI else 99)
strengths, seenk = [], set()
for y in good:
    if y["key"] in seenk: continue
    seenk.add(y["key"]); strengths.append(f'<b>{t(y["en"], y["hi"])}:</b> {t(y["why_en"], y["why_hi"])}')
    if len(strengths) == 2: break
best = max(["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"], key=E.strength_note)
strengths.append(t(f"<b>Strongest planet {PNAME[best][0]}</b> ({E.strength_note(best)}/10) in the {H(c.house[best])} house – {HOUSE_SIG[c.house[best]][0]} is your natural strength.",
                   f"<b>सबसे बलवान ग्रह {PNAME[best][1]}</b> ({E.strength_note(best)}/10) {c.house[best]}वें भाव में – {HOUSE_SIG[c.house[best]][1]} आपकी स्वाभाविक शक्ति।"))
chal = [f'<b>{t(y["en"], y["hi"])}:</b> {t(y["why_en"], y["why_hi"])}' for y in yg + ds if y["tone"] == "R" and not (child and "Mangal" in y["en"])][:1]
weak = min(["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"], key=E.strength_note)
chal.append(t(f"<b>Weakest planet {PNAME[weak][0]}</b> ({E.strength_note(weak)}/10) in the {H(c.house[weak])} – support {HOUSE_SIG[c.house[weak]][0]} with its remedy.",
              f"<b>सबसे कमज़ोर ग्रह {PNAME[weak][1]}</b> ({E.strength_note(weak)}/10) {c.house[weak]}वें भाव में – {HOUSE_SIG[c.house[weak]][1]} हेतु उपाय करें।"))
mdq = E.period_quality(md_now, ad_now)
chal.append(t(f"<b>Running {PNAME[md_now][0]}–{PNAME[ad_now][0]} period:</b> {PNAME[ad_now][0]} sits in your {H(c.house[ad_now])} house; " + ("results need patience and remedy." if mdq[0] != "G" else "use it well – it is a supportive phase."),
              f"<b>चल रही {PNAME[md_now][1]}–{PNAME[ad_now][1]} दशा:</b> {PNAME[ad_now][1]} {c.house[ad_now]}वें भाव में; " + ("धैर्य व उपाय से फल।" if mdq[0] != "G" else "सहयोगी समय – इसका पूरा उपयोग करें।")))
if missing_nums:
    chal = chal[:2] + [t(f"<b>Missing numbers {', '.join(map(str, missing_nums))} in Lo Shu:</b> add them with the 21-day plan (page 14).",
                         f"<b>लो-शू में अनुपस्थित अंक {', '.join(map(str, missing_nums))}:</b> 21-दिवसीय योजना से पूर्ति करें (पृष्ठ 14)।")]
gems = E.gemstones(NOW)
rem3 = []
g0 = gems[0]
if child: rem3.append(t(f"<b>No gemstone at age {age}.</b> Classical texts give no rule for children; stones are reviewed at 12–14. Use mantra and colour of Lagna lord {PNAME[E.lord[1]][0]} instead (page 15).", f"<b>{age} वर्ष की आयु में कोई रत्न नहीं।</b> शास्त्रों में बच्चों हेतु रत्न नियम नहीं; 12–14 वर्ष पर समीक्षा। तब तक लग्नेश {PNAME[E.lord[1]][1]} का मंत्र व रंग (पृष्ठ 15)।"))
else: rem3.append(t(f"<b>{GEM[g0['p']][0]}</b> for Lagna lord {PNAME[g0['p']][0]} – " + ("passes the D1/D9 check (page 15)." if g0["ok"] else "not advised now; use its mantra instead (page 15)."),
              f"<b>{GEM[g0['p']][1]}</b> लग्नेश {PNAME[g0['p']][1]} हेतु – " + ("D1/D9 जाँच में उत्तीर्ण (पृष्ठ 15)।" if g0["ok"] else "अभी नहीं; इसके स्थान पर मंत्र (पृष्ठ 15)।")))
# the one mantra to do daily is the personal plan's mantra (page 21), so the report never gives two daily mantras
UP, U = plan_html(E, NOW, t, table, MY, D, CL.get("concern"), child)
u0, umantra, uname = UP["top"], UP["mantra"], UP["deity"]
rem3.append(t(f"<b>{uname[0]} mantra</b> {umantra} – " + ("11 times daily with a parent" if child else "108 times daily") + f" for 40 days, to support {PNAME[u0][0]}; {DAY[u0][0]}: donate {DONATE[u0][0]} (page 21).",
              f"<b>{uname[1]} मंत्र</b> {umantra} – 40 दिन " + ("माता-पिता के साथ रोज़ 11 बार" if child else "रोज़ 108 बार") + f", {PNAME[u0][1]} के सहारे हेतु; {DAY[u0][1]} को {DONATE[u0][1]} का दान (पृष्ठ 21)।"))
lk0 = lk_list(1)[0]
rem3.append(t(f"<b>Lal Kitab ({PNAME[lk0['p']][0]} in {lk0['h']}):</b> {lk0['upay'][0]} (page 17)", f"<b>लाल किताब ({PNAME[lk0['p']][1]} {lk0['h']}वें):</b> {lk0['upay'][1]} (पृष्ठ 17)"))
keyd = []
for f in FC:
    if f["start"] > NOW and len(keyd) < 2 and f["tone"] in "GR":
        keyd.append([TONE[f["tone"]], D(f["start"]), t(f'{PNAME[f["ad"]][0]}–{PNAME[f["pd"]][0]} period begins', f'{PNAME[f["ad"]][1]}–{PNAME[f["pd"]][1]} काल आरंभ')])
for d_, b, s_ in ING:
    if b == "Sa" and len(keyd) < 3:
        hm = rel(c.sign["Mo"], s_)
        keyd.append([G if hm in (3, 6, 11) else R if hm in (12, 1, 2, 4, 8) else A, D(d_), t(f"Saturn enters {SIGNS[s_-1][0]} – your {H(rel(c.lagna, s_))} house ({H(hm)} from Moon)", f"शनि {SIGNS[s_-1][1]} में – आपका {rel(c.lagna, s_)}वाँ भाव (चंद्र से {hm}वाँ)")])
        break
summ = (f'<div class="grid2">{box(t("Your top 3 strengths","आपकी 3 प्रमुख शक्तियाँ"), ul(strengths))}{box(t("Your top 3 challenges","आपकी 3 प्रमुख चुनौतियाँ"), ul(chal))}</div>'
        + box(t("3 most important remedies", "3 सबसे महत्वपूर्ण उपाय"), ul(rem3), "ind")
        + box(t("Next key dates", "अगली मुख्य तिथियाँ"), table(keyd))
        + f'<p class="note">{t("Personal Years", "व्यक्तिगत वर्ष")}: 2027 = {py(2027)}, 2028 = {py(2028)}, 2029 = {py(2029)}.</p>')
page(h1("Your Life at a Glance", "एक नज़र में आपका जीवन", f"One-page summary · {SIGNS[c.lagna-1][0]} Lagna · Moolank {moolank}", f"एक पृष्ठ सार · {SIGNS[c.lagna-1][1]} लग्न · मूलांक {moolank}") + summ)

# ================= Page 4: charts + master table =================
rows = [[t("Lagna", "लग्न"), S(c.lagna), dms(c.asc), "1", f"{t(*NAKSHATRAS[li])}-{lp}", "", S(VJ["D9"]["La"]), "–"]]
for p in PLANETS:
    ni, pp = nakshatra(c.lon_[p])
    rows.append([P(p), S(c.sign[p]), dms(c.lon_[p]), str(c.house[p]), f"{t(*NAKSHATRAS[ni])}-{pp}", "R" if c.retro[p] else "", S(VJ["D9"][p]), dig(p)])
mt = table(rows, head=[t("Planet", "ग्रह"), t("Sign", "राशि"), t("Degree", "अंश"), t("House", "भाव"), t("Nakshatra", "नक्षत्र"), "R", "D9", t("Dignity", "स्थिति")], cls="tight")
vg = [P(p) for p in PLANETS if VJ["D9"][p] == c.sign[p]]
page(h1("Vedic Astrology Master Report", "वैदिक ज्योतिष मास्टर रिपोर्ट", "Chapter 1 · Birth charts and planetary master table", "अध्याय 1 · जन्म कुंडली एवं ग्रह सारणी")
     + f'<div class="grid2">{chart_svg(*vchart("D1"), t("Lagna Chart (D1)","लग्न कुंडली (D1)"))}{chart_svg(*vchart("D9"), t("Navamsa (D9)","नवांश (D9)"))}</div>'
     + mt + f'<p class="note">{t("Vargottama (same sign in D1 and D9): ", "वर्गोत्तम (D1 व D9 में एक राशि): ")}{", ".join(vg) or "–"}. {t("Lagna degree is birth-time sensitive: 4 minutes moves it about 1°.", "लग्न अंश जन्म-समय पर निर्भर: 4 मिनट से लगभग 1° अंतर।")}</p>')

# ================= Page 5: vargas =================
STRONGS = {p: [EXALT[p]] + OWN[p] for p in PLANETS}
VN = ["D1", "D2", "D3", "D4", "D7", "D9", "D10", "D12"]
def vcell(k, v):
    s = VJ[v][k]; txt = S(s)
    return f"<b>{txt} ★</b>" if k != "La" and s in STRONGS.get(k, []) else txt
PL = [("La", t("Lagna", "लग्न"))] + [(p, P(p)) for p in PLANETS]
cmp_t = table([[nm] + [vcell(k, v) for v in VN] for k, nm in PL], head=[t("Planet", "ग्रह")] + VN, cls="cmp tight")
vt = [("D2", t("Hora", "होरा")), ("D3", t("Drekkana", "द्रेष्काण")), ("D4", t("Chaturthamsha", "चतुर्थांश")), ("D7", t("Saptamsha", "सप्तमांश")), ("D10", t("Dashamsha", "दशमांश")), ("D12", t("Dwadashamsha", "द्वादशांश"))]
vgrid = '<div class="grid3">' + "".join(chart_svg(*vchart(v), f"{n} ({v})") for v, n in vt) + '</div>'
page(h1("Divisional Charts (Vargas)", "वर्ग कुंडलियाँ", "Chapter 1 · D2, D3, D4, D7, D10, D12 and placement comparison", "अध्याय 1 · D2, D3, D4, D7, D10, D12 एवं ग्रह-स्थिति तुलना")
     + vgrid + cmp_t + f'<p class="note">{t("★ = own or exalted sign in that chart.", "★ = उस वर्ग में स्वराशि या उच्च।")}</p>')

# ================= Page 6: varga reading + yogas =================
VAR_TOPIC = {"D2": (2, ("Wealth", "धन")), "D3": (3, ("Courage, siblings", "पराक्रम, भाई-बहन")), "D4": (4, ("Home, property", "घर, संपत्ति")),
             "D7": (5, ("Children, creativity", "संतान, सृजन")), "D9": (7, ("Marriage, dharma", "विवाह, धर्म")), "D10": (10, ("Career", "करियर")), "D12": (9, ("Parents, lineage", "माता-पिता, वंश"))}
vrows = []
for v, (hh, (en, hi)) in VAR_TOPIC.items():
    if v == "D2":
        sun = [P(p) for p in PLANETS if VJ["D2"][p] == 5]; moon = [P(p) for p in PLANETS if VJ["D2"][p] == 4]
        txt = t(f"Sun hora (self-earned): {', '.join(sun) or '–'}. Moon hora (through people/family): {', '.join(moon) or '–'}.", f"सूर्य होरा (स्व-अर्जित): {', '.join(sun) or '–'}। चंद्र होरा (लोगों/परिवार से): {', '.join(moon) or '–'}।")
    else:
        L = VJ[v]["La"]; key_sign = (L + hh - 2) % 12 + 1; kl = SIGN_LORD[key_sign]
        klh = rel(L, VJ[v][kl]); occ = [P(p) for p in PLANETS if VJ[v][p] == key_sign]
        llh = rel(L, VJ[v][E.lord[1]])
        good_h = klh in KENDRA | TRIKONA | {11}
        txt = t(f"Lagna {SIGNS[L-1][0]}; {H(hh)} lord {PNAME[kl][0]} in its {H(klh)}" + (f"; {', '.join(occ)} in the {H(hh)}" if occ else "") + f"; your Lagna lord in its {H(llh)}. " + ("Supportive." if good_h else "Needs effort."),
                f"लग्न {SIGNS[L-1][1]}; {hh}वें के स्वामी {PNAME[kl][1]} {klh}वें में" + (f"; {hh}वें में {', '.join(occ)}" if occ else "") + f"; लग्नेश {llh}वें में। " + ("सहयोगी।" if good_h else "प्रयास आवश्यक।"))
    vrows.append([f"{v} · {t(en, hi)}", txt])
page(h1("Vargas, Yogas & Doshas", "वर्ग विश्लेषण, योग एवं दोष", "Chapter 1 · What each divisional chart shows, and which classical yogas are active", "अध्याय 1 · वर्ग कुंडली संकेत और सक्रिय योग")
     + table(vrows, head=[t("Chart", "वर्ग"), t("What it shows for you", "आपके लिए संकेत")], cls="tight") + '<div style="height:3mm"></div>' + yoga_table())

# ================= Page 7: dasha =================
mds = c.dashas(2, bd.year + 100)
mdt = table([[f'<b>{P(m)}{t(" (now)"," (वर्तमान)")}</b>' if m == md_now and s_ <= NOW < e_ else P(m), D(max(s_, bd)), D(e_)] for m, s_, e_, _ in mds if e_ > bd][:9],
            head=[t("Mahadasha", "महादशा"), t("From", "से"), t("To", "तक")], cls="tight")
def period_text(p):
    hs = sorted(E.owns[p]); h = c.house[p]
    topics = "; ".join(HOUSE_SIG[x][0] for x in hs + [h]) ; topics_hi = "; ".join(HOUSE_SIG[x][1] for x in hs + [h])
    fn = {"yogakaraka": ("a yogakaraka", "योगकारक"), "benefic": ("a benefic", "शुभ"), "neutral": ("neutral", "सम"), "mixed": ("mixed", "मिश्र"), "malefic": ("a functional malefic", "कारक-अशुभ")}[E.functional(p)]
    rules = t(f"rules the {', '.join(H(x) for x in hs)} and " if hs else "", f"{', '.join(str(x) for x in hs)} भाव का स्वामी होकर " if hs else "")
    return t(f"<p>{PNAME[p][0]} {rules}sits in the {H(h)} house in {SIGNS[c.sign[p]-1][0]} ({DIG[E.dignity(p)][0] if p not in ('Ra','Ke') else 'node'}); it is {fn[0]} for your Lagna. Its period activates: {topics}.</p>",
             f"<p>{PNAME[p][1]} {rules}{c.house[p]}वें भाव में {SIGNS[c.sign[p]-1][1]} राशि में है ({DIG[E.dignity(p)][1] if p not in ('Ra','Ke') else 'छाया ग्रह'}); आपके लग्न हेतु {fn[1]}। इसकी दशा सक्रिय करती है: {topics_hi}।</p>")
nxt = [a for a in mds if a[1] > NOW][0]
pdt = pd_table(NOW, dt.datetime(2030, 1, 1))
page(h1("Complete Dasha Timeline", "सम्पूर्ण दशा क्रम", "Chapter 1 · Vimshottari Mahadasha → Antardasha → Pratyantar, graded by rule", "अध्याय 1 · विंशोत्तरी महादशा → अंतर्दशा → प्रत्यंतर, नियम आधारित")
     + fit(f'<div class="grid2"><div>{mdt}'
     + box(t(f"{PNAME[md_now][0]} Mahadasha (now)", f"{PNAME[md_now][1]} महादशा (वर्तमान)"), period_text(md_now))
     + box(t(f"Next: {PNAME[nxt[0]][0]} Mahadasha from {D(nxt[1])}", f"अगली: {PNAME[nxt[0]][1]} महादशा {D(nxt[1])} से"), period_text(nxt[0]), "ind")
     + f'</div><div>{pdt}<p class="note">{t("Grade = sub-period lord judged from the antardasha lord and the Moon (BPHS, Raman) + Jupiter/Saturn transits and Ashtakavarga.", "ग्रेड = उप-दशा स्वामी की अंतर्दशा स्वामी व चंद्र से स्थिति (बृ.पा.हो., रमन) + गुरु/शनि गोचर व अष्टकवर्ग।")}</p></div></div>', pdt.count('<tr>'), 33))

# ================= Page 8: classical deep analysis =================
page(h1("Classical Deep Analysis", "शास्त्रीय गहन विश्लेषण", "Chapter 1 · House lords (BPHS) · KP event promise · Ashtakavarga strength", "अध्याय 1 · भावेश फल · KP घटना-वादा · अष्टकवर्ग बल")
     + '<div style="zoom:0.97">' + bhavesh_table()
     + '<div class="grid2"><div>' + box(t("KP: is the event promised?", "KP: क्या घटना का वादा है?"), kp_table())
     + '</div><div>' + box(t("Planet strength & role", "ग्रह बल एवं भूमिका"), strength_table() + sav_strip()
     + f'<p class="note">{t("SAV avg 28: 30+ strong, under 25 needs support.", "SAV औसत 28: 30+ बलवान, 25 से कम को सहारा।")}</p>') + '</div></div></div>')

# ================= Page 9: career / education =================
kp_res = {r["key"]: r for r in E.kp()[0]}
cps = list(dict.fromkeys([E.lord[10]] + c.planets_in_house(10) + [SIGN_LORD[VJ["D10"]["La"]]] + ([best] if best not in c.planets_in_house(10) else [])))
pills = "".join(f'<span class="pill">{t(*CAREER[p])}</span>' for p in cps[:4])
b10 = E.bhavesh()[9]
cpts = [t(f"10th house {SIGNS[c.house_sign(10)-1][0]}; lord {PNAME[E.lord[10]][0]} in the {H(c.house[E.lord[10]])} – {b10['en']}", f"दशम भाव {SIGNS[c.house_sign(10)-1][1]}; स्वामी {PNAME[E.lord[10]][1]} {c.house[E.lord[10]]}वें में – {b10['hi']}")]
for p in c.planets_in_house(10): cpts.append(t(f"{PNAME[p][0]} in the 10th: {CAREER[p][0].lower()} suit you.", f"दशम में {PNAME[p][1]}: {CAREER[p][1]} उपयुक्त।"))
cpts.append(t(f"D10 Lagna {SIGNS[VJ['D10']['La']-1][0]} (lord {PNAME[SIGN_LORD[VJ['D10']['La']]][0]}): {CAREER[SIGN_LORD[VJ['D10']['La']]][0].lower()}.", f"D10 लग्न {SIGNS[VJ['D10']['La']-1][1]} (स्वामी {PNAME[SIGN_LORD[VJ['D10']['La']]][1]}): {CAREER[SIGN_LORD[VJ['D10']['La']]][1]}।"))
jb = kp_res["career"]["tone"]; bz = kp_res["business"]["tone"]
verdict = t("Job and business both supported – start with a job, add your own work later." if jb == "G" and bz == "G" else "Job is better supported than business." if jb >= bz and jb != "R" else "Own business/independent work is better supported than a job." if bz == "G" else "Build skills first; career settles with effort.",
            "नौकरी व व्यवसाय दोनों का समर्थन – पहले नौकरी, बाद में अपना काम।" if jb == "G" and bz == "G" else "व्यवसाय से अधिक नौकरी का समर्थन।" if jb >= bz and jb != "R" else "नौकरी से अधिक स्वतंत्र कार्य/व्यवसाय का समर्थन।" if bz == "G" else "पहले कौशल; प्रयास से करियर स्थिर।")
cwin = [[domain_tone(f, "career"), f'{MY(max(f["start"], NOW))} – {MY(f["end"])}', f'{P(f["ad"])}–{P(f["pd"])}'] for f in FC if f["tone"] != "A"][:6]
edu = ""
if student:
    b4, b5 = E.bhavesh()[3], E.bhavesh()[4]
    st_me, st_ju = E.strength_note("Me"), E.strength_note("Ju")
    edu = box(t("Education", "शिक्षा"), ul([t(f"4th lord {PNAME[E.lord[4]][0]} in the {H(c.house[E.lord[4]])}: {b4['en']}", f"चतुर्थेश {PNAME[E.lord[4]][1]} {c.house[E.lord[4]]}वें में: {b4['hi']}"),
        t(f"5th lord {PNAME[E.lord[5]][0]} in the {H(c.house[E.lord[5]])}: {b5['en']}", f"पंचमेश {PNAME[E.lord[5]][1]} {c.house[E.lord[5]]}वें में: {b5['hi']}"),
        t(f"Mercury {st_me}/10 (logic, maths) · Jupiter {st_ju}/10 (understanding, higher study).", f"बुध {st_me}/10 (तर्क, गणित) · गुरु {st_ju}/10 (समझ, उच्च शिक्षा)।"),
        t("Study tip: hardest subject in the morning on " + DAY[E.lord[5]][0] + "s; Saraswati vandana before study; " + CRYSTAL[3][0] + " on the desk.",
          "अध्ययन सुझाव: कठिन विषय सुबह, " + DAY[E.lord[5]][1] + " विशेष; पढ़ाई से पहले सरस्वती वंदना; मेज़ पर " + CRYSTAL[3][1] + "।")]))
page(h1("Career & Education Blueprint" if LANG == "en" and student else "Career Success Blueprint" if LANG == "en" else "", "करियर एवं शिक्षा ब्लूप्रिंट" if student else "करियर सफलता ब्लूप्रिंट",
        f"Chapter 3 · 10th house {SIGNS[c.house_sign(10)-1][0]} · 10th lord {PNAME[E.lord[10]][0]} in {c.house[E.lord[10]]}", f"अध्याय 3 · दशम भाव {SIGNS[c.house_sign(10)-1][1]} · दशमेश {PNAME[E.lord[10]][1]} {c.house[E.lord[10]]}वें में")
     + '<div class="grid2"><div>' + box(t("What your chart says", "आपकी कुंडली क्या कहती है"), ul(cpts)) + box(t("Best-fit fields", "उपयुक्त क्षेत्र"), pills + f"<p style='margin-top:2mm'><b>{t('Job vs business', 'नौकरी बनाम व्यवसाय')}:</b> {verdict}</p>") + edu
     + '</div><div>' + table(cwin, head=["", t("Window", "अवधि"), t("Period", "दशा")], cls="tight")
     + box(t("Career remedies", "करियर उपाय"), ul([t(f"{DAY[E.lord[10]][0]}: {DEITY[E.lord[10]][0]}; donate {DONATE[E.lord[10]][0]} (10th lord).", f"{DAY[E.lord[10]][1]}: {DEITY[E.lord[10]][1]}; {DONATE[E.lord[10]][1]} दान (दशमेश)।"),
        t(f"{DAY[E.lord[1]][0]}: start important work; wear the colour of your Lagna lord {PNAME[E.lord[1]][0]}.", f"{DAY[E.lord[1]][1]}: महत्वपूर्ण कार्य आरंभ; लग्नेश {PNAME[E.lord[1]][1]} का रंग पहनें।"),
        t("Offer water to the rising Sun daily (career karaka).", "प्रतिदिन उगते सूर्य को अर्घ्य (कर्म कारक)।"),
        t(f"Switch words before work: {SWITCH['study' if student else 'career']}.", f"काम से पहले स्विच वर्ड्स: {SWITCH['study' if student else 'career']}।")]), "ind") + '</div></div>')

# ================= Page 10: wealth =================
b2, b11 = E.bhavesh()[1], E.bhavesh()[10]
dh = [f'{t(y["en"], y["hi"])} – {t(y["why_en"], y["why_hi"])}' for y in yg if y["key"] in ("dhana", "lakshmi", "viparita", "parivartana", "chandramangala")]
sunh = [P(p) for p in PLANETS if VJ["D2"][p] == 5]; moonh = [P(p) for p in PLANETS if VJ["D2"][p] == 4]
mwin = [[domain_tone(f, "money"), f'{MY(max(f["start"], NOW))} – {MY(f["end"])}', f'{P(f["ad"])}–{P(f["pd"])}'] for f in FC][:8]
debt = R if c.house[E.lord[6]] in (2, 11, 1) or c.planets_in_house(6) and any(p in ("Ra", "Ma", "Sa") for p in c.planets_in_house(6)) else A
if child: exec(open("/tmp/bd/child_pages.py").read())
if trader: exec(open("/tmp/bd/trade_block.py").read())
if not child: page(h1("Wealth & Debt-Free Master Plan", "धन एवं ऋण-मुक्ति मास्टर योजना", f"Chapter 4 · 2nd lord {PNAME[E.lord[2]][0]} in {c.house[E.lord[2]]} · 11th lord {PNAME[E.lord[11]][0]} in {c.house[E.lord[11]]}", f"अध्याय 4 · द्वितीयेश {PNAME[E.lord[2]][1]} {c.house[E.lord[2]]}वें · एकादशेश {PNAME[E.lord[11]][1]} {c.house[E.lord[11]]}वें")
     + '<div class="grid2"><div>' + box(t("Your money pattern", "आपका धन-स्वभाव"), ul([
        t(f"<b>Income (2nd lord {PNAME[E.lord[2]][0]}):</b> {b2['en']}", f"<b>आय (द्वितीयेश {PNAME[E.lord[2]][1]}):</b> {b2['hi']}"),
        t(f"<b>Gains (11th lord {PNAME[E.lord[11]][0]}):</b> {b11['en']}", f"<b>लाभ (एकादशेश {PNAME[E.lord[11]][1]}):</b> {b11['hi']}"),
        t(f"<b>D2 Hora:</b> self-earned through {', '.join(sunh) or '–'}; through people/family via {', '.join(moonh) or '–'}.", f"<b>D2 होरा:</b> स्व-अर्जित: {', '.join(sunh) or '–'}; लोगों/परिवार से: {', '.join(moonh) or '–'}।"),
        t(f"<b>KP wealth:</b> {['weak – save with discipline','partly promised – grows with effort','promised'][['R','A','G'].index(kp_res['wealth']['tone'])]}; property: {['weak','partly promised','promised'][['R','A','G'].index(kp_res['property']['tone'])]}.",
          f"<b>KP धन:</b> {['कमज़ोर – अनुशासन से बचत','आंशिक – प्रयास से वृद्धि','वादा है'][['R','A','G'].index(kp_res['wealth']['tone'])]}; संपत्ति: {['कमज़ोर','आंशिक','वादा है'][['R','A','G'].index(kp_res['property']['tone'])]}।")]))
     + (trade_box if trader else box(t("Wealth yogas in your chart", "आपकी कुंडली के धन योग"), ul(dh or [t("No classical Dhana yoga – wealth comes through steady saving and skill.", "कोई शास्त्रीय धन योग नहीं – नियमित बचत व कौशल से धन।")])))
     + '</div><div>' + (table(twin, head=["", t("Window", "अवधि"), t("Period", "दशा"), t("Trading stance", "ट्रेडिंग रुख")], cls="tight") if trader else table(mwin, head=["", t("Window", "अवधि"), t("Period", "दशा")], cls="tight"))
     + ("" if trader else box(t("Debt-free & saving plan", "ऋण-मुक्ति एवं बचत योजना"), "<ol>" + "".join(f"<li>{x}</li>" for x in [
        t("Save 10% of every income first, on Thursday or Friday.", "हर आय का 10% पहले बचाएँ, गुरुवार/शुक्रवार को।"),
        t("List loans with interest on the 1st of each month; clear the costliest first.", "हर माह 1 तारीख़ को ऋण सूची; सबसे महँगा पहले चुकाएँ।"),
        t("Make extra repayments on Tuesdays (Rin Mochan day).", "अतिरिक्त भुगतान मंगलवार को (ऋण मोचन दिवस)।"),
        t("No new EMI unless it earns income; avoid lending in red windows.", "नई EMI तभी जब आय बढ़ाए; लाल अवधि में उधार न दें।")]) + "</ol>"))
     + box(t("Wealth remedies", "धन उपाय"), ul([t("Kuber yantra in the North; keep North clean and green.", "उत्तर में कुबेर यंत्र; उत्तर दिशा साफ़ व हरी।"),
        t(f"{DAY[E.lord[11]][0]}: donate {DONATE[E.lord[11]][0]} (11th lord {PNAME[E.lord[11]][0]}).", f"{DAY[E.lord[11]][1]}: {DONATE[E.lord[11]][1]} दान (एकादशेश {PNAME[E.lord[11]][1]})।"),
        t("Lakshmi pooja on Purnima; Shri Suktam on Fridays.", "पूर्णिमा पर लक्ष्मी पूजा; शुक्रवार को श्री सूक्त।"),
        t(f"Switch words daily: {SWITCH['money']}.", f"प्रतिदिन स्विच वर्ड्स: {SWITCH['money']}।")]), "ind") + '</div></div>'
     + f'<p class="note">{(t("Astrology is not financial advice. Trading carries real risk of loss; follow your own risk rules and consult a SEBI-registered adviser.", "ज्योतिष वित्तीय सलाह नहीं है। ट्रेडिंग में वास्तविक हानि का जोखिम है; अपने जोखिम नियम मानें और SEBI-पंजीकृत सलाहकार से परामर्श लें।") if trader else t("Guidance only: for loans and investments consult a qualified financial adviser.", "केवल मार्गदर्शन: ऋण व निवेश हेतु योग्य वित्तीय सलाहकार से परामर्श लें।"))}</p>')

# ================= Page 11: health =================
hp = [t(f"{SIGNS[c.lagna-1][0]} Lagna: {SIGN_BODY[c.lagna][0]} – keep these strong.", f"{SIGNS[c.lagna-1][1]} लग्न: {SIGN_BODY[c.lagna][1]} – इन्हें मज़बूत रखें।"),
      t(f"6th house {SIGNS[c.house_sign(6)-1][0]}: {SIGN_BODY[c.house_sign(6)][0]}; 6th lord {PNAME[E.lord[6]][0]} in the {H(c.house[E.lord[6]])}.", f"षष्ठ भाव {SIGNS[c.house_sign(6)-1][1]}: {SIGN_BODY[c.house_sign(6)][1]}; षष्ठेश {PNAME[E.lord[6]][1]} {c.house[E.lord[6]]}वें में।")]
for p in [q for q in PLANETS if c.house[q] in (6, 8)][:2]:
    hp.append(t(f"{PNAME[p][0]} in the {H(c.house[p])}: watch {PLANET_BODY[p][0]}.", f"{PNAME[p][1]} {c.house[p]}वें में: {PLANET_BODY[p][1]} का ध्यान।"))
hp.append(t(f"Weakest planet {PNAME[weak][0]}: {PLANET_BODY[weak][0]}.", f"कमज़ोर ग्रह {PNAME[weak][1]}: {PLANET_BODY[weak][1]}।"))
hwin = [[domain_tone(f, "health"), f'{D(max(f["start"], NOW))} – {D(f["end"])}', f'{P(f["ad"])}–{P(f["pd"])}' + (t(" · Rahu on Moon", " · राहु चंद्र पर") if f["rahu_moon"] else "")] for f in FC if "dot r" in domain_tone(f, "health")][:5]
page(h1("Health & Lifestyle Guide", "स्वास्थ्य एवं जीवनशैली मार्गदर्शिका", f"Chapter 5 · {SIGNS[c.lagna-1][0]} Lagna · 6th lord {PNAME[E.lord[6]][0]}", f"अध्याय 5 · {SIGNS[c.lagna-1][1]} लग्न · षष्ठेश {PNAME[E.lord[6]][1]}")
     + '<div class="grid2"><div>' + box(t("Areas to protect", "सावधानी के क्षेत्र"), ul(hp))
     + box(t("Caution windows", "सावधानी अवधि"), table(hwin or [[G, "2027–2029", t("No red health window by rule – keep routine.", "नियम अनुसार कोई लाल अवधि नहीं – दिनचर्या बनाए रखें।")]], cls="tight"))
     + box(t("KP health recovery", "KP स्वास्थ्य लाभ"), f"<p>{t(['Slow recovery – act early on symptoms.','Average – keep check-ups regular.','Good recovery power.'][['R','A','G'].index(kp_res['health']['tone'])], ['धीमा सुधार – लक्षण पर तुरंत ध्यान।','सामान्य – नियमित जाँच।','अच्छी रोग-प्रतिरोधक शक्ति।'][['R','A','G'].index(kp_res['health']['tone'])])}</p>")
     + '</div><div>' + box(t("Daily routine (Dinacharya)", "दिनचर्या"), ul([
        t("9–11 hours of sleep; same bedtime daily, no screens 1 hour before.", "9–11 घंटे नींद; रोज़ एक ही समय, सोने से 1 घंटा पहले स्क्रीन नहीं।"),
        t("10-minute warm-up and 5-minute cool-down stretch with every practice; protect ankles and calves.", "हर अभ्यास में 10 मिनट वार्म-अप व 5 मिनट कूल-डाउन स्ट्रेच; टखने व पिंडलियों की सुरक्षा।"),
        t("Water every 20 minutes on court; fresh home food, fruit and milk; limit fried and packaged snacks.", "कोर्ट पर हर 20 मिनट पानी; ताज़ा घर का खाना, फल, दूध; तला व पैकेट वाला कम।"),
        t("5 minutes Bhramari and Surya Namaskar (3 rounds) in the morning for focus.", "एकाग्रता हेतु सुबह 5 मिनट भ्रामरी व 3 सूर्य नमस्कार।")]) if child else ul([
        t("Wake before 6 AM; 10 minutes Anulom-Vilom + Bhramari.", "सुबह 6 से पहले उठें; 10 मिनट अनुलोम-विलोम + भ्रामरी।"),
        t("30–40 minutes walk or sport; Surya Namaskar.", "30–40 मिनट चाल या खेल; सूर्य नमस्कार।"),
        t("Fixed meal times; light dinner before 8:30 PM.", "भोजन का निश्चित समय; रात 8:30 से पहले हल्का भोजन।"),
        t("Screens off 30 minutes before sleep; 7–8 hours of sleep.", "सोने से 30 मिनट पहले स्क्रीन बंद; 7–8 घंटे नींद।")]))
     + box(t("Supportive practices", "सहायक अभ्यास"), ul([t("Mahamrityunjaya mantra 11 times each morning.", "प्रतिदिन सुबह 11 बार महामृत्युंजय मंत्र।"),
        t(f"{DAY[weak][0]}: {DEITY[weak][0]} (weakest planet {PNAME[weak][0]}).", f"{DAY[weak][1]}: {DEITY[weak][1]} (कमज़ोर ग्रह {PNAME[weak][1]})।"),
        t(f"Switch words: {SWITCH['health']}.", f"स्विच वर्ड्स: {SWITCH['health']}।")]), "ind") + '</div></div>'
     + f'<p class="note">{t("Astrological guidance only – consult a doctor for any health concern.", "केवल ज्योतिषीय मार्गदर्शन – स्वास्थ्य समस्या में चिकित्सक से परामर्श लें।")}</p>')

# ================= Page 12: Chaldean name + mobile =================
def brk(word): return "+".join(str(CHALDEAN.get(ch, 0)) for ch in word.upper() if ch.isalpha())
def fr(a, b): return {"G": t("Friendly", "मित्र"), "A": t("Neutral", "तटस्थ"), "R": t("Unfriendly", "शत्रु")}[nfriend(a, b)]
cols = [(name_use, base)] + sugg
nrows = [[t("Spelling", "वर्तनी")] + [f"<b>{n}</b>" if i == 0 else n for i, (n, _) in enumerate(cols)],
         [t("Compound / root", "योग / मूल")] + [f"{s[0]}/{s[1]}" for _, s in cols],
         [t("Ruling planet", "स्वामी ग्रह")] + [P(NUM_PLANET[s[1]]) for _, s in cols],
         [t(f"With Moolank {moolank}", f"मूलांक {moolank} से")] + [fr(moolank, s[1]) for _, s in cols],
         [t("Cheiro meaning", "कीरो अर्थ")] + [t(s[2][0], s[2][1]) if s[2] else "–" for _, s in cols],
         [t("Score", "अंक")] + [str(s[3]) for _, s in cols]]
best_name = sugg[0][0] if sugg and sugg[0][1][3] - base[3] >= 3 else name_use
calc = " · ".join(f"<b>{w.upper()}</b> = {brk(w)} = {sum(CHALDEAN.get(ch,0) for ch in w.upper())}" for w in name_use.split())
mtone = "G" if mob_root in lucky else "R" if mob_root in avoid else "A"
page(h1("Chaldean Numerology & Name Correction", "कैल्डियन अंकशास्त्र एवं नाम सुधार", "Chapter 2 · Name calculation, current total and suggestions", "अध्याय 2 · नाम गणना, वर्तमान योग और सुझाव")
     + box(t("How your name is calculated", "आपके नाम की गणना"), f'<p>{t("Chaldean values", "कैल्डियन मान")}: A I J Q Y=1 · B K R=2 · C G L S=3 · D M T=4 · E H N X=5 · U V W=6 · O Z=7 · F P=8.<br>{calc} → <b>{base[0]} → {base[1]}</b>' + (f' ({t(base[2][0], base[2][1])})' if base[2] else "") + "</p>"
           + (f'<p class="note">{t("Full name", "पूरा नाम")} {CL["name"]} = {Engine.chaldean(CL["name"])[0]}/{Engine.chaldean(CL["name"])[1]}</p>' if CL["name"] != name_use else ""))
     + table(nrows, head=[t("Check", "जाँच"), t("In use", "प्रयोग में")] + [t(f"Option {i+1}", f"विकल्प {i+1}") for i in range(len(sugg))], cls="tight")
     + '<div class="grid2">' + box(t("Recommendation", "सुझाव"), t(f"<p>{'Keep' if best_name == name_use else 'Consider'} <b>{best_name}</b> for signature, social media and business use. Ruling number {name_score(best_name)[1]} ({PNAME[NUM_PLANET[name_score(best_name)[1]]][0]}) " + ("matches your Lagna lord." if NUM_PLANET[name_score(best_name)[1]] == E.lord[1] else "works well with your Moolank.") + " Official documents can stay as they are.</p>",
                                                       f"<p>हस्ताक्षर, सोशल मीडिया व व्यवसाय हेतु <b>{best_name}</b> {'रखें' if best_name == name_use else 'पर विचार करें'}। मूलांक {name_score(best_name)[1]} ({PNAME[NUM_PLANET[name_score(best_name)[1]]][1]}) " + ("आपके लग्नेश से मेल खाता है।" if NUM_PLANET[name_score(best_name)[1]] == E.lord[1] else "आपके मूलांक के अनुकूल है।") + " सरकारी दस्तावेज़ यथावत रह सकते हैं।</p>"))
     + (box(t("Mobile number", "मोबाइल नंबर"), t(f"<p>No personal number yet. When he gets one, choose a number whose digits add up to {', '.join(map(str, lucky))} and that has few zeros.</p>", f"<p>अभी कोई निजी नंबर नहीं। जब नंबर लें, तो ऐसा चुनें जिसके अंकों का योग {', '.join(map(str, lucky))} हो और शून्य कम हों।</p>")) if not mob else box(t(f"Mobile number check: {CL.get('mobile','')}", f"मोबाइल नंबर जाँच: {CL.get('mobile','')}"), f'<p>{TONE[mtone]} ' + t(f"Total {mob_total} → <b>{mob_root} ({PNAME[NUM_PLANET[mob_root]][0]})</b>: {['unfavourable','neutral','favourable'][['R','A','G'].index(mtone)]} for Moolank {moolank}. Zeros: {mob.count('0')}. Best totals for a new number: {', '.join(map(str, lucky))}.",
                                                                                                                   f"योग {mob_total} → <b>{mob_root} ({PNAME[NUM_PLANET[mob_root]][1]})</b>: मूलांक {moolank} हेतु {['प्रतिकूल','तटस्थ','अनुकूल'][['R','A','G'].index(mtone)]}। शून्य: {mob.count('0')}। नए नंबर हेतु श्रेष्ठ योग: {', '.join(map(str, lucky))}।") + "</p>", "ind") + '</div>')
     + box(t(f"Moolank {moolank} – {PNAME[NUM_PLANET[moolank]][0]} · Bhagyank {bhagyank} – {PNAME[NUM_PLANET[bhagyank]][0]}", f"मूलांक {moolank} – {PNAME[NUM_PLANET[moolank]][1]} · भाग्यांक {bhagyank} – {PNAME[NUM_PLANET[bhagyank]][1]}"),
           t(f"<p><b>Nature:</b> {NUM_TRAIT[moolank][0]}. <b>Life path:</b> {NUM_TRAIT[bhagyank][0]}. Lucky dates: {', '.join(str(d) for d in range(1,32) if red(d) in lucky)[:60]}. Power day: {DAY[NUM_PLANET[moolank]][0]}.</p>",
             f"<p><b>स्वभाव:</b> {NUM_TRAIT[moolank][1]}। <b>जीवन पथ:</b> {NUM_TRAIT[bhagyank][1]}। शुभ तिथियाँ: {', '.join(str(d) for d in range(1,32) if red(d) in lucky)[:60]}। शक्ति दिवस: {DAY[NUM_PLANET[moolank]][1]}।</p>")))

# ================= Page 13: Lo Shu =================
def cell(n): return f'<td>{str(n)*cnt[n]}</td>' if cnt[n] else '<td class="miss">–</td>'
grid = '<table class="loshu">' + "".join("<tr>" + "".join(cell(n) for n in row) + "</tr>" for row in LOSHU_POS) + '</table>'
present = table([[str(n), f"×{cnt[n]}", P(NUM_PLANET[n]), t(*NUM_GIFT[n]), t("Strong – avoid excess" if cnt[n] >= 3 else "Balanced" if cnt[n] == 1 else "Strong", "प्रबल – अति से बचें" if cnt[n] >= 3 else "संतुलित" if cnt[n] == 1 else "प्रबल")] for n in range(1, 10) if cnt[n]],
                head=[t("No.", "अंक"), t("Count", "संख्या"), t("Planet", "ग्रह"), t("Benefit you get", "आपको लाभ"), t("Level", "स्तर")], cls="tight")
lines = []
for en, hi, ds_, full, empty in PLANES:
    k = sum(1 for d in ds_ if cnt[d])
    lines.append([G if k == 3 else A if k else R, t(en, hi), f"{k}/3", t(*full) if k == 3 else t(*empty) if k == 0 else t("Partly active", "आंशिक सक्रिय")])
yrs = table([[str(y), str(py(y)), t(*PY_MEANING[py(y)])] for y in (2027, 2028, 2029)], head=[t("Year", "वर्ष"), t("Personal Year", "व्यक्तिगत वर्ष"), t("Theme", "विषय")], cls="tight")
page(h1("Lo Shu Grid – Your Numbers", "लो-शू ग्रिड – आपके अंक", f"Chapter 2 · DOB {bd.strftime('%d-%m-%Y')} · Moolank {moolank} · Bhagyank {bhagyank} · Kua {kua}", f"अध्याय 2 · जन्मतिथि {bd.strftime('%d-%m-%Y')} · मूलांक {moolank} · भाग्यांक {bhagyank} · कुआ {kua}")
     + f'<div class="grid2"><div>{grid}<p class="note" style="text-align:center">{t("DOB digits + Bhagyank. Missing: ", "जन्मतिथि अंक + भाग्यांक। अनुपस्थित: ")}{", ".join(map(str, missing_nums)) or "–"}</p>{yrs}</div><div>'
     + table(lines, head=["", t("Line", "रेखा"), t("Filled", "पूर्ण"), t("Meaning", "अर्थ")], cls="tight") + '</div></div>' + present)

# ================= Page 14: missing numbers + Kua =================
mrows = [[str(n), P(NUM_PLANET[n]), t(MISSING[n][0], MISSING[n][1]), t(MISSING[n][2], MISSING[n][3])] for n in missing_nums]
main_m = missing_nums[0] if missing_nums else None
kg, kb = KUA_DIR[kua]
kt = table([[f"<b>{t(d, DIR_HI[d])}</b>", t(*KUA_USE[i])] for i, d in enumerate(kg)], head=[t(f"Kua {kua}: good directions", f"कुआ {kua}: शुभ दिशाएँ"), t("Use", "प्रयोग")], cls="tight")
plan = box(t(f"21-day plan for missing {main_m}", f"अनुपस्थित {main_m} हेतु 21-दिवसीय योजना"), ul([
    t(f"Wear a {CRYSTAL[main_m][0]} bracelet on the left wrist.", f"बाएँ हाथ में {CRYSTAL[main_m][1]} ब्रेसलेट।"),
    t(f"Write {main_m} in green ink in its Lo Shu box on a card; keep it in your wallet and look at it each morning.", f"कार्ड पर लो-शू में {main_m} हरी स्याही से लिखें; पर्स में रखें, हर सुबह देखें।"),
    t(f"Remedy: {MISSING[main_m][2]}.", f"उपाय: {MISSING[main_m][3]}।"),
    t(f"Start important work on dates that reduce to {main_m}: {', '.join(str(d) for d in range(1,32) if red(d)==main_m)}.", f"महत्वपूर्ण कार्य {main_m} मूल वाली तिथियों पर: {', '.join(str(d) for d in range(1,32) if red(d)==main_m)}।")]), "ind") if main_m else ""
page(h1("Missing Numbers, Remedies & Kua Directions", "अनुपस्थित अंक, उपाय एवं कुआ दिशाएँ", "Chapter 2 · How to add missing numbers", "अध्याय 2 · अनुपस्थित अंकों की पूर्ति")
     + (table(mrows, head=[t("Missing", "अनुपस्थित"), t("Planet", "ग्रह"), t("Challenge", "चुनौती"), t("Remedy: colour · crystal · direction · mantra · habit", "उपाय: रंग · क्रिस्टल · दिशा · मंत्र · आदत")], cls="tight") if mrows else box(t("No missing numbers", "कोई अंक अनुपस्थित नहीं"), ""))
     + box(t("How to add missing numbers", "अनुपस्थित अंक कैसे जोड़ें"), ul([t("Mobile, vehicle, house numbers that contain the missing digits and total a lucky number.", "मोबाइल, वाहन, मकान नंबर जिनमें अनुपस्थित अंक हों और योग शुभ हो।"),
        t("Name spelling whose number equals a missing digit fills it permanently.", "अनुपस्थित अंक के बराबर नामांक उसे स्थायी रूप से भरता है।"),
        t("Crystal and colour of the missing number on its weekday; activate its direction at home.", "अनुपस्थित अंक का क्रिस्टल व रंग उसके वार को; घर में उसकी दिशा सक्रिय करें।")]))
     + '<div class="grid2">' + plan + '<div>' + kt + f'<p class="note">{t("Avoid for sleeping/working: ", "सोने/काम हेतु बचें: ")}{", ".join(t(d, DIR_HI[d]) for d in kb)}. {t("Kua assumes", "कुआ अनुमान")}: {t("male" if male else "female", "पुरुष" if male else "महिला")}.</p></div></div>')

# ================= Page 15: gemstones =================
grows = []
for g in gems:
    grows.append([(A if child else G) if g["ok"] else R, f'<b>{t(*GEM[g["p"]])}</b>', f'{P(g["p"])} – {t(*g["role"])}', (t("Suitable by chart, but not now (child) – review at 12–14", "कुंडली अनुसार उपयुक्त, पर अभी नहीं (बालक) – 12–14 वर्ष पर समीक्षा") if child else t(*METAL_FINGER[g["p"]])) if g["ok"] else t("Not advised now – use mantra", "अभी नहीं – मंत्र करें")])
avoid_p = [p for p in ("Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa") if E.functional(p) == "malefic" and p != E.lord[1] and p not in [g["p"] for g in gems]]
if avoid_p: grows.append([R, ", ".join(t(*GEM[p]) for p in avoid_p), t("Functional malefics: ", "कारक-अशुभ: ") + ", ".join(P(p) for p in avoid_p), t("Avoid – they strengthen difficult houses", "न पहनें – कठिन भावों को बल")])
rud = list(dict.fromkeys([E.lord[1], md_now, weak]))
page(h1("Gemstones, Rudraksha & Bracelets", "रत्न, रुद्राक्ष एवं ब्रेसलेट", "Chapter 8 · Lagna-lord stone + running-dasha stone, with D1 and D9 checks", "अध्याय 8 · लग्नेश रत्न + दशा रत्न, D1 व D9 जाँच सहित")
     + table(grows, head=["", t("Stone", "रत्न"), t("Planet & role", "ग्रह व भूमिका"), t("How to wear", "कैसे पहनें")], cls="tight") + gem_check_note()
     + (box(t("Why no gemstone for a child", "बालक हेतु रत्न क्यों नहीं"), ul([t("BPHS, Phaladeepika and other classical texts give gem rules for adults; none prescribes stones for young children.", "बृहत् पाराशर, फलदीपिका आदि में रत्न नियम वयस्कों हेतु हैं; छोटे बच्चों हेतु कोई विधान नहीं।"),
        t("A child's chart and dasha effects are still unfolding, and a strong stone cannot be monitored well at this age – common practice waits until 12–14.", "बालक की कुंडली के फल अभी विकसित हो रहे हैं और इस आयु में रत्न के प्रभाव की निगरानी कठिन है – परंपरा 12–14 वर्ष तक रुकने की है।"),
        t(f"Until then: Lagna-lord colour ({PNAME[E.lord[1]][0]}), mantra with a parent, Rudraksha and the remedies on pages 16–17 give the same support safely.", f"तब तक: लग्नेश ({PNAME[E.lord[1]][1]}) का रंग, माता-पिता के साथ मंत्र, रुद्राक्ष व पृष्ठ 16–17 के उपाय सुरक्षित सहयोग देते हैं।")])) if child else box(t("Wearing rules", "धारण नियम"), ul([t("3–7 day trial first; remove if sleep, mood or health worsens.", "पहले 3–7 दिन परीक्षण; नींद, मन या स्वास्थ्य बिगड़े तो उतार दें।"),
        t("Energise with the planet's mantra 108 times on its day in Shukla paksha, morning.", "शुक्ल पक्ष में ग्रह के वार सुबह 108 मंत्र जपकर धारण करें।"),
        t("Review the dasha stone at each antardasha change; remove when the Mahadasha ends.", "हर अंतर्दशा परिवर्तन पर दशा रत्न की समीक्षा; महादशा समाप्त होने पर उतारें।")])))
     + '<div class="grid2">' + box(t("Rudraksha", "रुद्राक्ष"), table([[f"{RUDRA[p]} {t('Mukhi','मुखी')}", P(p)] for p in rud], cls="tight") + (t("<p class='note'>For a child: one small bead (start with 4 Mukhi for study or the first one listed) on a red thread, put on on a Monday after a parent says ॐ नमः शिवाय 108 times. Take it off for matches and bathing; it can also stay in his study corner.</p>", "<p class='note'>बालक हेतु: एक छोटा दाना (पढ़ाई हेतु 4 मुखी या सूची का पहला) लाल धागे में, सोमवार को माता-पिता ॐ नमः शिवाय 108 बार जपकर पहनाएँ। मैच व स्नान के समय उतारें; चाहें तो पढ़ाई के स्थान पर रखें।</p>") if child else t("<p class='note'>Wear together in red thread or silver; start on Monday after ॐ नमः शिवाय 108 times.</p>", "<p class='note'>लाल धागे/चाँदी में; सोमवार को ॐ नमः शिवाय 108 बार जपकर धारण करें।</p>")))
     + box(t("Bracelets (missing numbers)", "ब्रेसलेट (अनुपस्थित अंक)"), table([[t(*CRYSTAL[n]), f"{n} · {P(NUM_PLANET[n])}"] for n in missing_nums[:4]] or [[t(*CRYSTAL[moolank]), f"{moolank}"]], cls="tight") + (t("<p class='note'>For a child: keep the crystal in his kit bag or study desk rather than on the wrist during play; cleanse weekly in sunlight.</p>", "<p class='note'>बालक हेतु: खेलते समय कलाई के बजाय क्रिस्टल किट बैग या पढ़ाई की मेज़ पर रखें; साप्ताहिक धूप में शुद्ध करें।</p>") if child else t("<p class='note'>Left wrist; cleanse weekly in sunlight.</p>", "<p class='note'>बाएँ हाथ में; साप्ताहिक धूप में शुद्ध करें।</p>"))) + '</div>')

# ================= Page 16: mantras & pooja =================
mp_ = list(dict.fromkeys([E.lord[1], md_now, ad_now, weak] + [y_p for y_p in []]))
mrows = [[P(p), f'<b>{NAAM[p]}</b>', MANTRA[p], (t(f"11 (child) · parent {JAPA[p]:,}", f"11 (बालक) · माता-पिता {JAPA[p]:,}") if child else f"108 · {JAPA[p]:,}"), t(*DAY[p]), t(*DONATE[p])] for p in mp_]
week = [[t(*DAY[p]), t(*DEITY[p])] for p in ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"]]
page(h1("Mantras, Daily Remedies & Pooja Calendar", "मंत्र, दैनिक उपाय एवं पूजा कैलेंडर", "Chapter 8 · For your Lagna lord, running dasha and weakest planet", "अध्याय 8 · लग्नेश, चल रही दशा और कमज़ोर ग्रह हेतु")
     + table(mrows, head=[t("Planet", "ग्रह"), t("Naam mantra (for everyone)", "नाम मंत्र (सबके लिए)"), t("Beej mantra (after guru diksha)", "बीज मंत्र (गुरु दीक्षा के बाद)"), t("Daily · full japa", "दैनिक · पूर्ण जप"), t("Day", "वार"), t("Donate", "दान")], cls="tight")
     + '<div class="grid2">' + box(t("Weekly pooja", "साप्ताहिक पूजा"), table(week, cls="tight"))
     + '<div>' + box(t("Daily", "दैनिक"), ul([t("Surya arghya at sunrise + Gayatri mantra 11 times.", "सूर्योदय पर अर्घ्य + 11 बार गायत्री मंत्र।"), t(f"{umantra} {11 if child else 108} times (your plan, page 21).", f"{umantra} {11 if child else 108} बार (आपकी योजना, पृष्ठ 21)।"),
        t("Light a ghee lamp in the North-East in the evening.", "संध्या को ईशान में घी का दीपक।")]))
     + box(t("Monthly & yearly", "मासिक एवं वार्षिक"), ul([t("Purnima: Satyanarayan katha or Lakshmi pooja.", "पूर्णिमा: सत्यनारायण कथा या लक्ष्मी पूजा।"), t("Amavasya: food for ancestors (pitru tarpan), feed crows.", "अमावस्या: पितृ तर्पण, कौवों को भोजन।"),
        t("Sankashti Chaturthi: Ganesha pooja.", "संकष्टी चतुर्थी: गणेश पूजा।"), t("Birthday: donate to 11 needy people; Navratri: Durga saptashati path.", "जन्मदिन: 11 ज़रूरतमंदों को दान; नवरात्रि: दुर्गा सप्तशती पाठ।")]), "ind") + '</div></div>')

# ================= Page 17: Lal Kitab =================
page(h1("Lal Kitab Remedies", "लाल किताब उपाय", "Chapter 6 · House-based upay, ranked by your running dasha and afflictions", "अध्याय 6 · भाव-आधारित उपाय, चल रही दशा व पीड़ा के क्रम में") + (f'<p class="note">{t("For a child, parents do these upay on his behalf or with him; adult-only upay are left out.", "बालक हेतु माता-पिता ये उपाय उसकी ओर से या उसके साथ करें; केवल वयस्कों वाले उपाय हटाए गए हैं।")}</p>' if child else "")
     + lk_table(6) + '<div class="grid2">' + box(t("Rules for Lal Kitab upay", "लाल किताब उपाय के नियम"), ul([t("Do one upay at a time, 40–43 days without a break.", "एक समय में एक उपाय, 40–43 दिन बिना रुके।"),
        t("Do upay in daylight, not at night.", "उपाय दिन में करें, रात में नहीं।"), t("Start with the first row, then go down the list.", "पहली पंक्ति से शुरू करें, फिर क्रम से।"), t("If a break happens, restart from day 1.", "बीच में रुकें तो पहले दिन से दोबारा।")]))
     + box(t("Daily discipline", "दैनिक अनुशासन"), ul([t("Keep home clean, especially the roof and North-East.", "घर, विशेषकर छत व ईशान, साफ़ रखें।"), t("Respect parents, elders and teachers.", "माता-पिता, बड़ों व गुरुओं का सम्मान।"), t("Charity within your means on Saturdays.", "शनिवार को सामर्थ्य अनुसार दान।")]), "ind") + '</div>'
     + f'<p class="note">{t("Lal Kitab is a traditional practice; it complements, and does not replace, medical, legal or financial advice.", "लाल किताब पारंपरिक पद्धति है; यह चिकित्सा, कानूनी या वित्तीय सलाह की पूरक है, विकल्प नहीं।")}</p>')

# ================= Page 18: Vastu =================
ZONE = {"N": ("Wealth, career – keep open, green", "धन, करियर – खुला, हरा"), "NE": ("Prayer, study – clean and light", "पूजा, अध्ययन – स्वच्छ, हल्का"), "E": ("Health, social – morning light", "स्वास्थ्य, सामाजिक – सुबह का प्रकाश"),
        "SE": ("Kitchen, fire – cash flow", "रसोई, अग्नि – धन प्रवाह"), "S": ("Fame, rest – heavy furniture", "यश, विश्राम – भारी फ़र्नीचर"), "SW": ("Master bedroom, stability", "मुख्य शयनकक्ष, स्थिरता"),
        "W": ("Gains, children – metal objects", "लाभ, संतान – धातु वस्तुएँ"), "NW": ("Support, travel – guest room", "सहयोग, यात्रा – अतिथि कक्ष")}
page(h1("Vastu Master Guide", "वास्तु मार्गदर्शिका", f"Chapter 7 · Kua {kua} directions + missing-number zones", f"अध्याय 7 · कुआ {kua} दिशाएँ + अनुपस्थित अंक क्षेत्र")
     + '<div class="grid2"><div>' + kt + table([[t(d, DIR_HI[d]), t(*ZONE[d])] for d in ZONE], head=[t("Zone", "दिशा"), t("Use", "उपयोग")], cls="tight") + '</div><div>'
     + box(t("Your personal Vastu actions", "आपके व्यक्तिगत वास्तु उपाय"), ul([t(f"Sleep with your head towards {kg[1]}; sit facing {kg[0]} while working or studying.", f"सिर {DIR_HI[kg[1]]} की ओर करके सोएँ; काम/पढ़ाई करते समय {DIR_HI[kg[0]]} की ओर मुख।"),
        t(f"Avoid sleeping with head towards {kb[3]} and {kb[2]}.", f"{DIR_HI[kb[3]]} व {DIR_HI[kb[2]]} की ओर सिर करके न सोएँ।")] +
        [t(f"Missing {n}: {MISSING[n][2].split(' · ')[2]} zone – activate with {MISSING[n][2].split(' · ')[1]}.", f"अनुपस्थित {n}: {MISSING[n][3].split(' · ')[2]} – {MISSING[n][3].split(' · ')[1]} से सक्रिय करें।") for n in missing_nums[:3]]))
     + box(t("Quick checks", "त्वरित जाँच"), ul([t("North-East free of toilets, clutter and heavy items.", "ईशान में शौचालय, कबाड़ व भारी वस्तु नहीं।"), t("Main door clean, well lit, with a nameplate.", "मुख्य द्वार साफ़, प्रकाशित, नामपट्ट सहित।"),
        t("No broken clocks, mirrors or stopped electronics.", "टूटी घड़ी, दर्पण या बंद उपकरण नहीं।"), t("Salt water mop once a week.", "सप्ताह में एक बार नमक-पानी से पोंछा।")]), "ind") + '</div></div>')

# ================= Page 19: roadmap =================
road = roadmap_table(dt.datetime(2027, 1, 1), dt.datetime(2030, 1, 1))
r_open, *r_rows = road.replace("</table>", "").split("<tr>")
# short dashas give up to 45 rows: a page holds 22, the rest go to page 19A
r_part = lambda a, b: r_open + "".join("<tr>" + x for x in [r_rows[0]] + r_rows[a:b]) + "</table>"
r_n = len(r_rows) - 1
r_h = lambda more: h1("2027–2029 Life Roadmap" + (" (continued)" if more else ""), "2027–2029 जीवन रोडमैप" + (" (जारी)" if more else ""),
        "Chapter 9 · Dasha promise + transit trigger, period by period", "अध्याय 9 · दशा का वादा + गोचर का संकेत, अवधि-दर-अवधि")
if r_n > 21:
    r_half = min(22, (r_n + 5) // 2)
    page(r_h(False) + r_part(1, r_half + 1) + f'<p class="note">{t("Continued on page 19A.", "पृष्ठ 19A पर जारी।")}</p>')
page(r_h(r_n > 21) + fit(r_part(r_half + 1 if r_n > 21 else 1, None)
     + '<div class="grid3">' + "".join(box(t(f"{y} · Personal Year {py(y)}", f"{y} · व्यक्तिगत वर्ष {py(y)}"), f"<p>{t(*PY_MEANING[py(y)])}</p>") for y in (2027, 2028, 2029)) + '</div>'
     + f'<p class="note">{G} {t("Favourable","शुभ")} &nbsp; {A} {t("Mixed","मिश्रित")} &nbsp; {R} {t("Take care","सावधानी")} · {t("Transits are sidereal (Lahiri).","गोचर निरयन (लाहिरी)।")}</p>',
     1 if r_n > 21 else r_n, 18), cont=r_n > 21)

# ================= Page 20: planner =================
days21 = "<tr>" + "".join(f"<td style='text-align:center;font-size:8pt;color:#a8812a'>{i}</td>" for i in range(1, 22)) + "</tr><tr>" + "<td></td>" * 21 + "</tr>"
page(h1("Success Planner & Manifestation Journal", "सफलता प्लानर एवं अभिव्यक्ति जर्नल", f"Chapter 10 · Personal Year 2027 = {py(2027)} · Moolank {moolank}", f"अध्याय 10 · व्यक्तिगत वर्ष 2027 = {py(2027)} · मूलांक {moolank}")
     + '<div class="grid2">' + box(t("My 3 goals for 2027", "2027 के मेरे 3 लक्ष्य"), '<div class="lines"><div></div><div></div><div></div></div>')
     + box(t(f"Affirmations for Moolank {moolank}", f"मूलांक {moolank} हेतु प्रतिज्ञान"), ul([t("I grow every day in wisdom, health and prosperity.", "मैं हर दिन ज्ञान, स्वास्थ्य और समृद्धि में बढ़ रहा/रही हूँ।"),
        t("I complete what I begin.", "मैं जो शुरू करता/करती हूँ, उसे पूरा करता/करती हूँ।"), t("Divine guidance opens the right doors for me.", "ईश्वरीय मार्गदर्शन मेरे लिए सही द्वार खोलता है।")]), "ind") + '</div>'
     + box(t("21-day sankalp tracker – tick each day", "21-दिवसीय संकल्प ट्रैकर – हर दिन ✓ करें"), f'<table class="tracker">{days21}</table>')
     + '<div class="grid2">' + box(t("Remedy tracker", "उपाय ट्रैकर"), table([[f"{umantra} × {11 if child else 108}", ""], [t("Surya arghya", "सूर्य अर्घ्य"), ""], [t("Lal Kitab upay (day __ / 43)", "लाल किताब उपाय (दिन __ / 43)"), ""], [t("Savings this month", "इस माह बचत"), ""]], cls="tracker"))
     + box(t("This week I am grateful for…", "इस सप्ताह मैं आभारी हूँ…"), '<div class="lines"><div></div><div></div><div></div></div>') + '</div>')

# ================= Page 21: personal upay plan (planet positions + present dasha/transit + concern) =================
page(h1("Your Personal Upay Plan", "आपकी व्यक्तिगत उपाय योजना", "Chosen from your planets, the running dasha, today's Saturn and your present concern", "आपके ग्रह, चल रही दशा, आज के शनि और अभी की चिंता के अनुसार")
     + '<div class="upay">' + box(t("Your situation now", "आपकी अभी की स्थिति"), U["now"] + f'<p>{U["why"]}</p>')
     + box(t("Your upay for the next 40 days", "अगले 40 दिन के आपके उपाय"), U["plan"])
     + box(t("40-day tracker – tick each day", "40 दिन का ट्रैकर – हर दिन ✓ करें"), U["grid"] + U["track"])
     + box(t("When the dasha changes, change the mantra", "दशा बदले तो मंत्र बदलें"), U["future"] + f'<p>{U["nxt"]}</p>')
     + f'<p class="note">{U["note"]}</p></div>')

# ================= Page 22: back cover =================
pages.append(f'''<section class="page back">
<div class="top"><img src="file://{LOGO}D_seal_loshu_full_transparent.png"></div>
<div class="bot"><h2>{t("Daily remedies & updates from Divine Aura","डिवाइन ऑरा से दैनिक उपाय और अपडेट")}</h2>
<div>{t("Scan to watch, follow and subscribe for daily remedies, rashifal and spiritual guidance.","दैनिक उपाय, राशिफल और आध्यात्मिक मार्गदर्शन के लिए स्कैन करें, फ़ॉलो व सब्सक्राइब करें।")}</div>
<div class="qrs"><div><img src="file:///tmp/bd/qr_yt.png"><b>YouTube</b><span>@divineaura.55</span></div>
<div><img src="file:///tmp/bd/qr_ig.png"><b>Instagram</b><span>@divine__aura23</span></div></div>
<p style="margin-top:6mm;font-size:10pt;color:#2a1a5e">astronumerologybydhruv · Dhruv Chaauhan · ☎ 8487045673</p>
<p class="note">{t("This report is traditional guidance based on Vedic astrology and numerology, not a guarantee. Free will and effort shape outcomes.","यह रिपोर्ट वैदिक ज्योतिष और अंकशास्त्र पर आधारित पारंपरिक मार्गदर्शन है, गारंटी नहीं। परिणाम आपके प्रयास और कर्म से बनते हैं।")}</p></div>
</section>'''); pn[0] += 1

html = f'<!doctype html><html lang="{LANG}"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{LANG}">{"".join(pages)}</body></html>'
out = f"/tmp/bd/out/{CL['slug']}_{LANG}.html"
open(out, "w").write(html)
print("pages", pn[0], out)

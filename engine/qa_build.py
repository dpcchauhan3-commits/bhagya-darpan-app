"""Prashna Uttar (client Q&A) builder.

    python3 qa_build.py questions/<file>.json en|hi

The questions file points at the client's one-time birth data (clients/<name>.json) and lists
the client's questions. Each answer combines: KP promise, house-lord and karaka strength,
Vimshottari dasha + Jupiter/Saturn transit timing, and numerology (Moolank, Bhagyank,
name number, personal year). An astrologer's own words can be added per question with
note_en / note_hi, or the auto summary replaced with answer_en / answer_hi.
"""
import sys, json, os, re, datetime as dt
sys.path.insert(0, "/tmp/bd")
from engine.astro import Chart, vargas, PLANETS, nakshatra
from engine.engine import Engine, rel
from engine.rules_data import *
from engine.knowledge import *
from engine.upay import NAAM, CONCERN, plan_html

QF = json.load(open(sys.argv[1])); LANG = sys.argv[2]
CL = json.load(open(os.path.join("/tmp/bd", QF["client"])))
LOGO = "/mnt/project-files/logo/final_seal_loshu/"
def t(en, hi): return en if LANG == "en" else hi

c = Chart(CL["name"], CL["date"], CL["time"], CL.get("tz", 5.5), CL["lat"], CL["lon"])
VJ = vargas(c); E = Engine(c, VJ)
NOW = dt.datetime.strptime(QF.get("date", dt.date.today().isoformat()), "%Y-%m-%d")
NAME = t(CL["name"], CL["name_hi"]); bd = c.local
MON_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
def MY(d): return d.strftime("%b %Y") if LANG == "en" else f"{MON_HI[d.month-1]} {d.year}"
def DT(d): return d.strftime("%d %b %Y") if LANG == "en" else f"{d.day:02d} {MON_HI[d.month-1]} {d.year}"
DOB_TXT = DT(bd)
def P(p): return t(*PNAME[p])
def S(s): return t(*SIGNS[s - 1])
def H(h): return t(f"{h}{'st' if h==1 else 'nd' if h==2 else 'rd' if h==3 else 'th'}", f"{h}वें")
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ---------------- numerology (same rules as the main report) ----------------
def red(n):
    while n > 9: n = sum(map(int, str(n)))
    return n
moolank = red(bd.day); bhagyank = red(sum(map(int, bd.strftime("%d%m%Y"))))
def py(year): return red(bd.day + bd.month + sum(map(int, str(year))))
def nfriend(a, b):
    pa, pb = NUM_PLANET[a], NUM_PLANET[b]
    if a == b or pb in FRIENDS.get(pa, []): return "G"
    if pb in ENEMIES.get(pa, []): return "R"
    return "A"
name_tot, name_root, name_comp = Engine.chaldean(CL.get("name_num", CL["name"]))[:3]
mob = CL.get("mobile", "").replace(" ", ""); mob_root = red(sum(map(int, mob))) if mob else 0

# ---------------- topics ----------------
# houses: main house first; kp: KP event key; karaka: natural significators; py: favourable personal years
TOPICS = {
    "marriage": dict(n=("Marriage & relationship", "विवाह व संबंध"), houses=[7, 2, 11], kp="marriage", karaka=["Ve", "Ju"], py=[2, 6, 9],
                     sw="love", kw="marri shaadi shadi wedding spouse husband wife partner relationship love rishta vivah विवाह शादी पति पत्नी रिश्ता प्रेम जीवनसाथी"),
    "career": dict(n=("Job & career", "नौकरी व करियर"), houses=[10, 6, 11], kp="career", karaka=["Sa", "Su"], py=[1, 8, 3],
                   sw="career", kw="job career naukri promotion service government govt transfer interview office boss salary नौकरी करियर पदोन्नति सरकारी तबादला वेतन"),
    "business": dict(n=("Business & partnership", "व्यवसाय व साझेदारी"), houses=[7, 10, 11], kp="business", karaka=["Me", "Ju"], py=[1, 5, 8],
                     sw="money", kw="business vyapar dhandha shop startup company firm partnership trade trading व्यापार व्यवसाय बिज़नेस बिजनेस दुकान धंधा साझेदारी ट्रेडिंग"),
    "wealth": dict(n=("Money, savings & debt", "धन, बचत व कर्ज़"), houses=[2, 11, 6], kp="wealth", karaka=["Ju", "Ve"], py=[8, 1, 6],
                   sw="money", kw="money wealth paisa dhan finance income loan debt karz invest saving rich profit loss धन पैसा कर्ज़ कर्ज ऋण आय बचत निवेश लाभ"),
    "property": dict(n=("House, land & vehicle", "मकान, ज़मीन व वाहन"), houses=[4, 11, 2], kp="property", karaka=["Ma", "Ve"], py=[4, 6, 8],
                     sw="money", kw="house home property land flat plot ghar makan vehicle car bungalow मकान घर ज़मीन जमीन संपत्ति प्लॉट वाहन गाड़ी"),
    "children": dict(n=("Children", "संतान"), houses=[5, 2, 11], kp="children", karaka=["Ju"], py=[2, 6, 3],
                     sw="health", kw="child children baby son daughter pregnan santan progeny संतान बच्चा बच्चे पुत्र पुत्री गर्भ"),
    "foreign": dict(n=("Foreign travel & settlement", "विदेश यात्रा व निवास"), houses=[12, 9, 3], kp="foreign", karaka=["Ra", "Mo"], py=[5, 9, 7],
                    sw="career", kw="foreign abroad videsh visa pr canada usa us uk australia dubai settle immigration विदेश वीज़ा वीजा बाहर"),
    "health": dict(n=("Health & recovery", "स्वास्थ्य व रोग-मुक्ति"), houses=[1, 6, 8], kp="health", karaka=["Su", "Mo"], py=[1, 7, 9],
                   sw="health", kw="health disease illness sick surgery recovery hospital swasthya bimari स्वास्थ्य रोग बीमारी ऑपरेशन इलाज"),
    "education": dict(n=("Education & exams", "शिक्षा व परीक्षा"), houses=[5, 4, 9], kp=None, karaka=["Me", "Ju"], py=[3, 7, 1],
                      sw="study", kw="study education exam padhai college admission degree result competitive neet jee upsc शिक्षा पढ़ाई परीक्षा एडमिशन डिग्री"),
    "legal": dict(n=("Court case & disputes", "कोर्ट केस व विवाद"), houses=[6, 11, 1], kp=None, karaka=["Ma", "Sa"], py=[1, 8, 9],
                  sw="career", kw="court case legal dispute litigation police enemy kesh mukadma कोर्ट केस मुकदमा मुक़दमा विवाद शत्रु"),
    "married_life": dict(n=("Married life & family harmony", "वैवाहिक जीवन व पारिवारिक सामंजस्य"), houses=[7, 2, 4], kp="marriage", karaka=["Ve", "Ju"], py=[2, 6, 9],
                         sw="love", kw="married life harmony in-laws inlaws sasural nature compatibility understanding happy marriage वैवाहिक जीवन ससुराल सामंजस्य स्वभाव"),
    "digital": dict(n=("YouTube & digital success", "यूट्यूब व डिजिटल सफलता"), houses=[3, 5, 11], kp=None, karaka=["Me", "Ra"], py=[3, 5, 1],
                    sw="career", kw="youtube digital online channel social instagram content creator video subscribers viral यूट्यूब डिजिटल ऑनलाइन चैनल वीडियो"),
    "debt": dict(n=("Debt freedom", "कर्ज़ से मुक्ति"), houses=[6, 11, 2], kp="wealth", karaka=["Ma", "Ju"], py=[8, 1, 9],
                 sw="money", kw="debt loan karz emi repay rin कर्ज़ कर्ज ऋण लोन ईएमआई"),
    "general": dict(n=("Life direction", "जीवन की दिशा"), houses=[1, 9, 10], kp=None, karaka=[], py=[1, 3, 9],
                    sw="career", kw=""),
}
SWITCH = dict(SWITCH, love="TOGETHER – CHARM – ADJUST – DIVINE – LOVE")
def detect(q):
    ql = q.lower(); best, hits = "general", 0
    for k, d in TOPICS.items():
        n = sum(1 for w in d["kw"].split() if w in ql)
        if n > hits: best, hits = k, n
    return best

KP_RES, _ = E.kp(); KP = {r["key"]: r for r in KP_RES}
BH = {r["h"]: r for r in E.bhavesh()}
MAXY = max([QF.get("years", 3)] + [q.get("years", 0) for q in QF["questions"]])
FC_ALL = E.forecast_pd(NOW, NOW + dt.timedelta(days=int(MAXY * 365.25)))
MD0, AD0, PD0 = c.running(NOW)

def occupants(h): return [p for p in PLANETS if c.house[p] == h]
def pstrength(p):
    if p in ("Ra", "Ke"): return 5
    return E.strength_note(p)

def extras(key):
    """Topic-specific classical checks shown as extra astrology lines."""
    out = []
    if key == "marriage":
        l5, l7 = E.lord[5], E.lord[7]
        a57 = E.associated(l5, l7) or (l5 == l7 and "same lord")
        avm = E.associated("Ve", "Ma")
        if a57: out.append(("G", t(f"5th lord {P(l5)} and 7th lord {P(l7)} are linked ({a57}) – a love or self-chosen marriage is indicated.",
                                   f"5वें भाव का स्वामी {P(l5)} और 7वें का स्वामी {P(l7)} जुड़े हैं – प्रेम / स्वयं चुना विवाह संकेतित।")))
        elif avm: out.append(("A", t("Venus and Mars are linked – strong attraction; the match may start as a liking, finalised with family consent.",
                                     "शुक्र और मंगल जुड़े हैं – प्रबल आकर्षण; पसंद से शुरुआत, परिवार की सहमति से विवाह।")))
        else: out.append(("A", t("No 5th–7th lord link – an arranged or family-introduced marriage is more likely.",
                                 "5वें–7वें स्वामी का संबंध नहीं – अरेंज्ड / परिवार द्वारा परिचित विवाह की संभावना अधिक।")))
    if key in ("career", "business", "general"):
        l10 = E.lord[10]
        pool = [l10] + occupants(10) + [p for p in ("Su", "Sa", "Me", "Ju", "Ve", "Ma") if c.house[p] in KENDRA]
        top = []
        for p in sorted(dict.fromkeys(pool), key=lambda p: (p != l10, -pstrength(p))):
            if p not in top: top.append(p)
        top = top[:2]
        out.append(("G", t("Best-suited fields: " + "; ".join(f"{CAREER[p][0]} ({P(p)})" for p in top) + ".",
                           "उपयुक्त क्षेत्र: " + "; ".join(f"{CAREER[p][1]} ({P(p)})" for p in top) + "।")))
    if key == "married_life":
        md = {d.get("key"): d for d in E.doshas()}.get("mangal")
        if md: out.append((md["tone"], t(md["en"] + ("." if md["tone"] == "G" else " – match / remedy needed."), md["hi"] + "।")))
        d9 = VJ["D9"]; vh = rel(d9["La"], d9["Ve"]); l7 = SIGN_LORD[(d9["La"] + 5) % 12 + 1]
        occ7 = [p for p in PLANETS if rel(d9["La"], d9[p]) == 7]
        vt = "G" if vh in KENDRA | TRIKONA | {11} else "R" if vh in (6, 8, 12) else "A"
        out.append((vt, t(f"Navamsa (D9, the marriage chart): Venus in the {H(vh)} house" + (" – strong bond." if vt == "G" else " – love needs care and patience; avoid ego clashes." if vt == "R" else "."),
                          f"नवांश (D9, विवाह कुंडली): शुक्र {H(vh)} भाव में" + (" – मज़बूत बंधन।" if vt == "G" else " – प्रेम में धैर्य व देखभाल चाहिए; अहं टकराव से बचें।" if vt == "R" else "।"))))
        if occ7:
            ben = [p for p in occ7 if p in ("Ju", "Ve", "Me", "Mo")]
            out.append(("G" if ben and len(ben) == len(occ7) else "A", t(f"D9 7th house holds {', '.join(P(p) for p in occ7)}" + (" – a caring, supportive spouse." if ben else "."),
                                                                         f"D9 के 7वें भाव में {', '.join(P(p) for p in occ7)}" + (" – स्नेही, सहयोगी जीवनसाथी।" if ben else "।"))))
        l2 = E.lord[2]; l2t = "G" if c.house[l2] in KENDRA | TRIKONA | {2, 11} else "A"
        out.append((l2t, t(f"2nd lord {P(l2)} (family, in-laws harmony) in the {H(c.house[l2])} house" + (" – good bonding with the new family." if l2t == "G" else " – give time to build bonds with the new family."),
                           f"द्वितीयेश {P(l2)} (परिवार, ससुराल) {H(c.house[l2])} भाव में" + (" – नए परिवार से अच्छा तालमेल।" if l2t == "G" else " – नए परिवार से संबंध बनने में समय दें।"))))
    if key == "digital":
        l3, l5 = E.lord[3], E.lord[5]
        for h, l in ((3, l3), (5, l5)):
            tn = "G" if pstrength(l) >= 6 else "R" if pstrength(l) < 3.5 else "A"
            out.append((tn, t(f"{H(h)} lord {P(l)} ({'media, voice, communication' if h == 3 else 'creativity, ideas, mantra'}) is in your {H(c.house[l])} house, strength {pstrength(l):.1f}/10.",
                              f"{H(h)} भाव का स्वामी {P(l)} ({'मीडिया, वाणी, संवाद' if h == 3 else 'रचनात्मकता, विचार, मंत्र'}) आपके {H(c.house[l])} भाव में, बल {pstrength(l):.1f}/10।")))
        rh = c.house["Ra"]
        out.append(("G" if rh in (3, 6, 10, 11) else "A", t(f"Rahu (internet, mass reach) in the {H(rh)} house" + (" – strong for digital growth, especially in its dasha." if rh in (3, 6, 10, 11) else "."),
                                                           f"राहु (इंटरनेट, जन-पहुँच) {H(rh)} भाव में" + (" – डिजिटल विकास के लिए बलवान, विशेषकर इसकी दशा में।" if rh in (3, 6, 10, 11) else "।"))))
    if key == "debt":
        l6 = E.lord[6]; h6 = c.house[l6]
        tn = "G" if h6 in (6, 8, 12) else "R" if h6 in KENDRA | TRIKONA else "A"
        out.append((tn, t(f"6th lord {P(l6)} (loans) in the {H(h6)} house" + (" – Viparita style: debts get cleared over time." if tn == "G" else " – loans come easily, so control new borrowing." if tn == "R" else "."),
                          f"षष्ठेश {P(l6)} (ऋण) {H(h6)} भाव में" + (" – विपरीत योग जैसा: समय के साथ कर्ज़ उतरता है।" if tn == "G" else " – कर्ज़ आसानी से मिलता है, नया उधार नियंत्रित रखें।" if tn == "R" else "।"))))
    if key == "foreign":
        l12 = E.lord[12]; hits = []
        if c.house["Ra"] in (1, 7, 9, 12): hits.append(t(f"Rahu in {H(c.house['Ra'])}", f"राहु {H(c.house['Ra'])} भाव में"))
        if c.house[l12] in (1, 9, 12) or E.associated(l12, E.lord[9]): hits.append(t(f"12th lord {P(l12)} linked to self/fortune", f"12वें भाव का स्वामी {P(l12)} लग्न/भाग्य से जुड़ा"))
        if c.house["Mo"] in (9, 12): hits.append(t(f"Moon in {H(c.house['Mo'])}", f"चंद्र {H(c.house['Mo'])} भाव में"))
        out.append(("G" if len(hits) >= 2 else "A" if hits else "R",
                    t("Foreign yoga: " + (", ".join(hits) if hits else "no classic foreign combination – travel more than settlement") + ".",
                      "विदेश योग: " + (", ".join(hits) if hits else "स्पष्ट विदेश योग नहीं – निवास से अधिक यात्रा") + "।")))
    return out

def analyse(key, years=None, nwin=2):
    T = TOPICS[key]
    end = NOW + dt.timedelta(days=int((years or QF.get("years", 3)) * 365.25))
    FC = [r for r in FC_ALL if r["start"] < end]; hs = T["houses"]; main = hs[0]
    kar = T["karaka"] or [E.lord[1]]
    score = 0; astro = []
    # 1. KP promise
    if T["kp"]:
        k = KP[T["kp"]]; score += {"G": 2, "A": 0.5, "R": -1.5}[k["tone"]]
        good = ", ".join(H(h) for h in k["good"])
        cu = k["cusp"]
        if not good:
            gl = ", ".join(H(h) for h in dict(((e[0], e[3]) for e in KP_EVENTS))[T["kp"]])
            good = t(f"none of {gl}", f"{gl} में से कोई नहीं")
        astro.append((k["tone"], t(f"KP: the {H(cu)} cusp sub-lord {P(k['csl'])} connects to houses {good} – "
                                   + {"G": "the event is clearly promised.", "A": "promised, but with some delay or effort.", "R": "weak promise; remedies and patience needed."}[k["tone"]],
                                   f"केपी: {H(cu)} भाव का उप-स्वामी {P(k['csl'])} भाव {good} से जुड़ा है – "
                                   + {"G": "घटना स्पष्ट रूप से संभव है।", "A": "संभव है, पर देरी या प्रयास के साथ।", "R": "संकेत कमज़ोर; उपाय व धैर्य आवश्यक।"}[k["tone"]])))
    # 2. main house lord
    b = BH[main]; lord = b["lord"]
    score += {"G": 1, "A": 0, "R": -1}[b["tone"]]
    astro.append((b["tone"], t(f"{H(main)} house ({HOUSE_SIG[main][0]}) is ruled by {P(lord)}, placed in your {H(b['placed'])} house in {DIG_[b['dignity']][0]}. {b['en']}",
                               f"{H(main)} भाव ({HOUSE_SIG[main][1]}) का स्वामी {P(lord)} आपके {H(b['placed'])} भाव में {DIG_[b['dignity']][1]} में है। {b['hi']}")))
    # 3. occupants and aspects of the main house
    occ = occupants(main); asp = [p for p in E.aspected_by(main) if p not in occ]
    ben = [p for p in occ + asp if p in ("Ju", "Ve", "Me", "Mo") or E.functional(p) in ("benefic", "yogakaraka")]
    mal = [p for p in occ + asp if p in ("Sa", "Ma", "Ra", "Ke") and E.functional(p) not in ("benefic", "yogakaraka")]
    if ben or mal:
        tone = "G" if ben and not mal else "R" if mal and not ben else "A"
        score += {"G": 0.75, "A": 0, "R": -0.75}[tone]
        parts_en, parts_hi = [], []
        if ben: parts_en.append(f"supported by {', '.join(P(p) for p in ben)}"); parts_hi.append(f"{', '.join(P(p) for p in ben)} का सहयोग")
        if mal: parts_en.append(f"pressured by {', '.join(P(p) for p in mal)}"); parts_hi.append(f"{', '.join(P(p) for p in mal)} का दबाव")
        astro.append((tone, t(f"The {H(main)} house is {' and '.join(parts_en)} (placement / aspect).", f"{H(main)} भाव पर {' और '.join(parts_hi)} है (स्थिति / दृष्टि)।")))
    # 4. karaka
    kp_ = max(kar, key=pstrength) if key in ("general",) else kar[0]
    ks = pstrength(kp_)
    ktone = "G" if ks >= 6 else "R" if ks < 3.5 else "A"
    score += {"G": 0.75, "A": 0, "R": -0.75}[ktone]
    dg = DIG_[E.dignity(kp_)] if kp_ not in ("Ra", "Ke") else ("node", "छाया ग्रह")
    astro.append((ktone, t(f"Karaka {P(kp_)} (natural significator) is in your {H(c.house[kp_])} house, {dg[0]}, strength {ks:.1f}/10.",
                           f"कारक {P(kp_)} आपके {H(c.house[kp_])} भाव में, {dg[1]}, बल {ks:.1f}/10।")))
    astro += extras(key)
    verdict = "G" if score >= 2 else "A" if score >= 0 else "R"

    # 5. timing: dasha lords that signify the topic + transit support
    sig = {E.lord[h] for h in hs} | {p for h in hs for p in occupants(h)} | set(kar)
    if T["kp"]: sig.add(KP[T["kp"]]["csl"])
    cand = []
    min_age = {"marriage": 21, "children": 22}.get(key)  # practical floor: no event windows before this age
    for r in FC:
        if min_age and (r["end"] - bd).days / 365.25 < min_age: continue
        n = (r["md"] in sig) + (r["ad"] in sig) * 1.5 + (r["pd"] in sig)
        dbl = main in r["double"]
        if (r["ad"] in sig or r["pd"] in sig) and (r["md"] in sig or r["ad"] in sig or dbl) and r["tone"] != "R":
            cand.append(dict(r, sc=n + {"G": 1.5, "A": 0}[r["tone"]] + (1 if dbl else 0) + (0.5 if r["ju_good"] else 0), dbl=dbl))
    # merge touching periods into windows
    wins = []
    for r in cand:
        if wins and (r["start"] - wins[-1]["end"]).days <= 20:
            w = wins[-1]; w["end"] = r["end"]; w["sc"] = max(w["sc"], r["sc"]); w["rows"].append(r)
        else:
            wins.append(dict(start=max(r["start"], NOW), end=r["end"], sc=r["sc"], rows=[r]))
    for w in wins:
        w["sc"] += min(len(w["rows"]), 4) * 0.25
        best = max(w["rows"], key=lambda x: x["sc"]); w["best"] = best
    if any((w["end"] - w["start"]).days >= 25 for w in wins):
        wins = [w for w in wins if (w["end"] - w["start"]).days >= 25]  # drop blink-length windows
    top = sorted(sorted(wins, key=lambda w: -w["sc"])[:nwin], key=lambda w: w["start"])
    caution = [r for r in FC if r["tone"] == "R" and r["start"] < NOW + dt.timedelta(days=550) and (r["ad"] in sig or r["pd"] in sig)]

    # year-by-year outlook for this topic
    outlook = []
    for y in range(NOW.year + (NOW.month == 12), end.year + (end.month > 6)):
        ys, ye = max(dt.datetime(y, 1, 1), NOW), dt.datetime(y + 1, 1, 1)
        span = (ye - ys).days or 1
        rs = [r for r in FC_ALL if r["start"] < ye and r["end"] > ys]
        if not rs: continue
        ov = lambda r: (min(r["end"], ye) - max(r["start"], ys)).days
        good = sum(ov(r) for r in cand if r["start"] < ye and r["end"] > ys) / span
        bad = sum(ov(r) for r in rs if r["tone"] == "R" and (r["ad"] in sig or r["pd"] in sig)) / span
        ju = sum(ov(r) for r in rs if r["ju_good"]) / span > 0.5
        pyy = py(y); pyfit = pyy in T["py"]
        sc = good * 2 + (0.5 if ju else 0) + (0.5 if pyfit else 0) - bad
        tone = "G" if sc >= 1.2 else "R" if sc < 0.3 else "A"
        if tone == "R" and any(w["start"] < ye and w["end"] > ys for w in top): tone = "A"  # a best window falls in this year
        ads = list(dict.fromkeys(f"{P(r['md'])}–{P(r['ad'])}" for r in rs))
        outlook.append(dict(y=y, tone=tone, dasha=", ".join(ads), ju=ju, py=pyy, pyfit=pyfit))
    # 6. numerology
    kn = PLANET_NUM[kp_] if kp_ in PLANET_NUM else None
    num = []
    fy = [y for y in range(NOW.year + (NOW.month == 12), end.year + 1) if py(y) in T["py"]]
    pyn = py(NOW.year if NOW.month < 12 else NOW.year + 1)
    yr = NOW.year if NOW.month < 12 else NOW.year + 1
    num.append(("G" if pyn in T["py"] else "A",
                t(f"Personal Year {yr} = {pyn} ({PY_MEANING[pyn][0].lower()})" + (" – supports this matter." if pyn in T["py"] else " – build the ground; results come in a favourable year."),
                  f"व्यक्तिगत वर्ष {yr} = {pyn} ({PY_MEANING[pyn][1]})" + (" – इस विषय के लिए अनुकूल।" if pyn in T["py"] else " – आधार बनाएँ; फल अनुकूल वर्ष में।"))))
    if fy:
        num.append(("G", t(f"Favourable personal years for this: {', '.join(f'{y} ({py(y)})' for y in fy)}.",
                           f"इस विषय हेतु अनुकूल व्यक्तिगत वर्ष: {', '.join(f'{y} ({py(y)})' for y in fy)}।")))
    if kn:
        rel_m = nfriend(moolank, kn); rel_b = nfriend(bhagyank, kn)
        tn = "G" if "G" in (rel_m, rel_b) and "R" not in (rel_m, rel_b) else "R" if rel_m == rel_b == "R" else "A"
        if kp_ == E.lord[1] and tn == "R": tn = "A"  # number of the Lagna lord is never fully against the native
        word = {"G": ("friendly", "मित्र"), "A": ("neutral", "सम"), "R": ("unfriendly", "शत्रु")}
        if moolank == bhagyank:
            num.append((tn, t(f"Moolank and Bhagyank {moolank} are {word[rel_m][0]} to number {kn} ({P(kp_)}), the number of this matter.",
                              f"मूलांक व भाग्यांक {moolank} अंक {kn} ({P(kp_)}) से {word[rel_m][1]} हैं, जो इस विषय का अंक है।")))
        else:
            num.append((tn, t(f"Moolank {moolank} is {word[rel_m][0]} and Bhagyank {bhagyank} is {word[rel_b][0]} to number {kn} ({P(kp_)}), the number of this matter.",
                              f"मूलांक {moolank} {word[rel_m][1]} और भाग्यांक {bhagyank} {word[rel_b][1]} है अंक {kn} ({P(kp_)}) से, जो इस विषय का अंक है।")))
    nm = nfriend(moolank, name_root)
    if NUM_PLANET[name_root] == E.lord[1]:
        num.append(("G", t(f"Name number {name_tot}/{name_root} belongs to {P(E.lord[1])}, your Lagna lord – your name and chart pull in the same direction.",
                           f"नामांक {name_tot}/{name_root} आपके लग्नेश {P(E.lord[1])} का है – नाम और कुंडली एक ही दिशा में काम करते हैं।")))
        nm = None
    if nm:
        num.append(({"G": "G", "A": "A", "R": "R"}[nm], t(f"Name number {name_tot}/{name_root} is " + {"G": "in harmony with your Moolank – your name supports you.", "A": "neutral to your Moolank.", "R": "in conflict with your Moolank – a spelling correction will help."}[nm],
                                                      f"नामांक {name_tot}/{name_root} " + {"G": "मूलांक से सामंजस्य में है – नाम सहायक है।", "A": "मूलांक से सम है।", "R": "मूलांक से विरोध में है – वर्तनी सुधार लाभ देगा।"}[nm])))
    if key in ("business", "wealth", "debt") and mob_root:
        mn = nfriend(moolank, mob_root)
        num.append((mn, t(f"Mobile number total {mob_root}: " + {"G": "supports money flow.", "A": "neutral.", "R": "not friendly to your Moolank – consider a number totalling " + "/".join(str(x) for x in sorted({moolank, bhagyank})) + "."}[mn],
                          f"मोबाइल अंक योग {mob_root}: " + {"G": "धन प्रवाह में सहायक।", "A": "सम।", "R": "मूलांक से मेल नहीं – " + "/".join(str(x) for x in sorted({moolank, bhagyank})) + " योग वाला नंबर लें।"}[mn])))
    ng = sum({"G": 1, "A": 0, "R": -1}[x[0]] for x in num)

    # 7. remedy: weakest of main-house lord and karaka
    rp = min({lord, kp_}, key=pstrength)
    weekly, step = CONCERN[key][3:]
    rem = [t(f"{P(rp)} mantra <b>{NAAM[rp]}</b> – 108 times on {DAY[rp][0]}; donate {DONATE[rp][0]}.", f"{P(rp)} मंत्र <b>{NAAM[rp]}</b> – {DAY[rp][1]} को 108 बार; {DONATE[rp][1]} का दान।"),
           t(f"{weekly[0]}. <b>Practical step:</b> {step[0]}", f"{weekly[1]}। <b>व्यावहारिक कदम:</b> {step[1]}"),
           t(f"Switch words (chant / write 21×): {SWITCH[T['sw']]}", f"स्विच वर्ड (21 बार जपें / लिखें): {SWITCH[T['sw']]}")]
    return dict(outlook=outlook, yrs=round((end - NOW).days / 365.25), T=T, main=main, verdict=verdict, score=score, astro=astro, wins=top, caution=caution[:1], num=num, ng=ng, rem=rem, rp=rp)

DIG_ = {"exalted": ("exalted", "उच्च राशि"), "debilitated": ("debilitated", "नीच राशि"), "moolatrikona": ("moolatrikona", "मूलत्रिकोण"), "own": ("own sign", "स्वराशि"),
        "friend": ("a friendly sign", "मित्र राशि"), "enemy": ("an enemy sign", "शत्रु राशि"), "neutral": ("a neutral sign", "सम राशि")}
DOT = {"G": '<span class="dot g"></span>', "A": '<span class="dot a"></span>', "R": '<span class="dot r"></span>'}
VERD = {"G": ("Yes – clearly supported", "हाँ – स्पष्ट रूप से अनुकूल"), "A": ("Yes, with effort and right timing", "हाँ, प्रयास और सही समय पर"),
        "R": ("Delayed – remedies and patience needed", "विलंब – उपाय और धैर्य आवश्यक")}

def window_txt(w):
    b = w["best"]
    s = f"{MY(w['start'])} – {MY(w['end'])}"
    why = t(f"{P(b['md'])}–{P(b['ad'])}–{P(b['pd'])} dasha", f"{P(b['md'])}–{P(b['ad'])}–{P(b['pd'])} दशा")
    if any(r["dbl"] for r in w["rows"]): why += t(", Jupiter + Saturn double transit", ", गुरु + शनि का दोहरा गोचर")
    elif b["ju_good"]: why += t(", Jupiter transit favourable", ", गुरु गोचर अनुकूल")
    return s, why

def summary(a, q):
    T = a["T"]
    if a["wins"]:
        s0, why0 = window_txt(a["wins"][0])
        when = t(f"The most supportive time is <b>{s0}</b> ({why0})", f"सबसे अनुकूल समय <b>{s0}</b> है ({why0})")
        if len(a["wins"]) > 1:
            s1, _ = window_txt(a["wins"][1]); when += t(f", followed by <b>{s1}</b>", f", उसके बाद <b>{s1}</b>")
        when += t(".", "।")
    else:
        when = t(f"No strong window appears in the next {a['yrs']} years; work steadily and keep the remedies going.",
                 f"अगले {a['yrs']} वर्षों में कोई प्रबल समय नहीं दिखता; निरंतर प्रयास और उपाय जारी रखें।")
    agree = a["ng"] >= 1 and a["verdict"] != "R" or a["ng"] <= -1 and a["verdict"] == "R"
    numl = t("Numerology agrees with the chart." if agree else "Numerology gives a mixed signal, so timing and remedies matter more.",
             "अंकशास्त्र कुंडली से सहमत है।" if agree else "अंकशास्त्र मिश्रित संकेत देता है, इसलिए सही समय व उपाय अधिक महत्वपूर्ण हैं।")
    head = {"G": t(f"Your chart clearly supports {T['n'][0].lower()}.", f"आपकी कुंडली {T['n'][1]} के लिए स्पष्ट रूप से अनुकूल है।"),
            "A": t(f"{T['n'][0]} is promised in your chart, but it comes through steady effort and the right timing.", f"{T['n'][1]} आपकी कुंडली में संभव है, पर निरंतर प्रयास और सही समय से मिलेगा।"),
            "R": t(f"{T['n'][0]} is likely to come with delay; strengthen {P(a['rp'])} with the remedies below.", f"{T['n'][1]} में विलंब संभव है; नीचे दिए उपायों से {P(a['rp'])} को मज़बूत करें।")}[a["verdict"]]
    return f"{head} {when} {numl}"

# ---------------- HTML ----------------
CSS = open("/tmp/bd/style.css").read() + """
.qa { border: 0.8pt solid #d9c08a; border-radius: 2mm; background: #fffdf7; margin-bottom: 4mm; overflow: hidden; }
.qa .qh { background: #2a1a5e; color: #f6ecd2; padding: 2.4mm 4mm; display: flex; gap: 3mm; align-items: baseline; }
.qa .qn { font-family: "Cormorant Garamond", serif; font-size: 18pt; color: #f0d58a; font-weight: 700; line-height: 1; }
.qa .qt { font-size: 11.5pt; font-weight: 600; } .qa .tp { margin-left: auto; font-size: 8.5pt; color: #cbb98c; white-space: nowrap; }
.qa .in { padding: 3mm 4mm 1mm; }
.qa .ans { font-size: 10.8pt; margin-bottom: 2.5mm; } .qa .ans .vd { font-weight: 700; color: #2a1a5e; }
.qa h4 { font-family: "Cormorant Garamond", "Noto Serif Devanagari", serif; font-size: 12pt; color: #a8812a; margin: 1mm 0 1mm; }
.qa ul { list-style: none; padding-left: 0; } .qa li { font-size: 9.4pt; margin-bottom: 1mm; padding-left: 5mm; text-indent: -5mm; }
.qa li .dot { width: 2.6mm; height: 2.6mm; margin-right: 1.6mm; }
.qa .note2 { background: #f6ecd2; border-left: 2.5pt solid #c9a24a; padding: 2mm 3mm; font-size: 9.6pt; margin: 1mm 0 2.5mm; }
.qa table { font-size: 8.8pt; margin-bottom: 2mm; }
.qcover { background: radial-gradient(ellipse at 50% 30%, #3a2580 0%, #20104f 60%, #160a38 100%); height: 96mm; margin: -24mm -15mm 6mm; display: flex; align-items: center; justify-content: center; gap: 8mm; color: #f4e3b5; }
.qcover img { height: 70mm; } .qcover .big { font-family: "Cormorant Garamond", "Noto Serif Devanagari", serif; font-size: 34pt; color: #f0d58a; font-weight: 700; line-height: 1.05; }
.qcover .tag { font-size: 11.5pt; color: #e9d9ae; margin-top: 2mm; } .qcover .nm { font-size: 13pt; color: #fff3d6; margin-top: 5mm; font-family: "Cormorant Garamond", "Noto Serif Devanagari", serif; font-weight: 700; }
"""
pages = []; pn = [0]
def page(body, header=True):
    pn[0] += 1
    hd = ""
    if header:
        hd = (f'<div class="hdr"><img src="file://{LOGO}D_seal_loshu_icon_transparent.png"><span>{t("Prashna Uttar","प्रश्न उत्तर")}</span>'
              f'<span class="hr">{NAME} · {DOB_TXT}</span></div>')
    hd += f'<div class="ftr"><span>astronumerologybydhruv · Dhruv Chaauhan · 8487045673</span><span>{pn[0]}</span></div>'
    pages.append(f'<section class="page">{hd}<div class="body">{body}</div></section>')
def box(title, body, cls=""): return f'<div class="box {cls}"><h3>{title}</h3>{body}</div>'
def table(rows, head=None, cls=""):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>" if head else ""
    return f'<table class="{cls}">{h}' + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows) + "</table>"

Qs = QF["questions"]
for q in Qs:
    q["_topic"] = q.get("topic") or detect(q.get("q", "") + " " + q.get("q_hi", ""))
    q["_a"] = analyse(q["_topic"], q.get("years"), q.get("max_windows", 2))

# page 1: cover band + client card + question list
mi, _ = nakshatra(c.lon_["Mo"])
md_end = next(e for m, s, e, _ in c.dashas(1) if s <= NOW < e)
ad_end = next(b for m, s, e, ads in c.dashas(2) if s <= NOW < e for a_, a, b, _ in ads if a <= NOW < b)
card = table([
    [t("Date / time / place of birth", "जन्म तिथि / समय / स्थान"), f"{DOB_TXT} · {bd.strftime('%I:%M %p').lstrip('0')} · {t(CL['place'], CL['place_hi'])}"],
    [t("Lagna · Moon sign · Nakshatra", "लग्न · चंद्र राशि · नक्षत्र"), f"{S(c.lagna)} · {S(c.sign['Mo'])} · {t(*NAKSHATRAS[mi])}"],
    [t("Running dasha", "चल रही दशा"), t(f"{P(MD0)} Mahadasha (till {MY(md_end)}) · {P(AD0)} Antardasha (till {MY(ad_end)})", f"{P(MD0)} महादशा ({MY(md_end)} तक) · {P(AD0)} अंतर्दशा ({MY(ad_end)} तक)")],
    [t("Moolank · Bhagyank · Name number", "मूलांक · भाग्यांक · नामांक"), f"{moolank} · {bhagyank} · {name_tot}/{name_root}"],
    [t(f"Personal year {NOW.year} / {NOW.year+1}", f"व्यक्तिगत वर्ष {NOW.year} / {NOW.year+1}"), f"{py(NOW.year)} / {py(NOW.year+1)}"],
], cls="kv")
qlist = "".join(f"<li><b>Q{i+1}.</b> {esc(t(q['q'], q.get('q_hi') or q['q']))} <span class='note'>· {t(*TOPICS[q['_topic']]['n'])}</span></li>" for i, q in enumerate(Qs))
page(f'''<div class="qcover"><img src="file://{LOGO}D_seal_loshu_full_transparent.png"><div>
<div class="big">{t("PRASHNA UTTAR", "प्रश्न उत्तर")}</div><div class="tag">{t("Your questions, answered by astrology + numerology", "आपके प्रश्न – ज्योतिष + अंकशास्त्र से उत्तर")}</div>
<div class="nm">{t("Prepared for " + CL["name"], CL["name_hi"] + " के लिए")}</div><div class="tag">{DT(NOW)}</div></div></div>'''
     + box(t("Your birth details", "आपका जन्म विवरण"), card)
     + box(t("Your questions", "आपके प्रश्न"), f"<ul>{qlist}</ul>")
     + f'<p class="note">{t("How to read: each answer gives a one-line verdict, the astrology and numerology reasons behind it (green = supportive, amber = mixed, red = take care), the best time window and a simple remedy.", "कैसे पढ़ें: हर उत्तर में एक पंक्ति का निष्कर्ष, उसके ज्योतिष व अंकशास्त्र कारण (हरा = अनुकूल, पीला = मिश्रित, लाल = सावधानी), सबसे अच्छा समय और सरल उपाय दिए गए हैं।")}</p>',
     header=False)

OUT_W = {"G": ("Favourable", "अनुकूल"), "A": ("Mixed – effort", "मिश्रित – प्रयास"), "R": ("Slow – be patient", "धीमा – धैर्य रखें")}
def outlook_tbl(a):
    if not a["outlook"]: return ""
    rows = [[f"<b>{o['y']}</b>", f"{DOT[o['tone']]} {t(*OUT_W[o['tone']])}", o["dasha"],
             t("supportive" if o["ju"] else "neutral", "अनुकूल" if o["ju"] else "सामान्य"),
             f"{o['py']} " + ("✓" if o["pyfit"] else "")] for o in a["outlook"]]
    return table(rows, [t("Year", "वर्ष"), t("Outlook", "दृष्टि"), t("Dasha periods", "दशा"), t("Jupiter transit", "गुरु गोचर"), t("Personal year", "व्यक्तिगत वर्ष")], cls="tight")

def qa_card(i, q):
    a = q["_a"]
    qt = esc(t(q["q"], q.get("q_hi") or q["q"]))
    ans = q.get("answer_" + LANG) or summary(a, q)
    note = q.get("note_" + LANG)
    if q.get("verdict"): a["verdict"] = q["verdict"]
    rows = []
    for w in a["wins"]:
        s, why = window_txt(w); rows.append([DOT["G"] + " " + s, why])
    if q.get("windows"):  # hand-checked timing rows replace the auto ones
        rows = [[DOT[w.get("tone", "G")] + " " + t(w["when_en"], w["when_hi"]), t(w["why_en"], w["why_hi"])] for w in q["windows"]]
    for r in ([] if q.get("windows") else a["caution"]):
        rows.append([DOT["R"] + f" {MY(r['start'])} – {MY(r['end'])}", t(f"{P(r['ad'])}–{P(r['pd'])}: go slow, avoid big commitments", f"{P(r['ad'])}–{P(r['pd'])}: धीरे चलें, बड़े निर्णय टालें")])
    timing = table(rows, [t("When", "कब"), t("Why", "क्यों")]) if rows else ""
    li = lambda xs: "<ul>" + "".join(f"<li>{DOT[tn]}{tx}</li>" for tn, tx in xs) + "</ul>"
    return f'''<div class="qa"><div class="qh"><span class="qn">Q{i+1}</span><span class="qt">{qt}</span><span class="tp">{t(*a["T"]["n"])}</span></div><div class="in">
<div class="ans"><span class="vd">{DOT[a["verdict"]]} {t(*VERD[a["verdict"]])}.</span> {ans}</div>
{f'<div class="note2"><b>{t("Astrologer’s note", "ज्योतिषी की टिप्पणी")}:</b> {esc(note)}</div>' if note else ''}
<div class="grid2"><div><h4>{t("Astrology", "ज्योतिष")}</h4>{li(a["astro"])}</div><div><h4>{t("Numerology", "अंकशास्त्र")}</h4>{li(a["num"])}</div></div>
<h4>{q.get("timing_" + LANG) or t("Timing", "समय")}</h4>{timing}
<h4>{t("Year-by-year outlook for this question", "इस प्रश्न हेतु वर्षवार दृष्टि")}</h4>{outlook_tbl(a)}
<h4>{t("Remedy", "उपाय")}</h4><ul>{"".join(f"<li>✦ {r}</li>" for r in (q.get("remedy_" + LANG) or []) + a["rem"])}</ul>
</div></div>'''

import subprocess, tempfile
def measure(cards):
    """Render the cards once in Chrome at the page's text width and read their real heights (mm)."""
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{LANG}">'
            + '<div id="w" style="width:180mm">' + "".join(cards) + '</div><script>'
            + 'const mm=document.getElementById("w").offsetWidth/180;'
            + 'document.body.setAttribute("data-h",[...document.querySelectorAll(".qa")].map(e=>((e.offsetHeight)/mm+4).toFixed(1)).join(","));'
            + '</script></body></html>')
    f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, dir="/tmp/bd/out"); f.write(html); f.close()
    dom = subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--virtual-time-budget=3000", "--dump-dom", "file://" + f.name],
                         capture_output=True, text=True).stdout
    os.unlink(f.name)
    return [float(x) for x in re.search(r'data-h="([^"]+)"', dom).group(1).split(",")]
cards = [qa_card(j, q) for j, q in enumerate(Qs)]
# closing card: one plan for the whole client, so nobody has to do every question's remedy at once
_, U = plan_html(E, NOW, t, table, MY, DT, QF.get("concern") or CL.get("concern") or Qs[0]["_topic"], bool(CL.get("child")) or (NOW - bd).days // 365 < 12)
cards.append(f'''<div class="qa"><div class="qh"><span class="qn">✦</span><span class="qt">{t("Your personal upay plan – start with this", "आपकी व्यक्तिगत उपाय योजना – यहीं से शुरू करें")}</span></div><div class="in">
<h4>{t("Your situation now", "आपकी अभी की स्थिति")}</h4>{U["now"]}<p>{U["why"]}</p>
<h4>{t("Your upay for the next 40 days", "अगले 40 दिन के आपके उपाय")}</h4>{U["plan"]}
<h4>{t("Check your progress", "अपनी प्रगति देखें")}</h4>{U["track"]}<p class="note">{U["note"]}</p></div></div>''')
heights = measure(cards)
AVAIL = 252  # body height 257mm minus a small safety margin
# a card taller than the page would hide the footer, so shrink it slightly to fit
for j, h in enumerate(heights):
    if h > AVAIL:
        cards[j] = cards[j].replace('<div class="qa"', f'<div class="qa" style="zoom:{(AVAIL - 6) / h:.3f}"', 1); heights[j] = AVAIL - 2
cur, used = [], 0
for card, h in zip(cards, heights):
    if cur and used + h > AVAIL:
        page("".join(cur)); cur, used = [], 0
    cur.append(card); used += h
if cur: page("".join(cur))

pages.append(f'''<section class="page back">
<div class="top"><img src="file://{LOGO}D_seal_loshu_full_transparent.png"></div>
<div class="bot"><h2>{t("Daily remedies & updates from Divine Aura","डिवाइन ऑरा से दैनिक उपाय और अपडेट")}</h2>
<div>{t("Scan to watch, follow and subscribe for daily remedies, rashifal and spiritual guidance.","दैनिक उपाय, राशिफल और आध्यात्मिक मार्गदर्शन के लिए स्कैन करें, फ़ॉलो व सब्सक्राइब करें।")}</div>
<div class="qrs"><div><img src="file:///tmp/bd/qr_yt.png"><b>YouTube</b><span>@divineaura.55</span></div>
<div><img src="file:///tmp/bd/qr_ig.png"><b>Instagram</b><span>@divine__aura23</span></div></div>
<p style="margin-top:6mm;font-size:10pt;color:#2a1a5e">astronumerologybydhruv · Dhruv Chaauhan · ☎ 8487045673</p>
<p class="note">{t("These answers are traditional guidance based on Vedic astrology and numerology, not a guarantee. Free will and effort shape outcomes.","ये उत्तर वैदिक ज्योतिष और अंकशास्त्र पर आधारित पारंपरिक मार्गदर्शन हैं, गारंटी नहीं। परिणाम आपके प्रयास और कर्म से बनते हैं।")}</p></div>
</section>''')

os.makedirs("/tmp/bd/out", exist_ok=True)
out = f"/tmp/bd/out/QA_{CL['slug']}_{LANG}.html"
open(out, "w").write(f'<!doctype html><html lang="{LANG}"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{LANG}">{"".join(pages)}</body></html>')
print(out)
print("card heights mm:", heights)
for q in Qs: print(" ", q["_topic"], q["_a"]["verdict"], round(q["_a"]["score"], 2), [MY(w["start"]) + "-" + MY(w["end"]) for w in q["_a"]["wins"]])

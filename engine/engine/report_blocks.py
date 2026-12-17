import re
# Engine-driven report blocks. exec'd inside build.py's namespace (needs t, table, box, ul, G, A, R, E, NOW).
from engine.rules_data import PNAME, SIGNS, HOUSE_SIG, GEM, NAKSHATRAS
TONE = {"G": G, "A": A, "R": R}
def P(p): return t(*PNAME[p])
def S(s): return t(*SIGNS[s - 1])
def ordn(h): return t(f"{h}{'st' if h == 1 else 'nd' if h == 2 else 'rd' if h == 3 else 'th'}", f"{h}वाँ")
MON_HI = ["जन", "फ़र", "मार्च", "अप्रै", "मई", "जून", "जुला", "अग", "सित", "अक्टू", "नव", "दिसं"]
def D(d): return d.strftime("%d %b %Y") if LANG == "en" else f"{d.day:02d} {MON_HI[d.month-1]} {d.year}"
def MY(d): return d.strftime("%b %Y") if LANG == "en" else f"{MON_HI[d.month-1]} {d.year}"

# ---------- Yogas & doshas (merged by name) ----------
def yoga_table():
    merged = {}
    for y in E.yogas() + E.doshas():
        k = y["en"]
        if k in merged: merged[k]["why_en"] += "; " + y["why_en"]; merged[k]["why_hi"] += "; " + y["why_hi"]
        else: merged[k] = dict(y)
    rows = [[TONE[y["tone"]], t(y["en"], y["hi"]), t(y["why_en"], y["why_hi"])] for y in merged.values()]
    tr = E.transit_report(NOW, NOW + dt.timedelta(days=1), 1)[0]
    if tr["sadesati"] or tr["dhaiya"]:
        rows.append([A, t("Shani Sade Sati / Dhaiya (now)", "शनि साढ़ेसाती / ढैय्या (वर्तमान)"),
                     t(f"Saturn in the {ordn(tr['Sa']['from_moon'])} from Moon", f"शनि चंद्र से {tr['Sa']['from_moon']}वें")])
    return table(rows, head=["", t("Yoga / Dosha", "योग / दोष"), t("Rule met in your chart", "आपकी कुंडली में नियम")], cls="tight")

# ---------- Pratyantar table for the dasha page ----------
def pd_table(start, end):
    rows = []
    for f in E.forecast_pd(start, end):
        rows.append([TONE[f["tone"]], P(f["ad"]), P(f["pd"]), D(f["start"]), D(f["end"])])
    return table(rows, head=["", t("Antardasha", "अंतर्दशा"), t("Pratyantar", "प्रत्यंतर"), t("From", "से"), t("To", "तक")], cls="tight")

# ---------- Classical analysis page ----------
def bhavesh_table():
    rows = []
    for r in E.bhavesh():
        rows.append([TONE[r["tone"]], f'<b>{r["h"]}</b> · {t(*HOUSE_SIG[r["h"]])}', f'{P(r["lord"])} → {r["placed"]}', t(r["en"], r["hi"])])
    return table(rows, head=["", t("House · matters", "भाव · विषय"), t("Lord → in", "स्वामी → भाव"), t("Classical result (BPHS ch. 24)", "शास्त्रीय फल (बृ.पा.हो. अ. 24)")], cls="tight")

def kp_table():
    res, _ = E.kp()
    word = {"G": t("Promised", "वादा है"), "A": t("Partly – with effort", "आंशिक – प्रयास से"), "R": t("Weak – delays, needs remedy", "कमज़ोर – विलंब, उपाय")}
    rows = [[TONE[r["tone"]], t(r["en"], r["hi"]), f'{r["cusp"]} · {P(r["csl"])}', ", ".join(map(str, r["sig"])), word[r["tone"]]] for r in res]
    return table(rows, head=["", t("Event", "घटना"), t("Cusp · sub lord", "भाव · उप-स्वामी"), t("Houses signified", "संकेतित भाव"), t("Verdict", "निर्णय")], cls="tight")

def strength_table():
    _, sav = E.ashtakavarga()
    c = E.c
    fn = {"yogakaraka": t("Yogakaraka", "योगकारक"), "benefic": t("Benefic", "शुभ"), "neutral": t("Neutral", "सम"), "mixed": t("Mixed", "मिश्र"), "malefic": t("Malefic", "अशुभ")}
    rows = []
    for p in ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"]:
        s = E.strength_note(p)
        bar = f'<span class="bar"><i style="width:{s*10}%"></i></span> {s}'
        rows.append([P(p), fn[E.functional(p)], bar, sum(E.ashtakavarga()[0][p])])
    return table(rows, head=[t("Planet", "ग्रह"), t("For your Lagna", "आपके लग्न हेतु"), t("Strength /10", "बल /10"), t("Bindus", "बिंदु")], cls="tight")

def sav_strip():
    _, sav = E.ashtakavarga()
    c = E.c
    cells = "".join(f'<td class="{"svh" if v >= 30 else "svl" if v < 25 else ""}"><b>{h}</b><br>{v}</td>' for h, v in ((h, sav[c.house_sign(h) - 1]) for h in range(1, 13)))
    return f'<table class="sav"><tr><th>{t("House","भाव")}<br>SAV</th>{cells}</tr></table>'

# ---------- Roadmap ----------
DOM = {"career": ({10, 11, 6, 2}, set(), {10}), "money": ({2, 11, 9, 5}, {8, 12}, {2, 11}),
       "rel": ({7, 5, 11, 2}, {6, 8, 12}, {7}), "health": ({1, 5, 9, 11}, {6, 8, 12}, {1})}
def domain_tone(f, d):
    good, bad, dbl = DOM[d]
    hs = set(E.owns[f["pd"]]) | {E.c.house[f["pd"]]}
    s = f["score"] + (0.75 if hs & good else 0) - (0.75 if hs & bad else 0) + (0.5 if set(f["double"]) & dbl else 0)
    if d == "health" and (f["rahu_moon"] or f["pd"] in ("Ma", "Ke") ): s -= 0.75
    return TONE["G" if s >= 1.5 else "R" if s <= -1 else "A"]

def roadmap_table(start, end):
    rows = []
    for f in E.forecast_pd(start, end):
        sa, ju = f["sa_sign"], f["ju_sign"]
        bits = [f'{P(f["ad"])}–{P(f["pd"])}',
                t(f'Saturn {SIGNS[sa-1][0][:3]} (SAV {f["sa_sav"]})', f'शनि {SIGNS[sa-1][1]} (SAV {f["sa_sav"]})'),
                t(f'Jupiter {SIGNS[ju-1][0][:3]}' + (" ✓" if f["ju_good"] else ""), f'गुरु {SIGNS[ju-1][1]}' + (" ✓" if f["ju_good"] else ""))]
        if f["dhaiya"]: bits.append(t("Dhaiya", "ढैय्या"))
        if f["rahu_moon"]: bits.append(t("Rahu on Moon", "राहु चंद्र पर"))
        why = t("; ".join(f["why_en"]), "; ".join(f["why_hi"]))
        rows.append([f'{MY(max(f["start"], start))} – {MY(min(f["end"], end))}', " · ".join(bits) + f'<br><span class="why">{why}</span>',
                     domain_tone(f, "career"), domain_tone(f, "money"), domain_tone(f, "rel"), domain_tone(f, "health")])
    return table(rows, head=[t("Period", "अवधि"), t("Dasha · transit evidence", "दशा · गोचर प्रमाण"), t("Career", "करियर"), t("Money", "धन"), t("Relations", "संबंध"), t("Health", "स्वास्थ्य")], cls="tight road")

# ---------- Lal Kitab ----------
LK_ADULT = ("liquor", "drink", "meat", "onyx", "wife", "husband", "gold on the body", "marri", "alcohol", "smok", "in-law", "brother and his", "wine", "non-veg")
LK_ADULT_HI = ("शराब", "मदिरा", "मांस", "गोमेद", "ओनिक्स", "पत्नी", "पति", "विवाह", "धूम्रपान", "सोना", "भाभी", "मांसाहार", "हकीक")
def _clean(txt, keys):
    parts = [x.strip() for x in re.split(r"[;；]", txt)]
    keep = [x for x in parts if x and not any(k in x.lower() for k in keys)]
    return keep
def lk_list(n):
    rs = E.lal_kitab(NOW, n)
    if not globals().get("child"): return rs
    out = []
    for r in rs:
        en = _clean(r["upay"][0].rstrip("."), LK_ADULT); hi = _clean(r["upay"][1].rstrip("।"), LK_ADULT_HI)
        if not en or not hi or len(en) != len(hi):
            p = r["p"]; en = [f"{DAY[p][0]}: donate {DONATE[p][0]} with his own hands"]; hi = [f"{DAY[p][1]}: अपने हाथों {DONATE[p][1]} का दान"]
        en[0] = en[0][:1].upper() + en[0][1:]; r = dict(r); r["upay"] = ("; ".join(en) + ".", "; ".join(hi) + "।"); out.append(r)
    return out
def lk_table(n=6):
    rows = []
    for r in lk_list(n):
        why = ", ".join(t(a, b) for a, b in r["why"]) or t("supporting upay", "सहायक उपाय")
        up = t(*r["upay"])
        if r["conflict"]:
            up = f'<s>{up}</s><br><i>{t("Skip: it weakens your Lagna lord, which this report strengthens.", "न करें: यह आपके लग्नेश को कमज़ोर करता है, जिसे यह रिपोर्ट बल देती है।")}</i>'
        rows.append([f'<b>{P(r["p"])} – {r["h"]}</b>', up, why])
    return table(rows, head=[t("Planet – house", "ग्रह – भाव"), t("Upay (40–43 days)", "उपाय (40–43 दिन)"), t("Why it is chosen", "क्यों चुना गया")], cls="tight")

# ---------- Gemstone rule check ----------
def gem_check_note():
    out = []
    for g in E.gemstones(NOW):
        mark = "✓" if g["ok"] else "✗"
        items = [x for x in (g["en"] if LANG == "en" else g["hi"]) if "star lord" not in x and "नक्षत्र" not in x]
        out.append(f'<b>{t(*GEM[g["p"]])} {mark}</b> ({", ".join(items)})')
    return '<p class="note">' + t("Rule check (D1 + D9): ", "नियम जाँच (D1 + D9): ") + " · ".join(out) + "</p>"

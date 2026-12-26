"""Personal upay plan: picks one mantra, one seva and one practical step from
(1) planet positions, (2) running dasha and today's transits, (3) the client's present concern.

plan(E, now, concern, child) -> dict; plan_html(...) -> report block shared by build_client.py and qa_build.py.
Client-facing mantras are naam mantras (no beej syllables), so no guru diksha is needed.
Planet -> Mahavidya pairs follow present-day Jyotish practice; no classical text was found for them.
Chhinnamasta (Rahu) and Dhumavati (Ketu) are fierce forms, so home practice uses Durga and Ganesha.
"""
import datetime as dt
from engine.astro import PLANETS
from engine.rules_data import PNAME, SIGNS
from engine.knowledge import DAY, DONATE

NAAM = {"Su": "ॐ सूर्याय नमः", "Mo": "ॐ चन्द्राय नमः", "Ma": "ॐ भौमाय नमः", "Me": "ॐ बुधाय नमः", "Ju": "ॐ गुरवे नमः",
        "Ve": "ॐ शुक्राय नमः", "Sa": "ॐ शनैश्चराय नमः", "Ra": "ॐ राहवे नमः", "Ke": "ॐ केतवे नमः"}
DEVI = {"Su": ("Maa Matangi", "माँ मातंगी", "ॐ मातङ्ग्यै नमः"), "Mo": ("Maa Bhuvaneshwari", "माँ भुवनेश्वरी", "ॐ भुवनेश्वर्यै नमः"),
        "Ma": ("Maa Baglamukhi", "माँ बगलामुखी", "ॐ बगलामुख्यै नमः"), "Me": ("Maa Tripura Sundari", "माँ त्रिपुरसुन्दरी", "ॐ त्रिपुरसुन्दर्यै नमः"),
        "Ju": ("Maa Tara", "माँ तारा", "ॐ तारायै नमः"), "Ve": ("Maa Kamala", "माँ कमला", "ॐ कमलात्मिकायै नमः"),
        "Sa": ("Maa Kali", "माँ काली", "ॐ काल्यै नमः"), "Ra": ("Maa Durga", "माँ दुर्गा", "ॐ दुर्गायै नमः"),
        "Ke": ("Shri Ganesha", "श्री गणेश", "ॐ गणेशाय नमः")}
DEVI_CHILD = dict(DEVI, Ma=("Shri Hanuman", "श्री हनुमान", "ॐ हनुमते नमः"), Sa=("Shri Hanuman", "श्री हनुमान", "ॐ हनुमते नमः"))

# concern: name, houses, karakas, once-a-week prayer, practical step
_SUN = ("Aditya Hridayam on Sunday morning", "रविवार सुबह आदित्य हृदयम्")
_SHRI = ("Shri Suktam on Friday evening", "शुक्रवार संध्या श्री सूक्त")
CONCERN = {
    "career": (("job and career", "नौकरी व करियर"), [10, 6], ["Sa", "Su"], _SUN,
               ("Apply to or contact 5 places every week and keep a written list.", "हर सप्ताह 5 जगह आवेदन या संपर्क करें और लिखित सूची रखें।")),
    "business": (("business", "व्यवसाय"), [7, 10], ["Me", "Ju"], _SHRI,
                 ("Call 5 old or new clients every week; write down daily sales and expenses.", "हर सप्ताह 5 पुराने या नए ग्राहकों से बात करें; रोज़ की बिक्री व खर्च लिखें।")),
    "wealth": (("money and savings", "धन व बचत"), [2, 11], ["Ju", "Ve"], _SHRI,
               ("Move a fixed amount to savings on the day income arrives.", "आय आते ही उसी दिन एक तय राशि बचत में डालें।")),
    "debt": (("loans and debt", "कर्ज़ व ऋण"), [6, 11], ["Ma", "Ju"], ("Rin Mochan Mangal Stotra on Tuesday", "मंगलवार को ऋणमोचन मंगल स्तोत्र"),
             ("List every loan, clear the costliest first, pay a little extra each month and take no new loan.", "सभी कर्ज़ों की सूची बनाएँ, सबसे महँगा पहले चुकाएँ, हर माह थोड़ा अतिरिक्त भरें, नया कर्ज़ न लें।")),
    "property": (("house, land and vehicle", "मकान, ज़मीन व वाहन"), [4, 11], ["Ma", "Ve"], ("Hanuman Chalisa on Tuesday", "मंगलवार को हनुमान चालीसा"),
                 ("Get the papers checked by a lawyer before paying any advance.", "बयाना देने से पहले काग़ज़ वकील से जाँच कराएँ।")),
    "marriage": (("marriage and relationship", "विवाह व संबंध"), [7, 2], ["Ve", "Ju"], ("ॐ उमामहेश्वराभ्यां नमः 108 times on Monday", "सोमवार को ॐ उमामहेश्वराभ्यां नमः 108 बार"),
                 ("Tell your family clearly what matters to you, and meet with an open mind.", "अपनी ज़रूरतें परिवार को साफ़ बताएँ और खुले मन से मिलें।")),
    "married_life": (("married life and family peace", "वैवाहिक जीवन व पारिवारिक शांति"), [7, 4], ["Ve", "Mo"], ("ॐ उमामहेश्वराभ्यां नमः 108 times together on Monday", "सोमवार को साथ बैठकर ॐ उमामहेश्वराभ्यां नमः 108 बार"),
                     ("Fix one calm talk a week without phones, and one meal together daily.", "सप्ताह में एक शांत बातचीत बिना फ़ोन के, और रोज़ एक भोजन साथ में।")),
    "children": (("children", "संतान"), [5, 2], ["Ju"], ("Santan Gopal prayer on Thursday", "गुरुवार को संतान गोपाल प्रार्थना"),
                 ("Keep medical check-ups and treatment on schedule alongside prayer.", "प्रार्थना के साथ डॉक्टर की जाँच व इलाज समय पर कराएँ।")),
    "foreign": (("foreign travel", "विदेश यात्रा"), [12, 9], ["Ra", "Mo"], ("Durga Chalisa on Friday", "शुक्रवार को दुर्गा चालीसा"),
                ("Complete documents and the language test first; use only a registered agent.", "पहले काग़ज़ व भाषा परीक्षा पूरी करें; केवल पंजीकृत एजेंट से काम लें।")),
    "health": (("health", "स्वास्थ्य"), [1, 6], ["Su", "Mo"], ("Mahamrityunjaya mantra 11 times on Monday", "सोमवार को महामृत्युंजय मंत्र 11 बार"),
               ("See a doctor, keep medicines going, and walk 20–30 minutes if your doctor allows.", "डॉक्टर से मिलें, दवा जारी रखें, और डॉक्टर की अनुमति हो तो 20–30 मिनट चलें।")),
    "education": (("studies and exams", "पढ़ाई व परीक्षा"), [5, 4], ["Me", "Ju"], ("Neel Saraswati Stotra on Wednesday", "बुधवार को नील सरस्वती स्तोत्र"),
                  ("Study in 25-minute blocks with 5-minute breaks; solve one old paper a week.", "25 मिनट पढ़ाई, 5 मिनट आराम; सप्ताह में एक पुराना प्रश्नपत्र हल करें।")),
    "legal": (("dispute or court case", "विवाद या कोर्ट केस"), [6, 11], ["Ma", "Sa"], ("ॐ बगलामुख्यै नमः 108 times on Tuesday, praying for a fair result", "मंगलवार को ॐ बगलामुख्यै नमः 108 बार, न्याय की प्रार्थना से"),
              ("Keep every paper in one file, speak through your lawyer and avoid angry messages.", "सभी काग़ज़ एक फ़ाइल में रखें, वकील के माध्यम से बात करें, ग़ुस्से में संदेश न भेजें।")),
    "digital": (("YouTube and online work", "यूट्यूब व ऑनलाइन काम"), [3, 5], ["Me", "Ra"], ("ॐ मातङ्ग्यै नमः 108 times on Wednesday", "बुधवार को ॐ मातङ्ग्यै नमः 108 बार"),
                ("Publish on two fixed days a week and improve one thing from the analytics each time.", "सप्ताह में दो तय दिन वीडियो डालें और हर बार आँकड़े देखकर एक सुधार करें।")),
    "stress": (("stress and sleep", "तनाव व नींद"), [4, 12], ["Mo"], ("Shiva Sankalpa Sukta on Monday", "सोमवार को शिव संकल्प सूक्त"),
               ("Phone off 30 minutes before bed; if low mood or fear lasts two weeks, see a doctor.", "सोने से 30 मिनट पहले फ़ोन बंद; उदासी या डर दो सप्ताह रहे तो डॉक्टर से मिलें।")),
    "general": (("life direction", "जीवन की दिशा"), [1, 9], [], ("Gayatri mantra 11 times on Sunday", "रविवार को गायत्री मंत्र 11 बार"),
                ("Write one goal for the next 40 days and review it every Sunday.", "अगले 40 दिन का एक लक्ष्य लिखें और हर रविवार उसे देखें।")),
}
# when the client has not named a concern: the house of the running antardasha lord shows the active area
HOUSE_CONCERN = {1: "health", 2: "wealth", 3: "digital", 4: "married_life", 5: "education", 6: "debt", 7: "marriage",
                 8: "stress", 9: "general", 10: "career", 11: "wealth", 12: "stress"}
WEEKDAY = {"Mo": 0, "Ma": 1, "Me": 2, "Ju": 3, "Ve": 4, "Sa": 5, "Su": 6, "Ra": 5, "Ke": 1}


_HI = ["", "पहले", "दूसरे", "तीसरे", "चौथे", "पाँचवें", "छठे", "सातवें", "आठवें", "नौवें", "दसवें", "ग्यारहवें", "बारहवें"]


def _hen(h): return f"{h}{'st' if h == 1 else 'nd' if h == 2 else 'rd' if h == 3 else 'th'}"


def plan(E, now, concern=None, child=False):
    c = E.c
    md, ad, pd = c.running(now)
    if child and concern not in ("education", "health", "stress"): concern = None  # adult concerns get no child plan
    told = concern in CONCERN
    if not told: concern = "education" if child else HOUSE_CONCERN[c.house[ad]]
    if concern == "digital" and not told: concern = "career"  # the 3rd house means effort in general unless the client says otherwise
    _, houses, kar, _, _ = CONCERN[concern]
    tr = E.transit_report(now, now + dt.timedelta(days=1), 1)[0]
    sc = {p: 0.0 for p in PLANETS}; why = {p: [] for p in PLANETS}
    def add(p, n, en, hi): sc[p] += n; why[p].append((n, en, hi))
    # 1. planet positions
    for p in PLANETS:
        h = c.house[p]
        if p in ("Ra", "Ke"):
            if h not in (3, 6, 10, 11): add(p, 1, f"it sits in your {_hen(h)} house", f"यह आपके {_HI[h]} भाव में है")
        else:
            s = E.strength_note(p)
            if s < 5: add(p, (5 - s) / 2, f"it is weak in your chart ({s:g}/10, {_hen(h)} house)", f"यह कुंडली में कमज़ोर है ({s:g}/10, {_HI[h]} भाव में)")
            if p in ("Su", "Mo"):
                for n in ("Ra", "Ke"):
                    if E.conj(p, n): add(p, 1, f"it is joined by {PNAME[n][0]}", f"यह {PNAME[n][1]} के साथ है")
    # 2. present time: dasha and transits
    add(md, 2.5, "its Mahadasha is running", "इसकी महादशा चल रही है")
    q = E.period_quality(md, ad)[0]
    add(ad, 2 + (0.5 if q == "R" else 0), "its Antardasha is running" + (" and needs care" if q == "R" else ""), "इसकी अंतर्दशा चल रही है" + (" और सावधानी चाहिए" if q == "R" else ""))
    if tr["sadesati"]: add("Sa", 2, "Sade Sati is on", "साढ़ेसाती चल रही है")
    if tr["dhaiya"]: add("Sa", 1.5, "Saturn's Dhaiya is on", "शनि की ढैय्या चल रही है")
    if tr["rahu_moon"]:
        n = "Ra" if tr["Ra"]["sign"] == c.sign["Mo"] else "Ke"
        add(n, 1.5, "it is passing over your Moon", "यह आपके चंद्र पर गोचर कर रहा है")
    # 3. present concern
    l = E.lord[houses[0]]
    add(l, 1.5, f"it rules your {_hen(houses[0])} house, the house of your present concern", f"यह {_HI[houses[0]]} भाव का स्वामी है, जो अभी की चिंता का भाव है")
    for p in kar[:1]: add(p, 1, "it is the natural planet of this concern", "यह इस विषय का कारक ग्रह है")
    order = sorted(PLANETS, key=lambda p: (-round(sc[p], 2), p != ad, p != md, PLANETS.index(p)))
    top, nxt = order[0], order[1]
    d = (WEEKDAY[top] - now.weekday()) % 7
    start = (now + dt.timedelta(days=d)).replace(hour=0, minute=0)
    # mantra changes with the next antardashas
    up = []
    for m, s, e, ads in c.dashas(2):
        for a, x, y in [r[:3] for r in ads]:
            if y > now: up.append((m, a, x, y))
    return dict(md=md, ad=ad, concern=concern, told=told, tr=tr, score=sc, top=top, next=nxt, order=order, start=start,
                why={p: [(en, hi) for _, en, hi in sorted(w, key=lambda r: -r[0])] for p, w in why.items()}, upcoming=up[:3])


def plan_html(E, now, t, table, MY, DT, concern=None, child=False):
    """HTML body for the personal plan (no outer page or card)."""
    pl = plan(E, now, concern, child); c = E.c; p = pl["top"]; q = pl["next"]
    dv = DEVI_CHILD if child else DEVI
    P = lambda x: t(*PNAME[x])
    nm, _, _, weekly, step = CONCERN[pl["concern"]]
    tr = pl["tr"]
    sat = (t("Sade Sati is on", "साढ़ेसाती चल रही है") if tr["sadesati"] else t("Dhaiya is on", "ढैय्या चल रही है") if tr["dhaiya"] else t("no Sade Sati or Dhaiya", "साढ़ेसाती या ढैय्या नहीं"))
    until = pl["upcoming"][0][3]
    now_rows = [
        [t("Running dasha", "चल रही दशा"), t(f"{P(pl['md'])} – {P(pl['ad'])}, till {MY(until)}", f"{P(pl['md'])} – {P(pl['ad'])}, {MY(until)} तक")],
        [t("Saturn today", "आज शनि"), t(f"in the {_hen(tr['Sa']['from_moon'])} from your Moon: {sat}", f"आपके चंद्र से {_HI[tr['Sa']['from_moon']]} भाव में: {sat}")],
        [t("Present concern", "अभी की चिंता"), t(*nm) + " · " + (t("as told by you", "आपके बताए अनुसार") if pl["told"] else
            t("chosen for the student's age", "विद्यार्थी की आयु अनुसार") if child else t(f"from {P(pl['ad'])} (Antardasha lord) in your {_hen(c.house[pl['ad']])} house", f"अंतर्दशा स्वामी {P(pl['ad'])} आपके {_HI[c.house[pl['ad']]]} भाव में होने से"))],
    ]
    sg = SIGNS[c.sign[p] - 1]
    good = c.house[p] in (3, 6, 10, 11) if p in ("Ra", "Ke") else E.strength_note(p) >= 5
    st = "" if p in ("Ra", "Ke") else f" ({E.strength_note(p):g}/10)"
    now_rows.append([t(f"{P(p)} in your chart", f"आपकी कुंडली में {P(p)}"),
        t(f"{_hen(c.house[p])} house, {sg[0]}{st}: " + ("well placed; the mantra helps you use its period well" if good else "needs support"),
          f"{_HI[c.house[p]]} भाव, {sg[1]}{st}: " + ("स्थिति अच्छी; मंत्र से इसके काल का सही उपयोग" if good else "सहारे की ज़रूरत"))])
    why = t("; ".join(a for a, _ in pl["why"][p]), "; ".join(b for _, b in pl["why"][p]))
    n = t("11 times daily with a parent", "माता-पिता के साथ रोज़ 11 बार") if child else t("108 times daily (about 18 minutes, one per breath)", "रोज़ 108 बार (लगभग 18 मिनट, एक सांस में एक)")
    big = f'<span style="font-size:15pt;font-weight:700;color:#2a1a5e">{dv[p][2]}</span>'
    day = lambda k: (pl["start"] + dt.timedelta(days=k - 1))
    rows = [
        [t("1 · Mantra", "1 · मंत्र"), f'{big}<br>{t(dv[p][0], dv[p][1])} · {n}'],
        [t("2 · Seva", "2 · सेवा"), t(f"{DAY[p][0]}: donate {DONATE[p][0]}, as much as is comfortable.", f"{DAY[p][1]}: {DONATE[p][1]} का दान, जितना सहज हो।")],
        [t("3 · Practical step", "3 · व्यावहारिक कदम"), t("Study at the same time every day, and play for an hour.", "रोज़ एक ही समय पढ़ाई, और एक घंटा खेल।") if child else t(*step)],
        [t("Once a week", "सप्ताह में एक बार"), t(*weekly)],
    ]
    chk = lambda k: t(f"<b>Day {k}</b> ({DT(day(k))})", f"<b>दिन {k}</b> ({DT(day(k))})")
    blank = "___ / 10"
    track = table([[chk(k), blank, blank, blank] for k in (1, 21, 40)],
                  [t("Rate yourself", "स्वयं अंक दें"), t("Peace of mind", "मन की शांति"), t("Sleep", "नींद"), t("Hope", "आशा")], cls="tracker")
    grid = '<table class="tracker">' + "".join("<tr>" + "".join(f'<td style="text-align:center;font-size:7.5pt;color:#a8812a">{r * 20 + i}</td>' for i in range(1, 21)) + "</tr>" for r in range(2)) + "</table>"
    fut = table([[f"{MY(max(x, now))} – {MY(y)}", f"{P(m)} – {P(a)}", dv[a][2], t(*DAY[a])] for m, a, x, y in pl["upcoming"]],
                [t("Period", "अवधि"), t("Dasha", "दशा"), t("Mantra for the period", "इस काल का मंत्र"), t("Day", "वार")], cls="tight")
    pl.update(mantra=dv[p][2], deity=dv[p][:2])
    return pl, dict(
        now=table(now_rows, cls="kv"),
        why=t(f"<b>Chosen planet: {P(p)}.</b> Reason: {why}.", f"<b>चुना गया ग्रह: {P(p)}।</b> कारण: {why}।"),
        plan=table(rows, cls="kv"),
        nxt=t(f"After 40 days, if you wish to continue, the next planet to support is {P(q)}: {dv[q][2]}.", f"40 दिन बाद आगे करना चाहें तो अगला ग्रह {P(q)} है: {dv[q][2]}"),
        track=track, grid=grid, future=fut,
        note=t("A missed day brings no harm; continue the next day. Upay give the mind support and do not replace a doctor, medicine, lawyer or financial advice. For distress or thoughts of self-harm call Tele MANAS 14416 (free, 24 hours).",
               "एक दिन छूटे तो कोई दोष नहीं; अगले दिन से जारी रखें। उपाय मन को सहारा देते हैं, डॉक्टर, दवा, वकील या वित्तीय सलाह का विकल्प नहीं हैं। बहुत परेशानी या स्वयं को हानि के विचार आएँ तो टेली मानस 14416 पर कॉल करें (निःशुल्क, 24 घंटे)।"))

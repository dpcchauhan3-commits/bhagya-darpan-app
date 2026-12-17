# Child mode: "Sports, Talent & Future Fields" page. Exec'd inside build_client.py (needs c, E, VJ, t, P, H, box, ul, table, page, h1, G/A/R, NOW, bd).
# Rules: a field's score = weighted planet scores (D1 strength 0-10 + D10 dignity/placement bonus) + support from its houses.
# Classical basis: Mars = sport, stamina, competition (karaka of the 3rd and 6th); Sun = leadership, fame; Mercury = hands,
# reflexes, tactics; Venus = arts, timing, grace; Moon = temperament, public; Ketu = precision; Saturn = endurance, discipline;
# Rahu in 5th/10th = screen/media. Houses: 3 courage & hands, 5 games & performance, 6 competition, 10 career, 11 wins.
NAT = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa", "Ra", "Ke"]
DIGW = {"exalted": 2, "moolatrikona": 1.5, "own": 1.5, "friend": 0.5, "neutral": 0, "enemy": -0.5, "debilitated": -1.5}
DIG_TXT = {"exalted": ("exalted", "उच्च"), "moolatrikona": ("moolatrikona", "मूलत्रिकोण"), "own": ("own sign", "स्वराशि"), "friend": ("friendly sign", "मित्र राशि"),
           "neutral": ("neutral sign", "सम राशि"), "enemy": ("enemy sign", "शत्रु राशि"), "debilitated": ("debilitated", "नीच")}

def d10_info(p):
    s = VJ["D10"][p]; dg = E.dignity(p, sign=s, deg=15) if p not in ("Ra", "Ke") else "neutral"
    h10 = rel(VJ["D10"]["La"], s)
    b = DIGW[dg] + (1 if h10 in (1, 4, 7, 10, 5, 9) else 0.5 if h10 in (3, 11) else -0.5 if h10 in (6, 8, 12) else 0)
    return dg, h10, b

def pscore(p):
    base = E.strength_note(p) if p not in ("Ra", "Ke") else 5 + (1 if c.house[p] in (3, 6, 10, 11) else -1 if c.house[p] in (8, 12) else 0)
    return max(0, min(10, base + d10_info(p)[2]))

def preason(p):
    dg, h10, _ = d10_info(p)
    d1 = E.dignity(p) if p not in ("Ra", "Ke") else None
    en = f"{PNAME[p][0]} in the {H(c.house[p])}" + (f" ({DIG_TXT[d1][0]})" if d1 else "") + f", D10 {DIG_TXT[dg][0] if p not in ('Ra','Ke') else ''} in its {h10}{'st' if h10==1 else 'nd' if h10==2 else 'rd' if h10==3 else 'th'} house"
    hi = f"{PNAME[p][1]} {c.house[p]}वें भाव में" + (f" ({DIG_TXT[d1][1]})" if d1 else "") + f", D10 में {DIG_TXT[dg][1] if p not in ('Ra','Ke') else ''} {h10}वें भाव में"
    return t(en.replace(" ,", ","), hi)

SHORT = {"exalted": ("exalted", "उच्च"), "moolatrikona": ("MT", "मूल"), "own": ("own", "स्व"), "friend": ("friend", "मित्र"), "neutral": ("neutral", "सम"), "enemy": ("enemy", "शत्रु"), "debilitated": ("debil.", "नीच")}
def pshort(p):
    dg, h10, _ = d10_info(p)
    d1 = E.dignity(p) if p not in ("Ra", "Ke") else None
    return t(f"<b>{PNAME[p][0]}</b> {H(c.house[p])}" + (f" {SHORT[d1][0]}" if d1 else "") + f", D10 {SHORT[dg][0] + ' ' if p not in ('Ra','Ke') else ''}{H(h10)}",
             f"<b>{PNAME[p][1]}</b> {c.house[p]}वें" + (f" {SHORT[d1][1]}" if d1 else "") + f", D10 {SHORT[dg][1] + ' ' if p not in ('Ra','Ke') else ''}{h10}वें")
def hsupport(h):
    l = E.lord[h]; s = 0
    s += 1 if E.strength_note(l) >= 6 else 0.5 if E.strength_note(l) >= 4.5 else 0
    s += 0.5 * len([p for p in c.planets_in_house(h) if p not in ("Ra", "Ke") and E.dignity(p) != "debilitated"])
    return min(2, s)

FIELDS = [
 ("tennis", ("Tennis & racquet sports", "टेनिस एवं रैकेट खेल"), {"Ma": .35, "Me": .25, "Ve": .2, "Su": .2}, (3, 6)),
 ("team", ("Cricket, football & field sports", "क्रिकेट, फ़ुटबॉल एवं मैदानी खेल"), {"Ma": .4, "Su": .3, "Sa": .3}, (3, 6, 11)),
 ("athletics", ("Athletics, running & endurance", "एथलेटिक्स, दौड़ एवं सहनशक्ति"), {"Ma": .45, "Sa": .35, "Su": .2}, (3, 6)),
 ("martial", ("Martial arts, wrestling, boxing", "मार्शल आर्ट, कुश्ती, बॉक्सिंग"), {"Ma": .5, "Ke": .25, "Sa": .25}, (3, 6, 8)),
 ("target", ("Precision sports & chess (shooting, archery, chess)", "सटीकता खेल एवं शतरंज (शूटिंग, तीरंदाज़ी, शतरंज)"), {"Ke": .35, "Me": .35, "Sa": .3}, (3, 5)),
 ("swim", ("Swimming & water sports", "तैराकी एवं जल-खेल"), {"Mo": .45, "Ma": .35, "Ve": .2}, (4, 12)),
 ("acting", ("Acting, anchoring & performing arts", "अभिनय, एंकरिंग एवं मंच कला"), {"Ve": .35, "Su": .25, "Mo": .2, "Ra": .2}, (5, 10, 1)),
 ("music", ("Music & dance", "संगीत एवं नृत्य"), {"Ve": .5, "Mo": .25, "Me": .25}, (2, 3, 5)),
 ("science", ("Science, technology & engineering", "विज्ञान, तकनीक एवं इंजीनियरिंग"), {"Me": .35, "Sa": .3, "Ra": .2, "Ma": .15}, (5, 10)),
 ("lead", ("Leadership, administration & sports management", "नेतृत्व, प्रशासन एवं खेल प्रबंधन"), {"Su": .5, "Ma": .25, "Ju": .25}, (10, 1)),
]
fs = []
for key, name, w, hs in FIELDS:
    sc = sum(pscore(p) * x for p, x in w.items()) * 0.8 + sum(hsupport(h) for h in hs) / len(hs)
    top = sorted(w, key=lambda p: -pscore(p) * w[p])[:2]
    fs.append((round(min(10, sc), 1), key, name, top, w, hs))
fs.sort(key=lambda x: -x[0])
def tone(s): return G if s >= 6.5 else A if s >= 5 else R
frows = [[tone(s), f"<b>{t(*nm)}</b>", f"{s}/10", " · ".join(pshort(p) for p in top)] for s, k, nm, top, w, hs in fs]

# ---- tennis outlook ----
tn = next(f for f in fs if f[1] == "tennis")
mo_s = pscore("Mo")
tpts = [t(f"<b>Energy & fighting spirit (Mars {pscore('Ma'):.1f}/10):</b> {preason('Ma')}.", f"<b>ऊर्जा व जुझारूपन (मंगल {pscore('Ma'):.1f}/10):</b> {preason('Ma')}।"),
        t(f"<b>Hand–eye coordination & tactics (Mercury {pscore('Me'):.1f}/10):</b> {preason('Me')}." + (" Train reflexes, footwork drills and match planning extra." if pscore("Me") < 5.5 else " A natural asset – build shot variety."),
          f"<b>हाथ-आँख तालमेल व रणनीति (बुध {pscore('Me'):.1f}/10):</b> {preason('Me')}।" + (" रिफ़्लेक्स, फ़ुटवर्क ड्रिल व मैच योजना पर अतिरिक्त अभ्यास।" if pscore("Me") < 5.5 else " स्वाभाविक गुण – शॉट विविधता बढ़ाएँ।")),
        t(f"<b>Timing & grace (Venus {pscore('Ve'):.1f}/10):</b> {preason('Ve')}.", f"<b>टाइमिंग व लय (शुक्र {pscore('Ve'):.1f}/10):</b> {preason('Ve')}।"),
        t(f"<b>Match temperament (Moon {mo_s:.1f}/10):</b> " + ("calm under pressure." if mo_s >= 6 else "feelings run deep – add breathing, visualisation and a fixed between-points routine."),
          f"<b>मैच में मन (चंद्र {mo_s:.1f}/10):</b> " + ("दबाव में शांत।" if mo_s >= 6 else "भावुक मन – श्वास अभ्यास, विज़ुअलाइज़ेशन व हर पॉइंट के बीच तय रूटीन।")),
        t(f"<b>Competition house (6th, lord {PNAME[E.lord[6]][0]} in the {H(c.house[E.lord[6]])}):</b> " + ("strong – he can beat stronger opponents." if hsupport(6) >= 1 else "average – wins come from preparation."),
          f"<b>प्रतियोगिता भाव (6वाँ, स्वामी {PNAME[E.lord[6]][1]} {c.house[E.lord[6]]}वें में):</b> " + ("मज़बूत – प्रबल प्रतिद्वंद्वी को भी हरा सकता है।" if hsupport(6) >= 1 else "सामान्य – जीत तैयारी से।"))]
for y in yg:
    if y["key"] in ("parivartana", "raja", "digbala", "yogakaraka", "amala") and any(p in y["why_en"] for p in ("Mars", "Sun", "Venus")):
        tpts.append(f'<b>{t(y["en"], y["hi"])}:</b> {t(y["why_en"], y["why_hi"])}'); break
rank = [f[1] for f in fs].index("tennis") + 1
tverdict = t(f"Tennis ranks <b>#{rank} of {len(fs)}</b> fields for him (score {tn[0]}/10). " + ("Continue seriously – the chart supports competitive tennis." if rank <= 3 and tn[0] >= 6 else "Continue for fitness and character; keep the top-ranked fields open as well."),
             f"टेनिस उसके लिए {len(fs)} में से <b>#{rank}</b> क्षेत्र है (अंक {tn[0]}/10)। " + ("गंभीरता से जारी रखें – कुंडली प्रतिस्पर्धी टेनिस का समर्थन करती है।" if rank <= 3 and tn[0] >= 6 else "फ़िटनेस व चरित्र हेतु जारी रखें; ऊपर के क्षेत्र भी खुले रखें।"))

# ---- dasha windows for sport & talent (to age ~30) ----
SPORT_LORDS = {"Ma", "Su", E.lord[3], E.lord[6], E.lord[10], E.lord[11], E.lord[5]}
drows = []
for md, a, b, ads in c.dashas(2, bd.year + 32):
    if b < NOW: continue
    for ad, x, y_, _ in ads:
        if y_ < NOW or x.year > bd.year + 30: continue
        q = E.period_quality(md, ad)
        tn_ = q[0] if isinstance(q, tuple) else q
        boost = ad in SPORT_LORDS or md in SPORT_LORDS
        tag = G if tn_ == "G" and boost else R if tn_ == "R" else A if tn_ == "A" or not boost else G
        age_a = max(0, x.year - bd.year)
        drows.append([tag, f"{MY(max(x, NOW))} – {MY(y_)}", f"{P(md)}–{P(ad)}", t(f"age {age_a}–{y_.year - bd.year}", f"आयु {age_a}–{y_.year - bd.year}")])
drows = drows[:9]
mds = [(md, a, b) for md, a, b, _ in c.dashas(1, bd.year + 40) if b > NOW][:3]
mdline = " · ".join(f"{P(m)} {a.year}–{b.year}" for m, a, b in mds)
nxt = mds[1][0] if len(mds) > 1 else mds[0][0]
nxt_txt = t(f"The next Mahadasha, {PNAME[nxt][0]} ({mds[1][1].year}–{mds[1][2].year}, age {mds[1][1].year-bd.year}–{mds[1][2].year-bd.year}), is {PNAME[nxt][0]} in the {H(c.house[nxt])}, functionally {E.functional(nxt)} – "
            + ("this is the main window for his sporting/career peak." if E.functional(nxt) in ("yogakaraka", "benefic") or c.house[nxt] in (1, 5, 9, 10, 11) else "steady effort brings results."),
            f"अगली महादशा {PNAME[nxt][1]} ({mds[1][1].year}–{mds[1][2].year}, आयु {mds[1][1].year-bd.year}–{mds[1][2].year-bd.year}): {PNAME[nxt][1]} {c.house[nxt]}वें भाव में – "
            + ("खेल/करियर शिखर का मुख्य समय।" if E.functional(nxt) in ("yogakaraka", "benefic") or c.house[nxt] in (1, 5, 9, 10, 11) else "निरंतर प्रयास से परिणाम।")) if len(mds) > 1 else ""

page(h1("Sports, Talent & Future Fields", "खेल, प्रतिभा एवं भविष्य के क्षेत्र", "Chapter 3 · Tennis outlook, other sports, acting and more – each with its chart reason", "अध्याय 3 · टेनिस, अन्य खेल, अभिनय आदि – हर एक का कुंडली कारण")
     + table(frows, head=["", t("Field", "क्षेत्र"), t("Score", "अंक"), t("Main chart reasons", "मुख्य कुंडली कारण")], cls="tight")
     + '<div class="grid2"><div>' + box(t("Tennis outlook", "टेनिस भविष्य"), ul(tpts) + f"<p>{tverdict} " + t("Let him try 2 of the top fields alongside tennis until age 10–12, then narrow down.", "10–12 वर्ष तक टेनिस के साथ ऊपर के 2 क्षेत्र भी आज़माने दें, फिर चुनें।") + "</p>")
     + '</div><div>' + box(t("Sport & talent windows", "खेल एवं प्रतिभा अवधि"), f'<p class="note">{mdline}</p>' + table(drows, cls="tight") + f'<p class="note">{nxt_txt}</p>')
     + box(t("For parents", "माता-पिता हेतु"), ul([t("Tuesday: Hanuman Chalisa together before practice (Mars – stamina, courage).", "मंगलवार: अभ्यास से पहले साथ में हनुमान चालीसा (मंगल – सहनशक्ति, साहस)।"),
        t("Praise effort, not only results – it protects confidence through losses.", "केवल परिणाम नहीं, प्रयास की प्रशंसा करें – हार में भी आत्मविश्वास बना रहता है।")]), "ind")
     + '</div></div>'
     + f'<p class="note">{t("Scores come from planet strength in D1 and D10 plus support from the 3rd, 5th, 6th, 10th and 11th houses. They show natural inclination; coaching, practice and health decide results.", "अंक D1 व D10 में ग्रह बल तथा 3, 5, 6, 10, 11 भावों के सहयोग से हैं। ये स्वाभाविक रुझान दिखाते हैं; परिणाम प्रशिक्षण, अभ्यास और स्वास्थ्य से तय होते हैं।")}</p>')

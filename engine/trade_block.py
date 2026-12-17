# Trader mode: speculation analysis for the wealth page (exec'd in build_client namespace).
# Classical/KP basis: 5th = speculation; 8th = sudden gain/loss; 11th = gains; 12th = loss; Rahu = speculation, foreign/forex;
# Mercury = trading, calculation; Moon = mind under pressure. KP: 5th cusp sub-lord signifying 2/5/11 promises gains, 8/12 losses.
import engine.engine as _EM
_save = _EM.KP_EVENTS
_EM.KP_EVENTS = [("spec", ("Speculation", "सट्टा"), 5, [2, 5, 11], [8, 12])]
kspec = E.kp()[0][0]
_EM.KP_EVENTS = _save
L5, L8, L11, L12 = E.lord[5], E.lord[8], E.lord[11], E.lord[12]
def pl(p): return t(f"{PNAME[p][0]} in the {H(c.house[p])} ({E.strength_note(p)}/10)", f"{PNAME[p][1]} {c.house[p]}वें भाव में ({E.strength_note(p)}/10)")
tpts = [t(f"<b>5th lord (speculation):</b> ", "<b>पंचमेश (सट्टा):</b> ") + pl(L5),
        t(f"<b>11th lord (gains):</b> ", "<b>एकादशेश (लाभ):</b> ") + pl(L11),
        t(f"<b>8th lord (sudden gain/loss):</b> ", "<b>अष्टमेश (अचानक लाभ/हानि):</b> ") + pl(L8),
        t("<b>Rahu (speculation, forex):</b> ", "<b>राहु (सट्टा, फ़ॉरेक्स):</b> ") + pl("Ra") + t(" – favourable for trading" if c.house["Ra"] in (3, 6, 10, 11, 5) else " – keep strict risk limits", " – ट्रेडिंग हेतु अनुकूल" if c.house["Ra"] in (3, 6, 10, 11, 5) else " – सख़्त जोखिम सीमा रखें"),
        t("<b>Mercury (analysis) & Moon (nerves):</b> ", "<b>बुध (विश्लेषण) व चंद्र (मन):</b> ") + f"{E.strength_note('Me')}/10 · {E.strength_note('Mo')}/10",
        t(f"<b>KP 5th cusp sub-lord {PNAME[kspec['csl']][0]}</b> signifies houses {', '.join(map(str, kspec['sig']))}: ", f"<b>KP पंचम कस्प उप-स्वामी {PNAME[kspec['csl']][1]}</b> भाव {', '.join(map(str, kspec['sig']))} दर्शाता है: ")
        + t(["speculation tends to lose – trade small, prefer investing", "mixed – profits need strict discipline", "speculative gains are promised"][["R", "A", "G"].index(kspec["tone"])],
            ["सट्टे में हानि की प्रवृत्ति – छोटा ट्रेड, निवेश बेहतर", "मिश्रित – अनुशासन से लाभ", "सट्टा लाभ का वादा"][["R", "A", "G"].index(kspec["tone"])])]
GOODL = {L5, L11, E.lord[2], E.lord[9]}; BADL = {L8, L12, "Ra", "Ke"} - {L5, L11, E.lord[1], E.lord[9]}
twin = []
for f in FC:
    lords = {f["ad"], f["pd"]}
    if f["tone"] == "R" or (f["tone"] == "A" and lords <= BADL) or f["rahu_moon"]:
        tag, txt = R, t("Trade lighter – half size, tight stop-loss", "हल्का ट्रेड – आधा आकार, सख़्त स्टॉप-लॉस")
    elif f["tone"] == "G" and lords & GOODL:
        tag, txt = G, t("Favourable – normal size, follow the plan", "अनुकूल – सामान्य आकार, योजना अनुसार")
    else:
        tag, txt = A, t("Normal care", "सामान्य सावधानी")
    twin.append([tag, f'{MY(max(f["start"], NOW))} – {MY(f["end"])}', f'{P(f["ad"])}–{P(f["pd"])}', txt])
twin = twin[:9]
trade_box = box(t("Trading & speculation (5th, 8th, 11th, Rahu, Mercury)", "ट्रेडिंग एवं सट्टा (5, 8, 11 भाव, राहु, बुध)"), ul(tpts)
    + "<ol>" + "".join(f"<li>{x}</li>" for x in [t("Risk at most 1–2% of capital per trade; always place a stop-loss.", "प्रति ट्रेड पूँजी का अधिकतम 1–2% जोखिम; हमेशा स्टॉप-लॉस।"),
        t("In red windows halve position size; avoid new strategies and leverage.", "लाल अवधि में आधा आकार; नई रणनीति व लीवरेज से बचें।"),
        t("Keep a trade journal; stop for the day after 2 losing trades.", "ट्रेड जर्नल रखें; 2 हानि वाले ट्रेड के बाद उस दिन बंद।")]) + "</ol>")

# ===== Page 1: Front cover =====
pages.append(f'''<section class="page cover">
<img class="seal" src="file://{LOGO}D_seal_loshu_full_transparent.png">
<div class="ttl"><div class="big">{t("BHAGYA DARPAN","भाग्य दर्पण")}</div>
<div class="tag">{t("Your Astro-Numerology Life Blueprint 2027–2029","आपका ज्योतिष-अंकशास्त्र जीवन ब्लूप्रिंट 2027–2029")}</div></div>
<div class="client"><div class="orn">✦ ✦ ✦</div><div class="nm">{t("Prepared for Dhruv Chauhan","ध्रुव चौहान के लिए तैयार")}</div>
<div class="dt">{t("03 April 1994 · 12:28 PM IST · Valsad, Gujarat","03 अप्रैल 1994 · दोपहर 12:28 IST · वलसाड, गुजरात")}</div></div>
<div class="contact"><div class="by">Dhruv Chaauhan</div><div class="ph">☎ 8487045673</div></div>
</section>''')
pn[0] += 1

# ===== Page 2: Personal details + how to read + contents =====
details = table([
 [t("Full name","पूरा नाम"), t("Dhruv Chauhan (in use: Dhruv Chaauhan)","ध्रुव चौहान (प्रयोग में: Dhruv Chaauhan)")],
 [t("Birth","जन्म"), t("Sunday, 03 Apr 1994, 12:28 PM IST","रविवार, 03 अप्रैल 1994, दोपहर 12:28 IST")],
 [t("Place","स्थान"), t("Valsad, Gujarat (20.61° N, 72.93° E)","वलसाड, गुजरात (20.61° उ, 72.93° पू)")],
 [t("Lagna (Ascendant)","लग्न"), t("Gemini 22°35' · Punarvasu-1","मिथुन 22°35' · पुनर्वसु-1")],
 [t("Moon sign · Nakshatra","राशि · नक्षत्र"), t("Sagittarius · Purva Ashadha-3","धनु · पूर्वाषाढ़ा-3")],
 [t("Sun sign (sidereal)","सूर्य राशि"), t("Pisces 19°31'","मीन 19°31'")],
 [t("Current dasha","वर्तमान दशा"), t("Rahu – Rahu (to 22 Jul 2027)","राहु – राहु (22 जुलाई 2027 तक)")],
 [t("Moolank · Bhagyank · Kua","मूलांक · भाग्यांक · कुआ"), "3 · 3 · 6"],
 [t("Name number (Chaldean)","नामांक (कैल्डियन)"), t("Dhruv Chaauhan = 50/5 (Mercury)","Dhruv Chaauhan = 50/5 (बुध)")],
 [t("Lucky · Neutral · Avoid","शुभ · तटस्थ · अशुभ"), "1, 2, 3, 5 · 4, 7, 8, 9 · 6"],
], cls="kv")
contents = table([[str(i+4) if False else n, c] for n,c in [
 ("3", t("Your life at a glance","एक नज़र में आपका जीवन")),("4–8", t("Vedic Astrology Master Report","वैदिक ज्योतिष मास्टर रिपोर्ट")),
 ("9", t("Career Success Blueprint","करियर सफलता ब्लूप्रिंट")),("10", t("Wealth & Debt-Free Master Plan","धन एवं ऋण-मुक्ति योजना")),
 ("11", t("Health & Lifestyle Guide","स्वास्थ्य एवं जीवनशैली")),("12–15", t("Chaldean Numerology & Lo Shu Grid","कैल्डियन अंकशास्त्र एवं लो-शू ग्रिड")),
 ("16–18", t("Mantras, Yantras, Rudraksha & Gemstones","मंत्र, यंत्र, रुद्राक्ष एवं रत्न")),("19", t("Lal Kitab Remedies","लाल किताब उपाय")),
 ("20", t("Vastu Master Guide","वास्तु मार्गदर्शिका")),
 ("21", t("2027–2029 Life Roadmap","2027–2029 जीवन रोडमैप")),("22", t("Success Planner & Journal","सफलता प्लानर एवं जर्नल"))]],
 head=[t("Page","पृष्ठ"), t("Chapter","अध्याय")])
how = t("<p>Every statement in this report shows its reason from your chart or numbers. Calculations use the Swiss-ephemeris standard with Lahiri ayanamsa and are exact; interpretations are traditional guidance, not guarantees. <b>Green</b> = favourable, <b>amber</b> = mixed, <b>red</b> = take care.</p>",
        "<p>इस रिपोर्ट का हर कथन आपकी कुंडली या अंकों के कारण के साथ दिया गया है। गणना लाहिरी अयनांश के साथ सटीक है; फलादेश पारंपरिक मार्गदर्शन है, गारंटी नहीं। <b>हरा</b> = शुभ, <b>पीला</b> = मिश्रित, <b>लाल</b> = सावधानी।</p>")
page(h1("Personal Details","व्यक्तिगत विवरण", "Birth data entered once · used in every chapter", "एक बार दर्ज जन्म विवरण · हर अध्याय में प्रयोग")
     + f'<div class="grid2"><div>{details}{box(t("How to read your report","रिपोर्ट कैसे पढ़ें"), how)}</div><div>{contents}</div></div>')

# ===== Page 3: Summary =====
summ = f'''<div class="grid2">
{box(t("Your top 3 strengths","आपकी 3 प्रमुख शक्तियाँ"), ul([
 t("<b>Bhagya yoga:</b> Lagna lord Mercury sits with 9th lord Saturn (own sign) in the 9th house – luck through knowledge, guidance and dharma.","<b>भाग्य योग:</b> लग्नेश बुध, स्वराशि नवमेश शनि के साथ नवम भाव में – ज्ञान, मार्गदर्शन व धर्म से भाग्य।"),
 t("<b>Sun in the 10th with directional strength:</b> natural authority, leadership and recognition at work.","<b>दशम भाव में दिग्बली सूर्य:</b> कार्यक्षेत्र में स्वाभाविक अधिकार, नेतृत्व और मान।"),
 t("<b>Jupiter in the 5th aspects Lagna, 9th and 11th:</b> protection, wise counsel and steady gains.","<b>पंचम गुरु की दृष्टि लग्न, नवम व एकादश पर:</b> सुरक्षा, विवेक और स्थिर लाभ।")]))}
{box(t("Your top 3 challenges","आपकी 3 प्रमुख चुनौतियाँ"), ul([
 t("<b>Rahu Mahadasha (2024–2042) with Rahu in the 6th:</b> strong in competition, but loans and routine need discipline.","<b>राहु महादशा (2024–2042), राहु षष्ठ भाव में:</b> प्रतिस्पर्धा में बल, पर ऋण और दिनचर्या में अनुशासन ज़रूरी।"),
 t("<b>Mars with Saturn in the 9th:</b> impatience vs. delay – results come after persistence.","<b>नवम में मंगल-शनि:</b> जल्दबाज़ी बनाम विलंब – निरंतरता से ही फल।"),
 t("<b>Action plane empty in Lo Shu (2, 6, 7 missing):</b> plans can stay in the mind – convert ideas into dated tasks.","<b>लो-शू में कर्म-रेखा खाली (2, 6, 7 अनुपस्थित):</b> योजनाएँ मन में रह सकती हैं – विचारों को तारीख़ वाले कार्यों में बदलें।")]))}
</div>
{box(t("3 most important remedies","3 सबसे महत्वपूर्ण उपाय"), ul([
 t("<b>Emerald (Panna)</b> for Lagna lord Mercury – gold, little finger, Wednesday (page 16).","<b>पन्ना</b> लग्नेश बुध हेतु – सोना, कनिष्ठा, बुधवार (पृष्ठ 16)।"),
 t("<b>Rahu mantra</b> ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः – 108 times daily through the Rahu–Rahu period, plus feeding dogs on Saturdays.","<b>राहु मंत्र</b> ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः – राहु-राहु काल में प्रतिदिन 108 बार, शनिवार को श्वानों को भोजन।"),
 t("<b>Rin Mochan Hanuman yantra</b> + written debt plan on every Tuesday (page 10, 17).","<b>ऋण मोचन हनुमान यंत्र</b> + हर मंगलवार लिखित ऋण-योजना (पृष्ठ 10, 17)।")]), "ind")}
{box(t("Next key dates","अगली मुख्य तिथियाँ"), table([
 [G, "3 Jun 2027", t("Saturn enters Aries – your 11th house of gains","शनि मेष में – आपका लाभ भाव (11वाँ)")],
 [G, "22 Jul 2027", t("Rahu–Jupiter period begins (to 14 Dec 2029): growth chapter","राहु-गुरु अंतर्दशा आरंभ (14 दिसंबर 2029 तक): उन्नति का अध्याय")],
 [R, "24 Jun 2028", t("Rahu moves over your Moon sign for 18 months – guard peace of mind","राहु 18 माह आपकी चंद्र राशि पर – मानसिक शांति का ध्यान")]]))}
<p class="note">{t("Personal Years: 2027 = 9 (completion), 2028 = 1 (new beginning), 2029 = 2 (partnerships).","व्यक्तिगत वर्ष: 2027 = 9 (पूर्णता), 2028 = 1 (नई शुरुआत), 2029 = 2 (साझेदारी)।")}</p>'''
page(h1("Your Life at a Glance","एक नज़र में आपका जीवन","One-page summary · Gemini Lagna · Moolank 3","एक पृष्ठ सार · मिथुन लग्न · मूलांक 3") + summ)

# ===== Page 4: Charts D1 D9 + master table =====
mt = table([
 [t("Lagna","लग्न"),t("Gemini","मिथुन"),"22°35'","1",t("Punarvasu-1","पुनर्वसु-1"),"",t("Cancer","कर्क"),t("Aquarius","कुंभ")],
 [t("Sun","सूर्य"),t("Pisces","मीन"),"19°31'","10",t("Revati-1","रेवती-1"),"",t("Leo","सिंह"),t("Cancer","कर्क")],
 [t("Moon","चंद्र"),t("Sagittarius","धनु"),"21°35'","7",t("P.Ashadha-3","पू.षाढ़ा-3"),"",t("Cancer","कर्क"),t("Leo","सिंह")],
 [t("Mars","मंगल"),t("Aquarius","कुंभ"),"27°17'","9",t("P.Bhadra-3","पू.भाद्र-3"),"",t("Cancer","कर्क"),t("Libra","तुला")],
 [t("Mercury","बुध"),t("Aquarius","कुंभ"),"26°08'","9",t("P.Bhadra-2","पू.भाद्र-2"),"",t("Cancer","कर्क"),t("Libra","तुला")],
 [t("Jupiter","गुरु"),t("Libra","तुला"),"19°10'","5",t("Swati-4","स्वाति-4"),"R",t("Cancer","कर्क"),t("Aquarius","कुंभ")],
 [t("Venus","शुक्र"),t("Aries","मेष"),"8°03'","11",t("Ashwini-3","अश्विनी-3"),"",t("Leo","सिंह"),t("Aries","मेष")],
 [t("Saturn","शनि"),t("Aquarius","कुंभ"),"13°47'","9",t("Shatabhisha-3","शतभिषा-3"),"",t("Leo","सिंह"),t("Gemini","मिथुन")],
 [t("Rahu","राहु"),t("Scorpio","वृश्चिक"),"2°25'","6",t("Vishakha-4","विशाखा-4"),"R",t("Cancer","कर्क"),t("Scorpio","वृश्चिक")],
 [t("Ketu","केतु"),t("Taurus","वृषभ"),"2°25'","12",t("Krittika-2","कृत्तिका-2"),"R",t("Cancer","कर्क"),t("Taurus","वृषभ")],
], head=[t("Planet","ग्रह"),t("Sign","राशि"),t("Degree","अंश"),t("House","भाव"),t("Nakshatra","नक्षत्र"),"R",t("D2","होरा D2"),t("D3","द्रेष्काण D3")])

# ===== Page 5: D2/D3 + yogas & doshas =====
d2 = table([[t("Sun hora (Leo) – wealth by own effort","सूर्य होरा (सिंह) – स्व-प्रयास से धन"), t("Sun, Venus, Saturn","सूर्य, शुक्र, शनि")],
            [t("Moon hora (Cancer) – wealth through support, people, family","चंद्र होरा (कर्क) – सहयोग, लोगों व परिवार से धन"), t("Lagna, Moon, Mars, Mercury, Jupiter, Rahu, Ketu","लग्न, चंद्र, मंगल, बुध, गुरु, राहु, केतु")]],
           head=[t("D2 Hora","D2 होरा"), t("Planets","ग्रह")])
yog = yoga_table()
page(h1("Vedic Astrology Master Report","वैदिक ज्योतिष मास्टर रिपोर्ट","Chapter 1 · Birth charts and planetary master table","अध्याय 1 · जन्म कुंडली एवं ग्रह सारणी")
 + f'<div class="grid2">{chart(3, D1, t("Lagna Chart (D1)","लग्न कुंडली (D1)"))}{chart(1, D9, t("Navamsa (D9)","नवांश (D9)"))}</div>'
 + mt + f'<p class="note">{t("Saturn is Vargottama (Aquarius in D1 and D9) – a strong, dependable planet for you. Lagna degrees are birth-time sensitive: 4 minutes of time moves the Lagna by about 1°.","शनि वर्गोत्तम है (D1 और D9 दोनों में कुंभ) – आपके लिए मज़बूत और भरोसेमंद ग्रह। लग्न अंश जन्म-समय पर निर्भर है: 4 मिनट का अंतर लग्न को लगभग 1° बदल देता है।")}</p>')
SN = [("Ari","मेष"),("Tau","वृषभ"),("Gem","मिथुन"),("Can","कर्क"),("Leo","सिंह"),("Vir","कन्या"),("Lib","तुला"),("Sco","वृश्चिक"),("Sag","धनु"),("Cap","मकर"),("Aqu","कुंभ"),("Pis","मीन")]
STRONG = {"Su":[5,1],"Mo":[4,2],"Ma":[1,8,10],"Me":[3,6],"Ju":[9,12,4],"Ve":[2,7,12],"Sa":[10,11,7]}
VN = ["D1","D2","D3","D4","D7","D9","D10","D12"]
def vcell(k, v):
    s = VJ[v][k]; txt = t(*SN[s-1])
    return f"<b>{txt} ★</b>" if s in STRONG.get(k, []) else txt
PL = [("La",t("Lagna","लग्न")),("Su",t("Sun","सूर्य")),("Mo",t("Moon","चंद्र")),("Ma",t("Mars","मंगल")),("Me",t("Mercury","बुध")),("Ju",t("Jupiter","गुरु")),("Ve",t("Venus","शुक्र")),("Sa",t("Saturn","शनि")),("Ra",t("Rahu","राहु")),("Ke",t("Ketu","केतु"))]
cmp_t = table([[nm] + [vcell(k, v) for v in VN] for k, nm in PL], head=[t("Planet","ग्रह")] + VN, cls="cmp")
vt = [("D2", t("Hora","होरा")), ("D3", t("Drekkana","द्रेष्काण")), ("D4", t("Chaturthamsha","चतुर्थांश")), ("D7", t("Saptamsha","सप्तमांश")), ("D10", t("Dashamsha","दशमांश")), ("D12", t("Dwadashamsha","द्वादशांश"))]
vgrid = '<div class="grid3">' + "".join(chart(*vchart(v), f"{n} ({v})") for v, n in vt) + '</div>'
vread = table([
 ["D2 · " + t("Wealth","धन"), t("Sun, Venus, Saturn in Sun hora: self-earned money through career and long work. Other planets in Moon hora: money also flows through clients, people and family support.","सूर्य, शुक्र, शनि सूर्य होरा में: करियर और दीर्घ परिश्रम से स्व-अर्जित धन। शेष ग्रह चंद्र होरा में: ग्राहकों, लोगों और परिवार के सहयोग से भी धन।")],
 ["D3 · " + t("Courage, siblings","पराक्रम, भाई-बहन"), t("Jupiter on the D3 Lagna (Aquarius); Mars and Mercury together in Libra: courage through speech, writing and negotiation, helped by good advisers.","D3 लग्न (कुंभ) पर गुरु; तुला में मंगल-बुध साथ: वाणी, लेखन और बातचीत से पराक्रम, अच्छे सलाहकारों का साथ।")],
 ["D4 · " + t("Home, property","घर, संपत्ति"), t("Lagna Pisces; Mars in its own sign Scorpio with Mercury, and Moon in the D4 4th house: property comes through your own effort and well-researched decisions; a peaceful home matters to you.","लग्न मीन; स्वराशि वृश्चिक में मंगल बुध के साथ, D4 के चतुर्थ में चंद्र: अपने प्रयास और सोच-समझकर लिए निर्णय से संपत्ति; शांत घर आपके लिए महत्वपूर्ण।")],
 ["D7 · " + t("Children, creativity","संतान, सृजन"), t("Lagna Scorpio; Moon exalted in Taurus with Venus; 5th lord Jupiter in the 4th: caring, creative bond with children and happiness at home through them.","लग्न वृश्चिक; वृषभ में उच्च चंद्र शुक्र के साथ; पंचमेश गुरु चतुर्थ में: संतान से स्नेहपूर्ण, रचनात्मक संबंध और घर में सुख।")],
 ["D9 · " + t("Marriage, dharma","विवाह, धर्म"), t("Lagna Aries; Jupiter in its own sign Pisces; Saturn Vargottama; Moon in the D9 7th house: a supportive partner and strong inner faith.","लग्न मेष; स्वराशि मीन में गुरु; शनि वर्गोत्तम; D9 के सप्तम में चंद्र: सहयोगी जीवनसाथी और दृढ़ आस्था।")],
 ["D10 · " + t("Career","करियर"), t("Lagna Capricorn; your D1 Lagna lord Mercury sits in the D10 10th house (Libra); Mars in own sign Scorpio in the 11th: career through communication, analysis, trade and advice, with gains from decisive action.","लग्न मकर; D1 लग्नेश बुध D10 के दशम (तुला) में; स्वराशि वृश्चिक में मंगल एकादश में: संवाद, विश्लेषण, व्यापार और परामर्श से करियर, निर्णायक कार्य से लाभ।")],
 ["D12 · " + t("Parents, lineage","माता-पिता, वंश"), t("Lagna Pisces; Sun (father) in Libra and Moon (mother) in Leo: keep a respectful bond with your father (Surya arghya helps) and seek your mother's blessings regularly.","लग्न मीन; सूर्य (पिता) तुला में, चंद्र (माता) सिंह में: पिता से सम्मानपूर्ण संबंध रखें (सूर्य अर्घ्य सहायक) और नियमित माता का आशीर्वाद लें।")],
], head=[t("Chart","वर्ग"), t("What it shows for you","आपके लिए संकेत")])
page(h1("Divisional Charts (Vargas)","वर्ग कुंडलियाँ (षोडशवर्ग)","Chapter 1 · D1, D2, D3, D4, D7, D9, D10, D12 – charts and placement comparison","अध्याय 1 · D1, D2, D3, D4, D7, D9, D10, D12 – कुंडलियाँ एवं ग्रह-स्थिति तुलना")
 + vgrid + cmp_t + f'<p class="note">{t("★ = planet in its own or exalted sign in that chart. D1 and D9 charts are on the previous page.","★ = उस वर्ग में ग्रह स्वराशि या उच्च राशि में। D1 और D9 कुंडली पिछले पृष्ठ पर।")}</p>')
page(h1("Vargas, Yogas & Doshas","वर्ग विश्लेषण, योग एवं दोष","Chapter 1 · What each divisional chart shows, and what is active","अध्याय 1 · प्रत्येक वर्ग कुंडली का संकेत और सक्रिय योग") + vread + '<div style="height:5mm"></div>' + yog)

# ===== Page 6: Dasha =====
md = table([[t("Venus","शुक्र"),"birth","Nov 2001"],[t("Sun","सूर्य"),"Nov 2001","Nov 2007"],[t("Moon","चंद्र"),"Nov 2007","Nov 2017"],[t("Mars","मंगल"),"Nov 2017","Nov 2024"],
 [f'<b>{t("Rahu (now)","राहु (वर्तमान)")}</b>',"8 Nov 2024","Nov 2042"],[t("Jupiter","गुरु"),"Nov 2042","Nov 2058"],[t("Saturn","शनि"),"Nov 2058","Nov 2077"]],
 head=[t("Mahadasha","महादशा"),t("From","से"),t("To","तक")])
pd_rows = [
 (A,"Rahu","Venus","2 Aug 2026","14 Jan 2027"),(A,"Rahu","Sun","14 Jan 2027","4 Mar 2027"),(A,"Rahu","Moon","4 Mar 2027","25 May 2027"),
 (R,"Rahu","Mars","25 May 2027","22 Jul 2027"),(G,"Jupiter","Jupiter","22 Jul 2027","16 Nov 2027"),(A,"Jupiter","Saturn","16 Nov 2027","2 Apr 2028"),
 (G,"Jupiter","Mercury","2 Apr 2028","5 Aug 2028"),(A,"Jupiter","Ketu","5 Aug 2028","25 Sep 2028"),(G,"Jupiter","Venus","25 Sep 2028","18 Feb 2029"),
 (G,"Jupiter","Sun","18 Feb 2029","3 Apr 2029"),(A,"Jupiter","Moon","3 Apr 2029","15 Jun 2029"),(R,"Jupiter","Mars","15 Jun 2029","5 Aug 2029"),
 (A,"Jupiter","Rahu","5 Aug 2029","14 Dec 2029"),(A,"Saturn","Saturn","14 Dec 2029","28 May 2030")]
PN = {"Rahu":"राहु","Venus":"शुक्र","Sun":"सूर्य","Moon":"चंद्र","Mars":"मंगल","Jupiter":"गुरु","Saturn":"शनि","Mercury":"बुध","Ketu":"केतु"}
pdt = pd_table(dt.datetime(2026, 12, 16), dt.datetime(2030, 1, 1))
page(h1("Complete Dasha Timeline","सम्पूर्ण दशा क्रम","Chapter 1 · Vimshottari Mahadasha → Antardasha → Pratyantardasha","अध्याय 1 · विंशोत्तरी महादशा → अंतर्दशा → प्रत्यंतर दशा")
 + f'<div class="grid2"><div>{md}' + box(t("Rahu Mahadasha 2024–2042","राहु महादशा 2024–2042"), t("<p>Rahu sits in the 6th (Scorpio) – a classic placement for beating competition, handling service, technology and large organisations. Its dispositor Mars is in the 9th with Mercury and Saturn, so this long period rewards learning, guidance work and disciplined effort. The 6th also rules loans: keep borrowing planned, never impulsive.</p>","<p>राहु षष्ठ भाव (वृश्चिक) में – प्रतिस्पर्धा जीतने, सेवा, तकनीक और बड़े संस्थानों के लिए उत्तम स्थिति। राशि-स्वामी मंगल नवम में बुध-शनि के साथ, अतः यह लंबा काल ज्ञान, मार्गदर्शन-कार्य और अनुशासित परिश्रम का फल देता है। षष्ठ भाव ऋण का भी है: उधार योजनाबद्ध हो, आवेग में नहीं।</p>"))
 + box(t("Rahu–Jupiter 2027–2029","राहु-गुरु 2027–2029"), t("<p>Jupiter is your 7th and 10th lord placed in the 5th, aspecting Lagna, 9th and 11th. From 22 Jul 2027 expect growth in career, partnerships and advisory roles.</p>","<p>गुरु आपके सप्तम व दशम भाव के स्वामी होकर पंचम में, लग्न-नवम-एकादश पर दृष्टि। 22 जुलाई 2027 से करियर, साझेदारी और परामर्श-भूमिका में उन्नति।</p>"), "ind")
 + f'</div><div>{pdt}<p class="note">{t("Dates use the 365.24-day year; other software may differ by 1–3 days.","तिथियाँ 365.24 दिन के वर्ष से; अन्य सॉफ़्टवेयर में 1–3 दिन का अंतर संभव।")}</p></div></div>')

# ===== Classical deep analysis (engine) =====
page(h1("Classical Deep Analysis","शास्त्रीय गहन विश्लेषण","Chapter 1 · House lords (BPHS) · KP event promise · Ashtakavarga strength","अध्याय 1 · भावेश फल (बृहत् पाराशर) · KP घटना-वादा · अष्टकवर्ग बल")
 + bhavesh_table()
 + '<div class="grid2"><div>' + box(t("KP: is the event promised?","KP: क्या घटना का वादा है?"), kp_table() + f'<p class="note">{t("Cuspal sub lord (Placidus, KP ayanamsa) signifying the event houses promises it; timing comes from the dasha of its significators.","भाव का उप-स्वामी (प्लेसिडस, KP अयनांश) यदि घटना-भावों का कारक हो तो घटना का वादा है; समय उसके कारक ग्रहों की दशा से।")}</p>')
 + '</div><div>' + box(t("Planet strength & role","ग्रह बल एवं भूमिका"), strength_table() + sav_strip() + f'<p class="note">{t("SAV = Sarvashtakavarga bindus per house (avg 28). 30+ strong, under 25 needs support; transits through strong houses give better results.","SAV = प्रति भाव सर्वाष्टकवर्ग बिंदु (औसत 28)। 30+ बलवान, 25 से कम को सहारा चाहिए; बलवान भाव से गोचर बेहतर फल देता है।")}</p>')
 + '</div></div>')

# ===== Page 7: Career =====
page(h1("Career Success Blueprint","करियर सफलता ब्लूप्रिंट","Chapter 3 · 10th house Pisces with Sun · 10th lord Jupiter in 5th","अध्याय 3 · दशम भाव मीन में सूर्य · दशमेश गुरु पंचम में")
 + '<div class="grid2">' + box(t("What your chart says","आपकी कुंडली क्या कहती है"), ul([
   t("Sun in the 10th with directional strength: you are seen as a leader; management and authority roles suit you.","दशम में दिग्बली सूर्य: लोग आपको नेता मानते हैं; प्रबंधन और अधिकार वाली भूमिकाएँ उपयुक्त।"),
   t("10th lord Jupiter in the 5th: income from advice, teaching, counselling, finance and astrology/numerology consulting.","दशमेश गुरु पंचम में: सलाह, शिक्षण, परामर्श, वित्त और ज्योतिष/अंकशास्त्र परामर्श से आय।"),
   t("Lagna lord Mercury in the 9th: communication, sales, writing, publishing and digital content are natural strengths.","लग्नेश बुध नवम में: संवाद, बिक्री, लेखन, प्रकाशन और डिजिटल कंटेंट स्वाभाविक शक्तियाँ।"),
   t("Rahu in the 6th: you win in competitive, target-driven environments and large organisations.","षष्ठ राहु: प्रतिस्पर्धी, लक्ष्य-आधारित वातावरण और बड़े संस्थानों में विजय।")]))
 + box(t("Best-fit fields","उपयुक्त क्षेत्र"), "".join(f'<span class="pill">{x}</span>' for x in [t(*p) for p in [("Sales leadership","सेल्स नेतृत्व"),("Business development","बिज़नेस डेवलपमेंट"),("Consulting & advisory","परामर्श"),("Astro-numerology practice","ज्योतिष-अंकशास्त्र अभ्यास"),("Teaching & training","शिक्षण-प्रशिक्षण"),("YouTube / digital media","यूट्यूब / डिजिटल मीडिया"),("Finance & insurance","वित्त एवं बीमा")]])
   + t("<p style='margin-top:2mm'><b>Job vs business:</b> run both – a stable role through Rahu–Rahu, and grow your consulting brand from Jul 2027 when Jupiter's period starts.</p>","<p style='margin-top:2mm'><b>नौकरी बनाम व्यवसाय:</b> दोनों – राहु-राहु काल में स्थिर नौकरी, और जुलाई 2027 से गुरु की अंतर्दशा में अपना परामर्श ब्रांड बढ़ाएँ।</p>"))
 + '</div><div>' + table([
   [A, "Jan – May 2027", t("Saturn in 10th: heavy workload, prove yourself; avoid job change in anger","दशम में शनि: भारी कार्यभार; क्रोध में नौकरी न बदलें")],
   [G, "Jun – Oct 2027", t("Saturn enters 11th + Jupiter period: promotion, incentives, new clients","शनि एकादश में + गुरु दशा: पदोन्नति, इन्सेंटिव, नए ग्राहक")],
   [A, "Nov 2027 – Feb 2028", t("Saturn briefly back in 10th: consolidate, finish pending targets","शनि पुनः दशम में: लंबित लक्ष्य पूरे करें")],
   [G, "Apr – Aug 2028", t("Jupiter–Mercury (Lagna lord): best window to launch, publish, sign deals","गुरु-बुध (लग्नेश): लॉन्च, प्रकाशन, अनुबंध का श्रेष्ठ समय")],
   [G, "Dec 2028 – 2029", t("Jupiter transits your 5th: teaching, courses, brand growth","गुरु का पंचम गोचर: कोर्स, शिक्षण, ब्रांड वृद्धि")],
  ], head=["", t("Window","अवधि"), t("Career focus","करियर फोकस")])
 + box(t("Career remedies","करियर उपाय"), ul([t("Offer water to the rising Sun daily (strengthens 10th-house Sun).","प्रतिदिन उगते सूर्य को अर्घ्य (दशम सूर्य को बल)।"),
   t("Thursday: respect teachers/mentors, donate yellow lentils (10th lord Jupiter).","गुरुवार: गुरुजनों का सम्मान, चने की दाल का दान (दशमेश गुरु)।"),
   t("Wednesday: wear green, start important proposals (Lagna lord Mercury).","बुधवार: हरा पहनें, महत्वपूर्ण प्रस्ताव शुरू करें (लग्नेश बुध)।"),
   t("Switch words before work: REACH – SUCCESS – DONE – CHARM – TOGETHER – DIVINE.","काम से पहले स्विच वर्ड्स: REACH – SUCCESS – DONE – CHARM – TOGETHER – DIVINE।")]))
 + '</div></div>')

# ===== Page 8: Wealth & Debt =====
page(h1("Wealth & Debt-Free Master Plan","धन एवं ऋण-मुक्ति मास्टर योजना","Chapter 4 · 2nd lord Moon in 7th · 5th lord Venus in 11th · Rahu in 6th","अध्याय 4 · द्वितीयेश चंद्र सप्तम में · पंचमेश शुक्र एकादश में · षष्ठ में राहु")
 + '<div class="grid2">' + box(t("Your money pattern","आपका धन-स्वभाव"), ul([
   t("<b>Income:</b> 2nd lord Moon in the 7th – money comes through clients, partners and public dealing.","<b>आय:</b> द्वितीयेश चंद्र सप्तम में – ग्राहकों, साझेदारों और जन-व्यवहार से धन।"),
   t("<b>Gains:</b> Venus (5th lord) in the 11th forms Dhana yoga – creative skills, advice and network bring gains.","<b>लाभ:</b> पंचमेश शुक्र एकादश में धन योग – रचनात्मकता, सलाह और नेटवर्क से लाभ।"),
   t("<b>Debt trigger:</b> Rahu in the 6th during Rahu Mahadasha – easy credit, EMIs and lending to others can grow quietly.","<b>ऋण कारण:</b> राहु महादशा में षष्ठ राहु – आसान क्रेडिट, EMI और दूसरों को उधार चुपचाप बढ़ सकते हैं।"),
   t("<b>Savings:</b> 11th lord Mars with Saturn – wealth builds slowly and steadily, not through speculation.","<b>बचत:</b> एकादशेश मंगल शनि के साथ – धन धीरे-धीरे स्थिरता से, सट्टे से नहीं।")]))
 + box(t("Money calendar","धन कैलेंडर"), table([
   [R, "May – Jul 2027", t("No new loans; no lending (Rahu–Mars)","नया ऋण/उधार नहीं (राहु-मंगल)")],
   [G, "Jun 2027 onward", t("Saturn in 11th: steady rise in income","एकादश शनि: आय में स्थिर वृद्धि")],
   [G, "Sep 2028 – Feb 2029", t("Jupiter–Venus: best period to clear debt and save","गुरु-शुक्र: ऋण चुकाने व बचत का श्रेष्ठ समय")],
   [A, "Aug – Oct 2029", t("Saturn in 12th briefly: control expenses","शनि थोड़े समय द्वादश में: खर्च नियंत्रित")]]))
 + '</div><div>' + box(t("Debt-free action plan","ऋण-मुक्ति कार्य योजना"), "<ol>" + "".join(f"<li>{x}</li>" for x in [
   t("List every loan with interest rate on the 1st of each month.","हर माह की 1 तारीख़ को सभी ऋणों की ब्याज दर सहित सूची बनाएँ।"),
   t("Pay the highest-interest loan first; minimum on the rest.","सबसे अधिक ब्याज वाला ऋण पहले; बाकी पर न्यूनतम।"),
   t("Make extra repayments on Tuesdays (Mangal – Rin Mochan day).","अतिरिक्त भुगतान मंगलवार को करें (ऋण मोचन दिवस)।"),
   t("Save 10% of every income on Thursday or Friday before spending.","हर आय का 10% गुरुवार/शुक्रवार को खर्च से पहले बचाएँ।"),
   t("No new EMI unless it earns income.","नई EMI तभी जब वह आय बढ़ाए।")]) + "</ol>")
 + box(t("Wealth remedies","धन उपाय"), ul([
   t("Rin Mochan Hanuman yantra + Hanuman Chalisa every Tuesday.","ऋण मोचन हनुमान यंत्र + हर मंगलवार हनुमान चालीसा।"),
   t("Kuber yantra in the North of home/office; keep North clean and green.","कुबेर यंत्र घर/ऑफ़िस के उत्तर में; उत्तर दिशा साफ़ व हरी रखें।"),
   t("Friday: white sweets to girls/cows; Lakshmi pooja on Purnima.","शुक्रवार: कन्याओं/गायों को सफ़ेद मिठाई; पूर्णिमा पर लक्ष्मी पूजा।"),
   t("Switch words daily: COUNT – FIND – DIVINE – RICH – SAVE – GOLD.","प्रतिदिन स्विच वर्ड्स: COUNT – FIND – DIVINE – RICH – SAVE – GOLD।")]), "ind")
 + '</div>' + f'<p class="note">{t("Guidance only: for loans and investments consult a qualified financial adviser.","केवल मार्गदर्शन: ऋण व निवेश हेतु योग्य वित्तीय सलाहकार से परामर्श लें।")}</p>')

# ===== Page 9: Health =====
page(h1("Health & Lifestyle Guide","स्वास्थ्य एवं जीवनशैली मार्गदर्शिका","Chapter 5 · Gemini Lagna · Rahu in 6th · Moon in 7th","अध्याय 5 · मिथुन लग्न · षष्ठ राहु · सप्तम चंद्र")
 + '<div class="grid2">' + box(t("Areas to protect","सावधानी के क्षेत्र"), ul([
   t("Gemini Lagna: nervous system, lungs, shoulders, arms – stress shows as restlessness and poor sleep.","मिथुन लग्न: स्नायु तंत्र, फेफड़े, कंधे, भुजाएँ – तनाव बेचैनी और नींद की कमी के रूप में।"),
   t("Rahu in the 6th: irregular eating, digestion and lifestyle habits need watching in Rahu Mahadasha.","षष्ठ राहु: राहु महादशा में अनियमित भोजन, पाचन व आदतों पर ध्यान।"),
   t("Mars with Saturn: blood pressure, heat and muscle strain when rushed.","मंगल-शनि: जल्दबाज़ी में रक्तचाप, गर्मी और मांसपेशी खिंचाव।")]))
 + box(t("Caution windows","सावधानी अवधि"), table([[R,"25 May – 22 Jul 2027",t("Rahu–Mars: avoid rash driving, anger, heat","राहु-मंगल: तेज़ ड्राइविंग, क्रोध, गर्मी से बचें")],
   [A,"Jun 2028 – Dec 2029",t("Rahu over natal Moon: sleep, anxiety","राहु चंद्र पर: नींद, चिंता")],[R,"15 Jun – 5 Aug 2029",t("Jupiter–Mars: routine check-up","गुरु-मंगल: नियमित जाँच")]]))
 + '</div><div>' + box(t("Daily routine (Dinacharya)","दिनचर्या"), ul([
   t("Wake before 6 AM; 10 minutes Anulom-Vilom + Bhramari (calms Mercury and Rahu).","सुबह 6 से पहले उठें; 10 मिनट अनुलोम-विलोम + भ्रामरी (बुध व राहु शांत)।"),
   t("30–40 minutes brisk walk; strength training 3 days a week.","30–40 मिनट तेज़ चाल; सप्ताह में 3 दिन शक्ति व्यायाम।"),
   t("Fixed meal times; light dinner before 8:30 PM; less fried and processed food.","भोजन का निश्चित समय; रात 8:30 से पहले हल्का भोजन; तला व प्रोसेस्ड कम।"),
   t("Screens off 30 minutes before sleep; 7 hours of sleep.","सोने से 30 मिनट पहले स्क्रीन बंद; 7 घंटे नींद।"),
   t("Yoga: Surya Namaskar, Bhujangasana, Vajrasana after meals.","योग: सूर्य नमस्कार, भुजंगासन, भोजन के बाद वज्रासन।")]))
 + box(t("Supportive practices","सहायक अभ्यास"), ul([t("Mahamrityunjaya mantra 11 times each morning.","प्रतिदिन सुबह 11 बार महामृत्युंजय मंत्र।"),
   t("Switch words: DIVINE – HEAL – REGENERATE – TOGETHER – BODY; for stress: CALM – PEACE – RELAX – DIVINE.","स्विच वर्ड्स: DIVINE – HEAL – REGENERATE – TOGETHER – BODY; तनाव में: CALM – PEACE – RELAX – DIVINE।")]), "ind")
 + '</div>' + f'<p class="note">{t("This chapter is traditional guidance and does not replace a doctor. Continue any treatment and regular check-ups advised by your physician.","यह अध्याय पारंपरिक मार्गदर्शन है, चिकित्सक का विकल्प नहीं। डॉक्टर द्वारा बताया उपचार व जाँच जारी रखें।")}</p>')

# ===== Page 10: Chaldean name =====
names = table([
 [t("Spelling","वर्तनी"),"Dhruv Chauhan","<b>Dhruv Chaauhan</b>","Dhruv Chauuhan","Dhruva Chauhaan"],
 [t("First name","पहला नाम"),"23/5","23/5","23/5","24/6"],
 [t("Full name compound","पूर्ण नामांक"),"49/4","<b>50/5</b>","55/1","51/6"],
 [t("Ruling planet","स्वामी ग्रह"),t("Rahu","राहु"),t("Mercury","बुध"),t("Sun","सूर्य"),t("Venus","शुक्र")],
 [t("With Moolank 3","मूलांक 3 से"),t("Neutral","तटस्थ"),t("Friendly","मित्र"),t("Friendly","मित्र"),t("Unfriendly","शत्रु")],
 [t("With Lagna lord Mercury","लग्नेश बुध से"),"–",t("Same planet ✓","वही ग्रह ✓"),t("Neutral","तटस्थ"),"–"],
 [t("Score / verdict","अंक / निर्णय"),"5/10",f'<b>9/10 · {t("Keep","रखें")}</b>',t("8/10 · Alternative","8/10 · विकल्प"),t("3/10 · Avoid","3/10 · न रखें")],
], head=[t("Check","जाँच"),t("Birth name","जन्म नाम"),t("In use","प्रयोग में"),t("Option","विकल्प"),t("Seen in old files","पुरानी फ़ाइलों में")])
page(h1("Chaldean Numerology & Name Correction","कैल्डियन अंकशास्त्र एवं नाम सुधार","Chapter 2 · Name calculation, current total and suggestions","अध्याय 2 · नाम गणना, वर्तमान योग और सुझाव")
 + box(t("How your name is calculated","आपके नाम की गणना"), t("<p>Chaldean values: A I J Q Y=1 · B K R=2 · C G L S=3 · D M T=4 · E H N X=5 · U V W=6 · O Z=7 · F P=8.<br><b>DHRUV</b> = 4+5+2+6+6 = <b>23</b> (Cheiro: “Royal Star of the Lion” – help from superiors, success). <b>CHAAUHAN</b> = 3+5+1+1+6+5+1+5 = <b>27</b>. Full name = <b>50 → 5</b>.</p>","<p>कैल्डियन मान: A I J Q Y=1 · B K R=2 · C G L S=3 · D M T=4 · E H N X=5 · U V W=6 · O Z=7 · F P=8।<br><b>DHRUV</b> = 4+5+2+6+6 = <b>23</b> (कीरो: “सिंह का राजसी तारा” – उच्चाधिकारियों से सहयोग, सफलता)। <b>CHAAUHAN</b> = 3+5+1+1+6+5+1+5 = <b>27</b>। पूरा नाम = <b>50 → 5</b>।</p>"))
 + names
 + '<div class="grid2">' + box(t("Recommendation","सुझाव"), t("<p>Keep <b>Dhruv Chaauhan (50/5)</b> everywhere – signature, visiting card, social media, bank and business name. Number 5 belongs to Mercury, your Lagna lord, so name and chart pull in the same direction. Avoid the spelling “Dhruva Chauhaan” (51/6): 6 is your unlucky number.</p>","<p><b>Dhruv Chaauhan (50/5)</b> हर जगह रखें – हस्ताक्षर, विज़िटिंग कार्ड, सोशल मीडिया, बैंक व व्यवसाय नाम। अंक 5 बुध का है, जो आपके लग्नेश हैं, इसलिए नाम और कुंडली एक दिशा में। “Dhruva Chauhaan” (51/6) न लिखें: 6 आपका अशुभ अंक है।</p>"), "ind")
 + box(t("Signature advice","हस्ताक्षर सुझाव"), ul([t("Write the full name “Dhruv Chaauhan”, rising slightly upward.","पूरा “Dhruv Chaauhan” लिखें, हल्का ऊपर की ओर उठता हुआ।"),
   t("First letter large and clear; no cuts or strike-through.","पहला अक्षर बड़ा व स्पष्ट; कोई काट-छाँट नहीं।"),
   t("One single underline from left to right, no dots at the end.","बाएँ से दाएँ एक रेखा, अंत में बिंदु नहीं।")])) + '</div>')

# ===== Lo Shu shared definitions =====
oneline = box(t("Your Lo Shu in one line","एक पंक्ति में आपका लो-शू"), t("<p>A strong thinker and planner (doubled 3, 4 and 9) whose main work is turning plans into action (empty 2-7-6 line) and staying patient in relationships (missing 2).</p>","<p>मज़बूत विचारक और योजनाकार (दोहरे 3, 4, 9), जिनका मुख्य कार्य योजनाओं को कर्म में बदलना (रिक्त 2-7-6 रेखा) और संबंधों में धैर्य रखना (अनुपस्थित 2) है।</p>"), "ind")
yrsbox = box(t("Your grid in 2027–2029","2027–2029 में आपका ग्रिड"), table([
 ["2027",t("+9 (third 9)","+9 (तीसरा 9)"),t("Finish old work; control anger","पुराने काम पूरे करें; क्रोध पर नियंत्रण")],
 ["2028",t("+1 (makes 11)","+1 (11 बनता है)"),t("New start; speak up boldly","नई शुरुआत; खुलकर बोलें")],
 ["2029",t("+2 (fills 2)","+2 (2 की पूर्ति)"),t("Partnerships and calm improve","साझेदारी व मानसिक शांति बेहतर")],
], head=[t("Year","वर्ष"),t("Adds","जुड़ता"),t("Effect","प्रभाव")]) + t("<p class='note'>Each year's Personal Year number sits in your grid for that year.</p>","<p class='note'>हर वर्ष का व्यक्तिगत वर्ष अंक उस वर्ष आपके ग्रिड में जुड़ता है।</p>"))
present = table([
 ["1","×1",t("Sun","सूर्य"),t("Clear communication, self-respect, leadership start","स्पष्ट संवाद, आत्म-सम्मान, नेतृत्व की शुरुआत"),t("Lead meetings and present your ideas first","बैठकों का नेतृत्व करें, विचार पहले रखें"),t("Hides feelings – share them early","भावनाएँ छिपाना – समय रहते कहें")],
 ["3","×2",t("Jupiter","गुरु"),t("Knowledge, imagination, teaching and advising power","ज्ञान, कल्पना, शिक्षण व परामर्श शक्ति"),t("Teach, consult, write, make content","पढ़ाएँ, परामर्श दें, लिखें, कंटेंट बनाएँ"),t("Over-promising, daydreaming","अधिक वादे, दिवास्वप्न")],
 ["4","×2",t("Rahu","राहु"),t("Hard work, method, technical and research skill","परिश्रम, व्यवस्था, तकनीकी व शोध क्षमता"),t("Build systems, checklists, long projects","सिस्टम, चेकलिस्ट, दीर्घ परियोजनाएँ बनाएँ"),t("Rigidity, overload, sudden changes","कठोरता, अधिक बोझ, अचानक बदलाव")],
 ["9","×2",t("Mars","मंगल"),t("Intelligence, ambition, courage, service mindset","बुद्धि, महत्वाकांक्षा, साहस, सेवा-भाव"),t("Set big goals; lead social or spiritual work","बड़े लक्ष्य रखें; सामाजिक/आध्यात्मिक कार्य का नेतृत्व")
 ,t("Criticism, anger, impatience with others","आलोचना, क्रोध, दूसरों से अधीरता")],
], head=[t("No.","अंक"),t("Count","संख्या"),t("Planet","ग्रह"),t("Benefit you get","आपको लाभ"),t("How to use it","कैसे उपयोग करें"),t("Watch out","सावधानी")])
lines8 = table([
 [G,t("Mental 4-9-2","मानसिक 4-9-2"),"2/3",t("Strong thinking and planning","मज़बूत सोच और योजना")],
 [G,t("Thought 4-3-8","विचार 4-3-8"),"2/3",t("Good planner with practical ideas","व्यावहारिक विचारों वाले अच्छे योजनाकार")],
 [G,t("Will 9-5-1","इच्छाशक्ति 9-5-1"),"2/3",t("Determined; keep it steady","दृढ़ निश्चयी; निरंतरता रखें")],
 [A,t("Emotional 3-5-7","भावनात्मक 3-5-7"),"1/3",t("Keeps feelings inside","भावनाएँ भीतर रखते हैं")],
 [A,t("Practical 8-1-6","व्यावहारिक 8-1-6"),"1/3",t("Ideas need a system to become results","विचारों को परिणाम हेतु व्यवस्था चाहिए")],
 [A,t("Golden 4-5-6","स्वर्ण योग 4-5-6"),"1/3",t("Wealth grows step by step, not suddenly","धन धीरे-धीरे बढ़ता है, अचानक नहीं")],
 [R,t("Action 2-7-6","कर्म 2-7-6"),"0/3",t("Delay in execution – work to deadlines","कार्य-निष्पादन में देरी – समय-सीमा से काम करें")],
 [R,t("Silver 2-5-8","रजत योग 2-5-8"),"0/3",t("Avoid speculation; save and build slowly","सट्टे से बचें; धीरे-धीरे बचत व निर्माण")],
], head=["",t("Line (plane / arrow)","रेखा"),t("Filled","पूर्ण"),t("What it means for you","आपके लिए अर्थ")])
missing = table([
 ["2",t("Moon","चंद्र"),t("Impatience, mood swings, overthinking, friction in partnerships","अधीरता, मनोदशा में उतार-चढ़ाव, अधिक सोचना, साझेदारी में टकराव"),t("White/silver · Moonstone or Clear Quartz · South-West · Monday, ॐ सों सोमाय नमः 108 · water from a silver glass · respect mother","सफ़ेद/चाँदी · मूनस्टोन या क्लियर क्वार्ट्ज़ · नैऋत्य · सोमवार, ॐ सों सोमाय नमः 108 · चाँदी के गिलास से जल · माता का सम्मान")],
 ["5",t("Mercury","बुध"),t("Scattered energy, ups and downs in money, slips in communication","बिखरी ऊर्जा, धन में उतार-चढ़ाव, संवाद में चूक"),t("Green · Green Aventurine · keep the centre of home open · Wednesday, ॐ बुं बुधाय नमः 108 · green grass to cows","हरा · ग्रीन एवेन्चुरीन · घर का मध्य भाग खाली · बुधवार, ॐ बुं बुधाय नमः 108 · गाय को हरी घास")],
 ["6",t("Venus","शुक्र"),t("Less home comfort, family duties feel heavy, art and beauty neglected","घर में कम सुख, पारिवारिक दायित्व भारी, कला-सौंदर्य उपेक्षित"),t("White/pink · Rose Quartz · North-West, 6-rod metal wind chime · Friday, ॐ शुं शुक्राय नमः 108 · fragrance and a tidy home","सफ़ेद/गुलाबी · रोज़ क्वार्ट्ज़ · वायव्य, 6 छड़ों वाली धातु विंड-चाइम · शुक्रवार, ॐ शुं शुक्राय नमः 108 · सुगंध व साफ़ घर")],
 ["7",t("Ketu","केतु"),t("Luck feels delayed, lessons come through loss, restless mind","भाग्य में देरी का अनुभव, हानि से सीख, बेचैन मन"),t("Grey/white · Amethyst · West, metal bowl and white flowers · feed dogs · ॐ कें केतवे नमः 108 · 10 minutes of meditation","स्लेटी/सफ़ेद · एमेथिस्ट · पश्चिम, धातु का कटोरा व सफ़ेद फूल · कुत्तों को भोजन · ॐ कें केतवे नमः 108 · 10 मिनट ध्यान")],
 ["8",t("Saturn","शनि"),t("Weak money discipline, delays, unfinished work","धन-अनुशासन में कमी, विलंब, अधूरे काम")
 ,t("Navy/black · Black Obsidian · North-East kept clean and bright · Saturday, ॐ शं शनैश्चराय नमः 108 · help workers and elders","गहरा नीला/काला · ब्लैक ऑब्सीडियन · ईशान साफ़ व प्रकाशित · शनिवार, ॐ शं शनैश्चराय नमः 108 · श्रमिकों व बुज़ुर्गों की सहायता")],
], head=[t("Missing","अनुपस्थित"),t("Planet","ग्रह"),t("Challenge","चुनौती"),t("Remedy: colour · crystal · direction · mantra · habit","उपाय: रंग · क्रिस्टल · दिशा · मंत्र · आदत")])
howto = table([
 ["1",t("Mobile number","मोबाइल नंबर"),t("Use a number that contains your missing digits and totals a lucky number (1, 3, 5). Yours already adds 5, 6, 7, 8.","ऐसा नंबर जिसमें अनुपस्थित अंक हों और योग शुभ (1, 3, 5) हो। आपका नंबर पहले से 5, 6, 7, 8 जोड़ता है।")],
 ["2",t("Name spelling","नाम की वर्तनी"),t("A name number equal to a missing digit fills it permanently. Dhruv Chaauhan = 5 fills your 5.","अनुपस्थित अंक के बराबर नामांक उसे स्थायी रूप से भरता है। Dhruv Chaauhan = 5 आपके 5 की पूर्ति करता है।")],
 ["3",t("Other numbers you use daily","दैनिक उपयोग के अन्य नंबर"),t("Vehicle, house, bank PIN, locker: include the missing digits and avoid totals 4 and 8.","वाहन, मकान, बैंक पिन, लॉकर: अनुपस्थित अंक रखें, योग 4 व 8 से बचें।")],
 ["4",t("Lo Shu card","लो-शू कार्ड"),t("Draw your grid on white paper, write each missing number in its box in green ink, keep it in your wallet and look at it each morning.","सफ़ेद कागज़ पर अपना ग्रिड बनाएँ, हर अनुपस्थित अंक हरी स्याही से उसके खाने में लिखें, पर्स में रखें और रोज़ सुबह देखें।")],
 ["5",t("Direction of the home","घर की दिशा"),t("Activate the zone of each missing number (table above; full Vastu on page 20).","हर अनुपस्थित अंक की दिशा सक्रिय करें (ऊपर तालिका; पूर्ण वास्तु पृष्ठ 20)।")],
 ["6",t("Crystal and colour","क्रिस्टल और रंग"),t("Wear the crystal bracelet and use the colour of your main missing number on its weekday.","मुख्य अनुपस्थित अंक का क्रिस्टल ब्रेसलेट पहनें और उसके वार को उसका रंग प्रयोग करें।")],
 ["7",t("Dates","तिथियाँ"),t("Start important work on dates that reduce to a missing number (for 2: the 2nd, 11th, 20th, 29th).","महत्वपूर्ण कार्य उन तिथियों पर शुरू करें जिनका मूल अनुपस्थित अंक हो (2 हेतु: 2, 11, 20, 29)।")],
], head=["#",t("Method","विधि"),t("How to add and use it","कैसे जोड़ें और प्रयोग करें")])
plan21 = box(t("Your 21-day plan for missing 2","अनुपस्थित 2 हेतु आपकी 21-दिवसीय योजना"), ul([
 t("Every morning: drink water kept overnight in a silver glass; look at your Lo Shu card.","हर सुबह: रात भर चाँदी के गिलास में रखा जल पिएँ; अपना लो-शू कार्ड देखें।"),
 t("Wear a Moonstone or Clear Quartz bracelet on the left wrist.","बाएँ हाथ में मूनस्टोन या क्लियर क्वार्ट्ज़ ब्रेसलेट पहनें।"),
 t("Mondays: white clothes, ॐ सों सोमाय नमः 108 times, kheer or milk to a needy person.","सोमवार: सफ़ेद वस्त्र, ॐ सों सोमाय नमः 108 बार, ज़रूरतमंद को खीर या दूध।"),
 t("Place a pair of objects (couple photo or two rose-quartz pieces) in the South-West.","नैऋत्य में जोड़ी वस्तुएँ रखें (युगल फ़ोटो या दो रोज़ क्वार्ट्ज़)।"),
 t("Daily habit: pause 10 seconds before replying in arguments.","दैनिक आदत: बहस में उत्तर देने से पहले 10 सेकंड रुकें।")]), "ind")

# ===== Page 11: Lo Shu + mobile =====
def cell(v): return f'<td>{v}</td>' if v else '<td class="miss">–</td>'
grid = f'<table class="loshu"><tr>{cell("44")}{cell("99")}{cell("")}</tr><tr>{cell("33")}{cell("")}{cell("")}</tr><tr>{cell("")}{cell("1")}{cell("")}</tr></table>'
planes = table([[t("Mental 4-9-2","मानसिक 4-9-2"),t("Good (2 missing)","अच्छा (2 अनुपस्थित)")],[t("Thought 4-3-8","विचार 4-3-8"),t("Good (8 missing)","अच्छा (8 अनुपस्थित)")],
 [t("Will 9-5-1","इच्छाशक्ति 9-5-1"),t("Good (5 missing)","अच्छा (5 अनुपस्थित)")],[t("Emotional 3-5-7","भावनात्मक 3-5-7"),t("Weak","कमज़ोर")],[t("Practical 8-1-6","व्यावहारिक 8-1-6"),t("Weak","कमज़ोर")],[t("Action 2-7-6","कर्म 2-7-6"),t("Empty – plan & act","खाली – योजना बनाकर कार्य करें")]],
 head=[t("Plane","रेखा"),t("Status","स्थिति")])
crys = table([["2",t("Clear Quartz / Moonstone","क्लियर क्वार्ट्ज़ / मूनस्टोन"),t("Calm mind, intuition","शांत मन, अंतर्ज्ञान")],["5",t("Green Aventurine","ग्रीन एवेन्चुरीन"),t("Balance, business luck","संतुलन, व्यापार")],
 ["6",t("Rose Quartz","रोज़ क्वार्ट्ज़"),t("Family harmony","पारिवारिक सौहार्द")],["7",t("Amethyst","एमेथिस्ट"),t("Peace, spiritual focus","शांति, आध्यात्मिकता")],["8",t("Black Obsidian","ब्लैक ऑब्सीडियन"),t("Discipline, protection","अनुशासन, सुरक्षा")]],
 head=[t("Missing","अनुपस्थित"),t("Crystal","क्रिस्टल"),t("Supports","लाभ")])
page(h1("Lo Shu Grid & Mobile Numerology","लो-शू ग्रिड एवं मोबाइल अंकशास्त्र","Chapter 2 · DOB 03-04-1994 · Moolank 3 · Bhagyank 3 · Kua 6","अध्याय 2 · जन्मतिथि 03-04-1994 · मूलांक 3 · भाग्यांक 3 · कुआ 6")
 + f'<div class="grid2"><div>{grid}<p class="note" style="text-align:center">{t("Your grid (DOB digits + Bhagyank). Missing: 2, 5, 6, 7, 8","आपका ग्रिड (जन्मतिथि अंक + भाग्यांक)। अनुपस्थित: 2, 5, 6, 7, 8")}</p>{oneline}{yrsbox}</div><div>'
 + box(t("Moolank 3 – Jupiter","मूलांक 3 – गुरु"), t("<p>Wise, expressive and respected as an adviser. Double 3 makes you a natural teacher and speaker; double 4 and double 9 add hard work and drive. Take decisions on 3rd, 12th, 21st, 30th; Thursday is your power day.</p>","<p>विवेकी, अभिव्यक्त और सलाहकार के रूप में सम्मानित। दोहरा 3 आपको स्वाभाविक शिक्षक-वक्ता बनाता है; दोहरा 4 और 9 परिश्रम व ऊर्जा देते हैं। निर्णय 3, 12, 21, 30 तारीख़ को; गुरुवार आपका शक्ति-दिवस।</p>"))

 + box(t("Mobile number check: 84870 45673","मोबाइल नंबर जाँच: 84870 45673"), t("<p>Total 52 → <b>7 (Ketu)</b>: neutral for Moolank 3 – acceptable, not ideal. The number contains 8-4 and 4-8 pairs and a 0, which can slow results. Best totals for a new or business number: <b>1, 3 or 5</b>, avoiding 2, 4, 8 and 6. Keep a screensaver in yellow or green.</p>","<p>योग 52 → <b>7 (केतु)</b>: मूलांक 3 के लिए तटस्थ – स्वीकार्य, आदर्श नहीं। नंबर में 8-4 व 4-8 जोड़े और 0 है, जो परिणाम धीमे कर सकते हैं। नए/व्यावसायिक नंबर के लिए श्रेष्ठ योग: <b>1, 3 या 5</b>; 2, 4, 8 व 6 से बचें। स्क्रीनसेवर पीला या हरा रखें।</p>"), "ind")
 + '</div></div>')

# ===== Lo Shu detailed analysis (2 pages) =====
page(h1("Lo Shu Grid – Your Numbers & Their Benefits","लो-शू ग्रिड – आपके अंक और उनके लाभ","Chapter 2 · What each number in your grid gives you, and every line","अध्याय 2 · ग्रिड का हर अंक क्या देता है, और हर रेखा")
 + present + '<div style="height:4mm"></div>' + lines8
 + t("<p class='note'>Planes: rows are Mental (top), Emotional (middle), Practical (bottom); columns are Thought, Will and Action. A full line gives a strength (arrow of strength); an empty line shows a lesson to work on.</p>","<p class='note'>रेखाएँ: पंक्तियाँ – मानसिक (ऊपर), भावनात्मक (मध्य), व्यावहारिक (नीचे); स्तंभ – विचार, इच्छाशक्ति, कर्म। पूर्ण रेखा शक्ति देती है; रिक्त रेखा सीखने योग्य पाठ दिखाती है।</p>") + box(t("How your grid is made","आपका ग्रिड कैसे बनता है"), t("<p>The Lo Shu square has fixed boxes: <b>4 9 2</b> on top, <b>3 5 7</b> in the middle, <b>8 1 6</b> at the bottom (South at the top). Write every digit of your birth date (03-04-1994 → 3, 4, 1, 9, 9, 4; zeros are ignored) in its box, then add your Bhagyank 3. A number that appears twice is written twice (44, 99, 33). Empty boxes are your missing numbers. Every year, add that year's Personal Year number to see the year's grid.</p>","<p>लो-शू वर्ग के खाने तय होते हैं: ऊपर <b>4 9 2</b>, मध्य में <b>3 5 7</b>, नीचे <b>8 1 6</b> (ऊपर दक्षिण)। जन्मतिथि का हर अंक (03-04-1994 → 3, 4, 1, 9, 9, 4; शून्य नहीं गिने जाते) उसके खाने में लिखें, फिर भाग्यांक 3 जोड़ें। दो बार आने वाला अंक दो बार लिखा जाता है (44, 99, 33)। खाली खाने आपके अनुपस्थित अंक हैं। हर वर्ष उस वर्ष का व्यक्तिगत वर्ष अंक जोड़कर वर्ष का ग्रिड देखें।</p>")))
page(h1("Missing Numbers – Challenges, Remedies & How to Add Them","अनुपस्थित अंक – चुनौतियाँ, उपाय और पूर्ति की विधि","Chapter 2 · Your missing numbers: 2, 5, 6, 7, 8","अध्याय 2 · आपके अनुपस्थित अंक: 2, 5, 6, 7, 8")
 + missing + '<div style="height:3mm"></div>' + howto + plan21)

# ===== Page 12: Gemstones, Rudraksha, Bracelets =====
gem = table([
 [G, f'<b>{t("Emerald (Panna) – best stone","पन्ना – श्रेष्ठ रत्न")}</b>', t("Mercury, Lagna lord","बुध, लग्नेश"), t("5–7 ratti, gold, right little finger, Wednesday (Shukla paksha) morning","5–7 रत्ती, सोना, दाहिनी कनिष्ठा, शुक्ल पक्ष बुधवार सुबह")],
 [G, f'<b>{t("Hessonite (Gomed) – dasha stone","गोमेद – दशा रत्न")}</b>', t("Rahu, running Mahadasha lord (2024–2042), in the 6th","राहु, वर्तमान महादशा स्वामी (2024–2042), षष्ठ भाव में"), t("5–7 ratti, silver/panchdhatu, right middle finger, Saturday evening","5–7 रत्ती, चाँदी/पंचधातु, दाहिनी मध्यमा, शनिवार संध्या")],
 [G, t("Diamond / White Sapphire / Opal","हीरा / सफ़ेद पुखराज / ओपल"), t("Venus, 5th lord in 11th","शुक्र, पंचमेश एकादश में"), t("Backup stone; silver/platinum, middle finger, Friday","सहायक रत्न; चाँदी/प्लैटिनम, मध्यमा, शुक्रवार")],
 [A, t("Blue Sapphire (Neelam)","नीलम"), t("Saturn, 8th & 9th lord","शनि, अष्टमेश-नवमेश"), t("Only after a 3–7 day trial and astrologer's approval","केवल 3–7 दिन के परीक्षण व ज्योतिषी की स्वीकृति के बाद")],
 [R, t("Red Coral, Yellow Sapphire, Ruby","मूंगा, पुखराज, माणिक"), t("Mars 6/11, Jupiter 7/10, Sun 3rd","मंगल 6/11, गुरु 7/10, सूर्य 3"), t("Avoid – they strengthen difficult houses for Gemini Lagna","न पहनें – मिथुन लग्न के कठिन भावों को बल")],
], head=["",t("Stone","रत्न"),t("Planet & reason","ग्रह व कारण"),t("How to wear","कैसे पहनें")])
page(h1("Gemstones, Rudraksha & Bracelets","रत्न, रुद्राक्ष एवं ब्रेसलेट","Chapter 8 · Lagna-lord stone + running-dasha stone, with reasons","अध्याय 8 · लग्नेश रत्न + वर्तमान दशा रत्न, कारण सहित")
 + gem + gem_check_note()
 + '<div class="grid2">' + box(t("Best stone to wear: Emerald","पहनने योग्य श्रेष्ठ रत्न: पन्ना"), t("<p>Mercury rules your Lagna and 4th house and sits in the 9th with 9th lord Saturn. Emerald sharpens speech, sales ability, business judgement and nerves. Energise with <b>ॐ ब्रां ब्रीं ब्रौं सः बुधाय नमः</b> 108 times before wearing.</p>","<p>बुध आपके लग्न व चतुर्थ भाव के स्वामी हैं और नवमेश शनि के साथ नवम में। पन्ना वाणी, बिक्री-कौशल, व्यापारिक निर्णय और स्नायु-तंत्र को मज़बूत करता है। धारण से पहले <b>ॐ ब्रां ब्रीं ब्रौं सः बुधाय नमः</b> 108 बार जपें।</p>"), "ind") + box(t("Why Hessonite works for you","गोमेद आपके लिए क्यों"), t("<p>1) Rahu runs your Mahadasha till 2042, so its stone works on the period you are living now. 2) Rahu sits in the 6th, an upachaya house where Rahu gives victory over competition, debt and obstacles. 3) Its sign lord Mars is in the 9th (luck) and its nakshatra lord Jupiter (Vishakha) rules your 7th and 10th. 4) Saturn, your 9th lord, aspects Rahu; Rahu acts like Saturn. 5) Rahu is alone, away from Sun and Moon. 6) In D9 (Navamsa) Rahu moves to Cancer in the 4th house, a kendra, alone and not debilitated; its D9 lord Moon is also in a kendra (7th). Mantra: <b>ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः</b> 108 times. Emerald and Hessonite can be worn together.</p>","<p>1) 2042 तक राहु की महादशा है, इसलिए इसका रत्न वर्तमान समय पर काम करता है। 2) राहु षष्ठ (उपचय) भाव में है, जहाँ राहु प्रतिस्पर्धा, ऋण और बाधाओं पर विजय देता है। 3) राशि स्वामी मंगल नवम (भाग्य) में और नक्षत्र स्वामी गुरु (विशाखा) आपके सप्तम-दशम के स्वामी। 4) नवमेश शनि की राहु पर दृष्टि; राहु शनिवत फल देता है। 5) राहु अकेला है, सूर्य-चंद्र से दूर। 6) नवांश (D9) में राहु कर्क में चतुर्थ (केंद्र) भाव में है, अकेला और नीच नहीं; इसका D9 स्वामी चंद्र भी केंद्र (सप्तम) में है। मंत्र: <b>ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः</b> 108 बार। पन्ना और गोमेद साथ पहन सकते हैं।</p>"), "ind") + '</div>'
 + '<div class="grid2">' + box(t("Rudraksha","रुद्राक्ष"), table([[t("4 Mukhi","4 मुखी"),t("Mercury – intellect, speech","बुध – बुद्धि, वाणी")],[t("6 Mukhi","6 मुखी"),t("Venus – charm, gains","शुक्र – आकर्षण, लाभ")],[t("8 Mukhi","8 मुखी"),t("Rahu – removes obstacles in Rahu dasha","राहु – राहु दशा में बाधा निवारण")],[t("5 Mukhi mala","5 मुखी माला"),t("For daily japa","दैनिक जप हेतु")]])
   + t("<p class='note'>Wear 4 + 6 + 8 Mukhi together in red thread or silver; start on a Monday after ॐ नमः शिवाय 108 times.</p>","<p class='note'>4 + 6 + 8 मुखी एक साथ लाल धागे/चाँदी में; सोमवार को ॐ नमः शिवाय 108 बार जपकर धारण करें।</p>"))
 + box(t("Bracelets","ब्रेसलेट"), table([[t("Green Aventurine","ग्रीन एवेन्चुरीन"),t("Mercury · missing 5 · business","बुध · अनुपस्थित 5 · व्यापार")],[t("Pyrite","पाइराइट"),t("Wealth attraction, sales","धन आकर्षण, बिक्री")],[t("Black Tourmaline","ब्लैक टूर्मलीन"),t("Rahu protection, negativity","राहु से सुरक्षा, नकारात्मकता")],[t("Rose Quartz","रोज़ क्वार्ट्ज़"),t("Venus · missing 6 · harmony","शुक्र · अनुपस्थित 6 · सौहार्द")]])
   + t("<p class='note'>Wear on the left wrist; cleanse weekly in sunlight or salt water.</p>","<p class='note'>बाएँ हाथ में पहनें; साप्ताहिक धूप या नमक-पानी से शुद्ध करें।</p>")) + '</div>')

# ===== Page 13: Mantras & Yantras =====
mantra = table([
 [t("Mercury (Lagna lord)","बुध (लग्नेश)"),"ॐ ब्रां ब्रीं ब्रौं सः बुधाय नमः",t("108 · daily, Wednesday ×3","108 · प्रतिदिन, बुधवार ×3")],
 [t("Rahu (Mahadasha)","राहु (महादशा)"),"ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः",t("108 · daily till 2042","108 · 2042 तक प्रतिदिन")],
 [t("Jupiter (from Jul 2027)","गुरु (जुलाई 2027 से)"),"ॐ ग्रां ग्रीं ग्रौं सः गुरवे नमः",t("108 · Thursday","108 · गुरुवार")],
 [t("Saturn (Dhaiya)","शनि (ढैय्या)"),"ॐ प्रां प्रीं प्रौं सः शनैश्चराय नमः",t("108 · Saturday till Feb 2028","108 · फ़र 2028 तक शनिवार")],
 [t("Health","स्वास्थ्य"),"ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम् …",t("11 · every morning","11 · प्रतिदिन सुबह")]],
 head=[t("For","हेतु"),t("Mantra","मंत्र"),t("Count · Day","संख्या · दिन")])
yan = table([
 [t("Rin Mochan Hanuman","ऋण मोचन हनुमान"),t("Rahu in 6th (house of debts) during Rahu dasha","राहु दशा में षष्ठ (ऋण भाव) में राहु"),"ॐ हनुमते नमः ऋणं छुटय छुटय स्वाहा",t("Tuesday","मंगलवार")],
 [t("Kuber","कुबेर"),t("Dhana yoga (Venus in 11th) – grow and protect income","धन योग (एकादश शुक्र) – आय वृद्धि व सुरक्षा"),"ॐ यक्षाय कुबेराय वैश्रवणाय धनधान्याधिपतये नमः",t("Thursday / Friday","गुरुवार / शुक्रवार")],
 [t("Ganesh","गणेश"),t("Mercury Lagna lord, Ketu in 12th – obstacles, new starts","लग्नेश बुध, द्वादश केतु – बाधा निवारण, नई शुरुआत"),"ॐ गं गणपतये नमः",t("Wednesday","बुधवार")]],
 head=[t("Yantra","यंत्र"),t("Why for you","आपके लिए क्यों"),t("Mantra","मंत्र"),t("Start","आरंभ")])
page(h1("Mantras & Yantras","मंत्र एवं यंत्र","Chapter 8 · Selected for your Lagna lord, dasha lords and active houses","अध्याय 8 · लग्नेश, दशा-स्वामी और सक्रिय भावों के अनुसार")
 + mantra
 + box(t("How to do japa","जप विधि"), t("<p>Sit on a woollen or kusha asana facing East or North. Take a sankalpa with water in the right palm (name, gotra, purpose). Use a 5 Mukhi Rudraksha mala for Shiva/Rahu/Saturn mantras and a Tulsi mala for Vishnu/Jupiter. Keep the count steady; speed up only if the mind wanders.</p>","<p>पूर्व या उत्तर मुख होकर ऊनी/कुशा आसन पर बैठें। दाहिनी हथेली में जल लेकर संकल्प लें (नाम, गोत्र, उद्देश्य)। शिव/राहु/शनि मंत्र हेतु 5 मुखी रुद्राक्ष माला, विष्णु/गुरु हेतु तुलसी माला। संख्या स्थिर रखें; मन भटके तो ही गति बढ़ाएँ।</p>"))
 + yan
 + f'<p class="note">{t("Yantras: copper plate or bhojpatra, energised with 108 japa of the yantra mantra, kept in a clean place in the North-East or in the wallet. Use at most these three.","यंत्र: ताम्रपत्र या भोजपत्र, यंत्र-मंत्र के 108 जप से सिद्ध, ईशान कोण में स्वच्छ स्थान या पर्स में। अधिकतम ये तीन ही।")}</p>')

# ===== Page 14: Daily remedies & pooja calendar =====
page(h1("Daily Remedies & Pooja Calendar","दैनिक उपाय एवं पूजा कैलेंडर","Chapter 8 · Daily, weekly, monthly and yearly","अध्याय 8 · दैनिक, साप्ताहिक, मासिक और वार्षिक")
 + '<div class="grid2">' + box(t("Your daily routine","आपकी दैनिक साधना"), ul([
   t("Sunrise: Surya arghya with ॐ घृणि सूर्याय नमः (Sun in 10th).","सूर्योदय: ॐ घृणि सूर्याय नमः के साथ सूर्य अर्घ्य (दशम सूर्य)।"),
   t("Morning: Rahu mantra 108 + Mercury mantra 11.","सुबह: राहु मंत्र 108 + बुध मंत्र 11।"),
   t("Before work: switch-word chant; carry green handkerchief.","काम से पहले: स्विच वर्ड जाप; हरा रूमाल साथ रखें।"),
   t("Evening: ghee diya in the North-East; Hanuman Chalisa once.","शाम: ईशान में घी का दीपक; एक बार हनुमान चालीसा।"),
   t("Night: 5 minutes gratitude + tomorrow's 3 tasks written.","रात: 5 मिनट कृतज्ञता + कल के 3 कार्य लिखें।")]), "ind")
 + table([[t("Sun","रवि"),t("Surya arghya, wheat/jaggery daan","सूर्य अर्घ्य, गेहूँ/गुड़ दान")],[t("Mon","सोम"),t("Jal on Shivling","शिवलिंग पर जल")],[t("Tue","मंगल"),t("Hanuman Chalisa, Rin Mochan yantra","हनुमान चालीसा, ऋण मोचन यंत्र")],
   [t("Wed","बुध"),t("Ganesh pooja, green grass to cow","गणेश पूजा, गाय को हरी घास")],[t("Thu","गुरु"),t("Vishnu pooja, chana dal daan","विष्णु पूजा, चना दाल दान")],[t("Fri","शुक्र"),t("Lakshmi pooja, white sweets","लक्ष्मी पूजा, सफ़ेद मिठाई")],[t("Sat","शनि"),t("Mustard-oil diya at Peepal, feed dogs","पीपल पर सरसों तेल दीपक, श्वान को भोजन")]],
   head=[t("Day","दिन"),t("Weekly remedy","साप्ताहिक उपाय")]) + '</div><div>'
 + table([
   [t("Monthly","मासिक"),t("Purnima Satyanarayan katha + Lakshmi pooja","पूर्णिमा सत्यनारायण कथा + लक्ष्मी पूजा"),t("Venus Dhana yoga, family harmony","शुक्र धन योग, सौहार्द")],
   [t("Monthly","मासिक"),t("Sankashti Chaturthi Ganesh vrat","संकष्टी चतुर्थी गणेश व्रत"),t("Mercury, Ketu – obstacles","बुध, केतु – बाधाएँ")],
   [t("Monthly","मासिक"),t("Amavasya: food daan, pitru tarpan","अमावस्या: अन्न दान, पितृ तर्पण"),t("Rahu, 9th house karma","राहु, नवम भाव कर्म")],
   [t("Monthly","मासिक"),t("Pradosh / Masik Shivaratri abhishek","प्रदोष / मासिक शिवरात्रि अभिषेक"),t("Saturn Dhaiya, Moon","शनि ढैय्या, चंद्र")],
   [t("Yearly","वार्षिक"),t("Maha Shivaratri Rudrabhishek","महाशिवरात्रि रुद्राभिषेक"),t("Saturn & Rahu periods","शनि व राहु काल")],
   [t("Yearly","वार्षिक"),t("Navratri Durga pooja (both)","नवरात्रि दुर्गा पूजा (दोनों)"),t("Rahu Mahadasha protection","राहु महादशा सुरक्षा")],
   [t("Yearly","वार्षिक"),t("Janma Nakshatra day (Purva Ashadha): Navagraha shanti","जन्म नक्षत्र (पूर्वाषाढ़ा) दिवस: नवग्रह शांति"),t("Overall protection","समग्र सुरक्षा")],
   [t("Yearly","वार्षिक"),t("Pitru Paksha shraddh","पितृ पक्ष श्राद्ध"),t("9th house (Mars–Saturn)","नवम भाव (मंगल-शनि)")]],
   head=[t("When","कब"),t("Pooja","पूजा"),t("Why","क्यों")])
 + f'<p class="note">{t("The final engine prints exact Panchang dates for each pooja in the next 12 months.","अंतिम संस्करण में अगले 12 माह की हर पूजा की सटीक पंचांग तिथि छपेगी।")}</p></div></div>')

# ===== Page 15: Lal Kitab =====
lk = lk_table(6)
page(h1("Lal Kitab Remedies","लाल किताब उपाय","Chapter 6 · House-based upay from your chart","अध्याय 6 · आपकी कुंडली के भाव-आधारित उपाय")
 + lk
 + '<div class="grid2">' + box(t("Rules for Lal Kitab upay","लाल किताब उपाय के नियम"), ul([t("Do only one upay at a time, for 40–43 days without a break.","एक समय में एक ही उपाय, 40–43 दिन बिना रुके।"),
   t("Do upay in daylight, never at night (except where stated).","उपाय दिन में करें, रात में नहीं (जहाँ लिखा हो उसके अतिरिक्त)।"),
   t("Start with the first row (chosen by your running dasha), then go down the list.","पहली पंक्ति (चल रही दशा के आधार पर चुनी गई) से शुरू करें, फिर क्रम से।"),t("If a break happens, restart from day 1.","बीच में रुकें तो पहले दिन से दोबारा।")]))
 + box(t("Daily discipline","दैनिक अनुशासन"), ul([t("Keep home and workplace clean, especially the roof and North-East.","घर व कार्यस्थल, विशेषकर छत और ईशान, साफ़ रखें।"),
   t("Speak truthfully; respect parents, elders and teachers.","सत्य बोलें; माता-पिता, बड़ों व गुरुओं का सम्मान।"),t("Charity within your means on Saturdays.","शनिवार को सामर्थ्य अनुसार दान।")]), "ind") + '</div>'
 + f'<p class="note">{t("Lal Kitab is a traditional practice; it complements, and does not replace, medical, legal or financial advice.","लाल किताब पारंपरिक पद्धति है; यह चिकित्सा, कानूनी या वित्तीय सलाह की पूरक है, विकल्प नहीं।")}</p>')

# ===== Page 16: Vastu =====
vas = table([
 [G, t("West","पश्चिम"), t("Sheng Chi – success","शेंग ची – सफलता"), t("Sit facing West for work; main door or desk here is best","कार्य के समय पश्चिम मुख बैठें; मुख्य द्वार या मेज़ यहाँ श्रेष्ठ")],
 [G, t("North-East","ईशान"), t("Tien Yi – health","तिएन यी – स्वास्थ्य"), t("Pooja place, meditation, Ganesh and Kuber yantra","पूजा स्थान, ध्यान, गणेश व कुबेर यंत्र")],
 [G, t("South-West","नैऋत्य"), t("Nien Yen – relationships","निएन येन – संबंध"), t("Master bedroom; family photo; heavy furniture","मुख्य शयनकक्ष; पारिवारिक फ़ोटो; भारी फ़र्नीचर")],
 [G, t("North-West","वायव्य"), t("Fu Wei – stability, growth","फू वेई – स्थिरता, उन्नति"), t("Sleep with head to the North-West or West; keep business documents here","सिर वायव्य या पश्चिम की ओर करके सोएँ; व्यापारिक दस्तावेज़ यहाँ")],
 [A, t("East / South-East / North / South","पूर्व / आग्नेय / उत्तर / दक्षिण"), t("Less supportive for Kua 6","कुआ 6 हेतु कम अनुकूल"), t("Use for storage, kitchen (SE) and passages","भंडारण, रसोई (आग्नेय) व मार्ग हेतु")]],
 head=["",t("Direction","दिशा"),t("Kua 6 meaning","कुआ 6 अर्थ"),t("Use it for","उपयोग")])
page(h1("Vastu Master Guide","वास्तु मास्टर गाइड","Chapter 7 · Kua 6 (West group) · Lo Shu missing 2, 5, 6, 7, 8","अध्याय 7 · कुआ 6 (पश्चिम समूह) · लो-शू अनुपस्थित 2, 5, 6, 7, 8")
 + vas + '<div class="grid2">'
 + box(t("Strengthen your missing-number zones","अनुपस्थित अंकों के क्षेत्र मज़बूत करें"), table([["2",t("South-West","नैऋत्य"),t("Pair of rose-quartz or a couple photo","रोज़ क्वार्ट्ज़ जोड़ा या दंपति फ़ोटो")],["6",t("North-West","वायव्य"),t("Metal wind chime, white/silver décor","धातु विंड चाइम, सफ़ेद/चाँदी सज्जा")],["7",t("West","पश्चिम"),t("Metal bowl, white light, no clutter","धातु पात्र, सफ़ेद रोशनी, अव्यवस्था नहीं")],["8",t("North-East","ईशान"),t("Yellow light, crystal globe, clean space","पीली रोशनी, क्रिस्टल ग्लोब, स्वच्छता")],["5",t("Centre","मध्य (ब्रह्मस्थान)"),t("Keep open; earthen pot or yellow rangoli","खुला रखें; मिट्टी का कलश या पीली रंगोली")]]))
 + box(t("Quick corrections (no demolition)","त्वरित सुधार (बिना तोड़फोड़)"), ul([t("Keep the North clean and green – money plant or green items (Mercury, Kuber).","उत्तर दिशा साफ़ व हरी – मनी प्लांट या हरी वस्तुएँ (बुध, कुबेर)।"),
   t("No toilet door or dustbin in the North-East; add a sea-salt bowl if unavoidable.","ईशान में शौचालय द्वार/कूड़ेदान नहीं; विवश हों तो समुद्री नमक का कटोरा।"),
   t("Main door well lit, nameplate in the brand spelling “Dhruv Chaauhan”.","मुख्य द्वार पर अच्छी रोशनी, नेमप्लेट “Dhruv Chaauhan” वर्तनी में।"),
   t("Sit facing West or North-West for calls and sales meetings.","कॉल व सेल्स मीटिंग में पश्चिम या वायव्य मुख बैठें।")]), "ind") + '</div>')

# ===== Page 18: Roadmap =====
page(h1("2027–2029 Life Roadmap","2027–2029 जीवन रोडमैप","Chapter 9 · Dasha promise + transit trigger, month by month","अध्याय 9 · दशा का वादा + गोचर का संकेत, माह-दर-माह")
 + roadmap_table(dt.datetime(2027, 1, 1), dt.datetime(2030, 1, 1))
 + '<div class="grid3">' + box(t("2027 · Personal Year 9","2027 · व्यक्तिगत वर्ष 9"), t("<p>Close old chapters, clear pending loans and disputes. From June, gains rise as Saturn enters your 11th house.</p>","<p>पुराने अध्याय बंद करें, लंबित ऋण व विवाद सुलझाएँ। जून से शनि एकादश में आने से लाभ बढ़ेगा।</p>"))
 + box(t("2028 · Personal Year 1","2028 · व्यक्तिगत वर्ष 1"), t("<p>New beginnings under Jupiter's period: launch, publish, lead. Guard your peace when Rahu crosses your Moon from June.</p>","<p>गुरु की दशा में नई शुरुआत: लॉन्च, प्रकाशन, नेतृत्व। जून से राहु चंद्र पर – मानसिक शांति रखें।</p>"))
 + box(t("2029 · Personal Year 2","2029 · व्यक्तिगत वर्ष 2"), t("<p>Partnerships and teaching grow as Jupiter enters your 5th. Keep expenses tight in Aug–Oct.</p>","<p>गुरु पंचम में – साझेदारी और शिक्षण बढ़ेगा। अगस्त–अक्टूबर में खर्च पर नियंत्रण।</p>")) + '</div>'
 + f'<p class="note">{G} {t("Favourable","शुभ")} &nbsp; {A} {t("Mixed","मिश्रित")} &nbsp; {R} {t("Take care","सावधानी")} · {t("Transits are sidereal (Lahiri); dasha dates as on page 7.","गोचर निरयन (लाहिरी); दशा तिथियाँ पृष्ठ 7 अनुसार।")}</p>')

# ===== Page 19: Planner & journal =====
days21 = "<tr>" + "".join(f"<td style='text-align:center;font-size:8pt;color:#a8812a'>{i}</td>" for i in range(1,22)) + "</tr><tr>" + "<td></td>"*21 + "</tr>"
page(h1("Success Planner & Manifestation Journal","सफलता प्लानर एवं अभिव्यक्ति जर्नल","Chapter 10 · Personal Year 2027 = 9 · Moolank 3","अध्याय 10 · व्यक्तिगत वर्ष 2027 = 9 · मूलांक 3")
 + '<div class="grid2">' + box(t("My 3 goals for 2027","2027 के मेरे 3 लक्ष्य"), '<div class="lines"><div></div><div></div><div></div></div>')
 + box(t("Affirmations for Moolank 3","मूलांक 3 हेतु प्रतिज्ञान"), ul([t("I share wisdom and it returns to me as respect and abundance.","मैं ज्ञान बाँटता हूँ और वह सम्मान व समृद्धि बनकर लौटता है।"),
   t("My debts reduce steadily; my income grows through honest work.","मेरे ऋण स्थिरता से घटते हैं; ईमानदार परिश्रम से मेरी आय बढ़ती है।"),t("I complete what I begin.","मैं जो शुरू करता हूँ, उसे पूरा करता हूँ।")]), "ind") + '</div>'
 + box(t("21-day sankalp tracker – tick each day","21-दिवसीय संकल्प ट्रैकर – हर दिन ✓ करें"), f'<table class="tracker">{days21}</table>')
 + '<div class="grid2">' + box(t("Daily master chant (108)","दैनिक मास्टर जाप (108)"), "<p>DIVINE – REACH – SUCCESS – COUNT – FIND – RICH – SAVE – HEAL – LOVE – TOGETHER</p>")
 + box(t("Remedy tracker","उपाय ट्रैकर"), table([[t("Rahu mantra 108","राहु मंत्र 108"),""],[t("Surya arghya","सूर्य अर्घ्य"),""],[t("Lal Kitab upay (day __ / 43)","लाल किताब उपाय (दिन __ / 43)"),""],[t("Debt payment this month","इस माह ऋण भुगतान"),""]], cls="tracker")) + '</div>'
 + box(t("This week I am grateful for…","इस सप्ताह मैं आभारी हूँ…"), '<div class="lines"><div></div><div></div></div>'))

# ===== Page 20: Back cover =====
pages.append(f'''<section class="page back">
<div class="top"><img src="file://{LOGO}D_seal_loshu_full_transparent.png"></div>
<div class="bot"><h2>{t("Daily remedies & updates from Divine Aura","डिवाइन ऑरा से दैनिक उपाय और अपडेट")}</h2>
<div>{t("Scan to watch, follow and subscribe for daily remedies, rashifal and spiritual guidance.","दैनिक उपाय, राशिफल और आध्यात्मिक मार्गदर्शन के लिए स्कैन करें, फ़ॉलो व सब्सक्राइब करें।")}</div>
<div class="qrs"><div><img src="file:///tmp/bd/qr_yt.png"><b>YouTube</b><span>@divineaura.55</span></div>
<div><img src="file:///tmp/bd/qr_ig.png"><b>Instagram</b><span>@divine__aura23</span></div></div>
<p style="margin-top:6mm;font-size:10pt;color:#2a1a5e">astronumerologybydhruv · Dhruv Chaauhan · ☎ 8487045673</p>
<p class="note">{t("This report is traditional guidance based on Vedic astrology and numerology, not a guarantee. Free will and effort shape outcomes.","यह रिपोर्ट वैदिक ज्योतिष और अंकशास्त्र पर आधारित पारंपरिक मार्गदर्शन है, गारंटी नहीं। परिणाम आपके प्रयास और कर्म से बनते हैं।")}</p></div>
</section>''')
pn[0] += 1

"""Classical rule tables used by the Bhagya Darpan engine.

Sources (summarised in engine/SOURCES.md):
  BPHS (Parashara): dignities, natural friendship, functional nature by Lagna, Raja/Dhana/
      Viparita yogas, house-lord (Bhavesh) results, Ashtakavarga bindu tables.
  Phaladeepika (Mantreswara) ch. 6, 26: Mahapurusha/lunar yogas, Gochara good houses + Vedha.
  Saravali (Kalyanavarma): Sunapha/Anapha/Durudhara/Kemadruma, solar yogas.
  Lal Kitab (1952 ed., via standard house-wise upay compilations): planet-in-house upay, pakka ghar.
  KP (Krishnamurti Paddhati) Readers: cuspal sub-lord theory, house groups for events.
  Cheiro, Book of Numbers: Chaldean letter values and compound numbers 10-52.
"""

SIGN_LORD = {1: "Ma", 2: "Ve", 3: "Me", 4: "Mo", 5: "Su", 6: "Me", 7: "Ve", 8: "Ma", 9: "Ju", 10: "Sa", 11: "Sa", 12: "Ju"}
SIGNS = [("Aries", "मेष"), ("Taurus", "वृषभ"), ("Gemini", "मिथुन"), ("Cancer", "कर्क"), ("Leo", "सिंह"), ("Virgo", "कन्या"),
         ("Libra", "तुला"), ("Scorpio", "वृश्चिक"), ("Sagittarius", "धनु"), ("Capricorn", "मकर"), ("Aquarius", "कुंभ"), ("Pisces", "मीन")]
PNAME = {"Su": ("Sun", "सूर्य"), "Mo": ("Moon", "चंद्र"), "Ma": ("Mars", "मंगल"), "Me": ("Mercury", "बुध"), "Ju": ("Jupiter", "गुरु"),
         "Ve": ("Venus", "शुक्र"), "Sa": ("Saturn", "शनि"), "Ra": ("Rahu", "राहु"), "Ke": ("Ketu", "केतु")}
NAKSHATRAS = [("Ashwini", "अश्विनी"), ("Bharani", "भरणी"), ("Krittika", "कृत्तिका"), ("Rohini", "रोहिणी"), ("Mrigashira", "मृगशिरा"),
              ("Ardra", "आर्द्रा"), ("Punarvasu", "पुनर्वसु"), ("Pushya", "पुष्य"), ("Ashlesha", "आश्लेषा"), ("Magha", "मघा"),
              ("P.Phalguni", "पू.फाल्गुनी"), ("U.Phalguni", "उ.फाल्गुनी"), ("Hasta", "हस्त"), ("Chitra", "चित्रा"), ("Swati", "स्वाति"),
              ("Vishakha", "विशाखा"), ("Anuradha", "अनुराधा"), ("Jyeshtha", "ज्येष्ठा"), ("Mula", "मूल"), ("P.Ashadha", "पू.षाढ़ा"),
              ("U.Ashadha", "उ.षाढ़ा"), ("Shravana", "श्रवण"), ("Dhanishta", "धनिष्ठा"), ("Shatabhisha", "शतभिषा"),
              ("P.Bhadra", "पू.भाद्र"), ("U.Bhadra", "उ.भाद्र"), ("Revati", "रेवती")]

EXALT = {"Su": 1, "Mo": 2, "Ma": 10, "Me": 6, "Ju": 4, "Ve": 12, "Sa": 7, "Ra": 2, "Ke": 8}
DEBIL = {k: (v + 5) % 12 + 1 for k, v in EXALT.items()}
OWN = {"Su": [5], "Mo": [4], "Ma": [1, 8], "Me": [3, 6], "Ju": [9, 12], "Ve": [2, 7], "Sa": [10, 11], "Ra": [], "Ke": []}
MOOLA = {"Su": (5, 0, 20), "Mo": (2, 4, 30), "Ma": (1, 0, 12), "Me": (6, 16, 20), "Ju": (9, 0, 10), "Ve": (7, 0, 15), "Sa": (11, 0, 20)}
FRIENDS = {"Su": ["Mo", "Ma", "Ju"], "Mo": ["Su", "Me"], "Ma": ["Su", "Mo", "Ju"], "Me": ["Su", "Ve"],
           "Ju": ["Su", "Mo", "Ma"], "Ve": ["Me", "Sa"], "Sa": ["Me", "Ve"], "Ra": ["Me", "Ve", "Sa"], "Ke": ["Ma", "Ju"]}
ENEMIES = {"Su": ["Ve", "Sa"], "Mo": [], "Ma": ["Me"], "Me": ["Mo"], "Ju": ["Me", "Ve"], "Ve": ["Su", "Mo"],
           "Sa": ["Su", "Mo", "Ma"], "Ra": ["Su", "Mo", "Ma"], "Ke": ["Mo", "Ve"]}
SPECIAL_ASPECT = {"Ma": [4, 8], "Ju": [5, 9], "Sa": [3, 10]}
COMBUST = {"Mo": 12, "Ma": 17, "Me": 14, "Ju": 11, "Ve": 10, "Sa": 15}
COMBUST_RETRO = {"Me": 12, "Ve": 8}
NATURAL_BENEFIC = {"Ju", "Ve", "Me", "Mo"}
NATURAL_MALEFIC = {"Su", "Ma", "Sa", "Ra", "Ke"}
KENDRA, TRIKONA, DUSTHANA, UPACHAYA = {1, 4, 7, 10}, {1, 5, 9}, {6, 8, 12}, {3, 6, 10, 11}

HOUSE_SIG = {
    1: ("self, body, vitality", "स्वयं, शरीर, ऊर्जा"), 2: ("money, family, speech", "धन, परिवार, वाणी"),
    3: ("courage, effort, siblings, media", "पराक्रम, प्रयास, भाई-बहन, मीडिया"), 4: ("home, mother, property, peace", "घर, माता, संपत्ति, सुख"),
    5: ("intellect, children, mantra, advice", "बुद्धि, संतान, मंत्र, परामर्श"), 6: ("work, competition, loans, health", "सेवा, प्रतिस्पर्धा, ऋण, रोग"),
    7: ("spouse, partners, clients", "जीवनसाथी, साझेदार, ग्राहक"), 8: ("sudden events, research, inheritance", "अचानक घटनाएँ, शोध, विरासत"),
    9: ("luck, dharma, father, guru", "भाग्य, धर्म, पिता, गुरु"), 10: ("career, status, karma", "करियर, पद, कर्म"),
    11: ("gains, income, network", "लाभ, आय, नेटवर्क"), 12: ("expenses, foreign, sleep, moksha", "व्यय, विदेश, नींद, मोक्ष"),
}

# House-lord placement (BPHS ch. 24 condensed): effect of a lord by the house it occupies.
PLACEMENT_EFFECT = {
    1: ("comes through your own effort and personality", "आपके अपने प्रयास और व्यक्तित्व से फलता है"),
    2: ("is tied to income, savings and family", "आय, बचत और परिवार से जुड़ता है"),
    3: ("grows through courage, effort and communication", "साहस, प्रयास और संवाद से बढ़ता है"),
    4: ("brings comfort, property and inner peace", "सुख, संपत्ति और मानसिक शांति देता है"),
    5: ("is blessed by intelligence, merit and good counsel", "बुद्धि, पुण्य और अच्छे परामर्श से फलता है"),
    6: ("meets struggle, competition or debt before success", "सफलता से पहले संघर्ष, प्रतिस्पर्धा या ऋण देता है"),
    7: ("works through spouse, partners and the public", "जीवनसाथी, साझेदार और जनता के माध्यम से फलता है"),
    8: ("faces delays, sudden turns or hidden obstacles", "विलंब, अचानक मोड़ या छिपी बाधाएँ देता है"),
    9: ("is supported by luck, dharma and elders", "भाग्य, धर्म और बड़ों का साथ पाता है"),
    10: ("rises through career, status and action", "करियर, पद और कर्म से उठता है"),
    11: ("brings gains and fulfilment of wishes", "लाभ और इच्छापूर्ति देता है"),
    12: ("involves expense, distance or foreign links", "व्यय, दूरी या विदेश से जुड़ता है"),
}
# Specific classical combinations (BPHS ch. 24 / 41) that override the template note.
BHAVESH_SPECIAL = {
    (1, 9): ("Lagna lord in 9th: fortunate, religious, respected; luck follows effort.", "लग्नेश नवम में: भाग्यशाली, धार्मिक, सम्मानित; प्रयास के साथ भाग्य।"),
    (1, 10): ("Lagna lord in 10th: self-made status, respected by authority.", "लग्नेश दशम में: स्व-अर्जित पद, अधिकारियों से सम्मान।"),
    (2, 11): ("2nd lord in 11th: strong Dhana yoga – earnings keep multiplying.", "द्वितीयेश एकादश में: प्रबल धन योग – आय बढ़ती रहती है।"),
    (11, 2): ("11th lord in 2nd: Dhana yoga – gains turn into savings.", "एकादशेश द्वितीय में: धन योग – लाभ बचत में बदलता है।"),
    (5, 9): ("5th lord in 9th: merit from past life; children and guru bring fortune.", "पंचमेश नवम में: पूर्व पुण्य; संतान व गुरु से भाग्य।"),
    (9, 10): ("9th lord in 10th: Dharma-Karmadhipati influence – fortune through career.", "नवमेश दशम में: धर्म-कर्माधिपति – करियर से भाग्य।"),
    (10, 9): ("10th lord in 9th: career guided by dharma, teachers and travel.", "दशमेश नवम में: धर्म, गुरु व यात्रा से करियर।"),
    (10, 5): ("10th lord in 5th: career through intellect, advice, teaching, mantra.", "दशमेश पंचम में: बुद्धि, परामर्श, शिक्षण, मंत्र से करियर।"),
    (5, 11): ("5th lord in 11th: gains from intelligence, creativity and children.", "पंचमेश एकादश में: बुद्धि, रचनात्मकता व संतान से लाभ।"),
    (6, 12): ("6th lord in 12th: Harsha Viparita yoga – enemies and disease weaken.", "षष्ठेश द्वादश में: हर्ष विपरीत योग – शत्रु व रोग क्षीण।"),
    (8, 12): ("8th lord in 12th: Sarala Viparita yoga – crises end in gain.", "अष्टमेश द्वादश में: सरल विपरीत योग – संकट से लाभ।"),
    (12, 6): ("12th lord in 6th: Vimala Viparita yoga – thrift and victory.", "द्वादशेश षष्ठ में: विमल विपरीत योग – मितव्ययता व विजय।"),
    (12, 8): ("12th lord in 8th: Vimala Viparita yoga – losses turn round.", "द्वादशेश अष्टम में: विमल विपरीत योग – हानि पलटती है।"),
    (6, 8): ("6th lord in 8th: Harsha Viparita yoga – health and courage after trials.", "षष्ठेश अष्टम में: हर्ष विपरीत योग – कठिनाई के बाद बल।"),
    (8, 6): ("8th lord in 6th: Sarala Viparita yoga – victory over obstacles.", "अष्टमेश षष्ठ में: सरल विपरीत योग – बाधाओं पर विजय।"),
    (7, 7): ("7th lord in own house: loyal partner, good public dealing.", "सप्तमेश स्वगृही: निष्ठावान साथी, अच्छा जन-व्यवहार।"),
    (2, 7): ("2nd lord in 7th: money through clients, partners and business.", "द्वितीयेश सप्तम में: ग्राहकों, साझेदारों व व्यापार से धन।"),
    (7, 5): ("7th lord in 5th: love and understanding with spouse; partner helps intellect.", "सप्तमेश पंचम में: जीवनसाथी से प्रेम व समझ।"),
}

# Ashtakavarga (BPHS ch. 66-72): houses counted from each contributor that give a bindu.
BAV = {
    "Su": {"Su": [1, 2, 4, 7, 8, 9, 10, 11], "Mo": [3, 6, 10, 11], "Ma": [1, 2, 4, 7, 8, 9, 10, 11], "Me": [3, 5, 6, 9, 10, 11, 12],
           "Ju": [5, 6, 9, 11], "Ve": [6, 7, 12], "Sa": [1, 2, 4, 7, 8, 9, 10, 11], "La": [3, 4, 6, 10, 11, 12]},
    "Mo": {"Su": [3, 6, 7, 8, 10, 11], "Mo": [1, 3, 6, 7, 10, 11], "Ma": [2, 3, 5, 6, 9, 10, 11], "Me": [1, 3, 4, 5, 7, 8, 10, 11],
           "Ju": [1, 4, 7, 8, 10, 11, 12], "Ve": [3, 4, 5, 7, 9, 10, 11], "Sa": [3, 5, 6, 11], "La": [3, 6, 10, 11]},
    "Ma": {"Su": [3, 5, 6, 10, 11], "Mo": [3, 6, 11], "Ma": [1, 2, 4, 7, 8, 10, 11], "Me": [3, 5, 6, 11], "Ju": [6, 10, 11, 12],
           "Ve": [6, 8, 11, 12], "Sa": [1, 4, 7, 8, 9, 10, 11], "La": [1, 3, 6, 10, 11]},
    "Me": {"Su": [5, 6, 9, 11, 12], "Mo": [2, 4, 6, 8, 10, 11], "Ma": [1, 2, 4, 7, 8, 9, 10, 11], "Me": [1, 3, 5, 6, 9, 10, 11, 12],
           "Ju": [6, 8, 11, 12], "Ve": [1, 2, 3, 4, 5, 8, 9, 11], "Sa": [1, 2, 4, 7, 8, 9, 10, 11], "La": [1, 2, 4, 6, 8, 10, 11]},
    "Ju": {"Su": [1, 2, 3, 4, 7, 8, 9, 10, 11], "Mo": [2, 5, 7, 9, 11], "Ma": [1, 2, 4, 7, 8, 10, 11], "Me": [1, 2, 4, 5, 6, 9, 10, 11],
           "Ju": [1, 2, 3, 4, 7, 8, 10, 11], "Ve": [2, 5, 6, 9, 10, 11], "Sa": [3, 5, 6, 12], "La": [1, 2, 4, 5, 6, 7, 9, 10, 11]},
    "Ve": {"Su": [8, 11, 12], "Mo": [1, 2, 3, 4, 5, 8, 9, 11, 12], "Ma": [3, 5, 6, 9, 11, 12], "Me": [3, 5, 6, 9, 11],
           "Ju": [5, 8, 9, 10, 11], "Ve": [1, 2, 3, 4, 5, 8, 9, 10, 11], "Sa": [3, 4, 5, 8, 9, 10, 11], "La": [1, 2, 3, 4, 5, 8, 9, 11]},
    "Sa": {"Su": [1, 2, 4, 7, 8, 10, 11], "Mo": [3, 6, 11], "Ma": [3, 5, 6, 10, 11, 12], "Me": [6, 8, 9, 10, 11, 12],
           "Ju": [5, 6, 11, 12], "Ve": [6, 11, 12], "Sa": [3, 5, 6, 11], "La": [1, 3, 4, 6, 10, 11]},
}
BAV_TOTAL = {"Su": 48, "Mo": 49, "Ma": 39, "Me": 54, "Ju": 56, "Ve": 52, "Sa": 39}

# Gochara from natal Moon (Phaladeepika ch. 26): good house -> vedha house.
GOCHARA = {
    "Su": {3: 9, 6: 12, 10: 4, 11: 5}, "Mo": {1: 5, 3: 9, 6: 12, 7: 2, 10: 4, 11: 8},
    "Ma": {3: 12, 6: 9, 11: 5}, "Me": {2: 5, 4: 3, 6: 9, 8: 1, 10: 8, 11: 12},
    "Ju": {2: 12, 5: 4, 7: 3, 9: 10, 11: 8}, "Ve": {1: 8, 2: 7, 3: 1, 4: 10, 5: 9, 8: 5, 9: 11, 11: 3, 12: 6},
    "Sa": {3: 12, 6: 9, 11: 5}, "Ra": {3: 12, 6: 9, 11: 5}, "Ke": {3: 12, 6: 9, 11: 5},
}
NO_VEDHA = {frozenset(("Su", "Sa")), frozenset(("Mo", "Me"))}

# KP event groups: key cusp, houses that promise, houses that deny.
KP_EVENTS = [
    ("marriage", ("Marriage", "विवाह"), 7, [2, 7, 11], [1, 6, 10]),
    ("career", ("Job & promotion", "नौकरी व पदोन्नति"), 10, [2, 6, 10, 11], [5, 8, 12]),
    ("business", ("Own business", "स्वयं का व्यवसाय"), 7, [7, 10, 11], [6, 8, 12]),
    ("wealth", ("Wealth accumulation", "धन संचय"), 2, [2, 6, 11], [5, 8, 12]),
    ("property", ("House / property", "मकान / संपत्ति"), 4, [4, 11, 12], [3, 8]),
    ("children", ("Children", "संतान"), 5, [2, 5, 11], [1, 4, 10]),
    ("foreign", ("Foreign travel / settlement", "विदेश यात्रा / निवास"), 12, [3, 9, 12], [2, 4, 11]),
    ("health", ("Health recovery", "स्वास्थ्य लाभ"), 1, [1, 5, 11], [6, 8, 12]),
]

GEM = {"Su": ("Ruby", "माणिक्य"), "Mo": ("Pearl", "मोती"), "Ma": ("Red Coral", "मूंगा"), "Me": ("Emerald", "पन्ना"),
       "Ju": ("Yellow Sapphire", "पुखराज"), "Ve": ("Diamond / White Sapphire", "हीरा / ओपल"), "Sa": ("Blue Sapphire", "नीलम"),
       "Ra": ("Hessonite (Gomed)", "गोमेद"), "Ke": ("Cat's Eye", "लहसुनिया")}
GEM_CLASH = {"Su": {"Sa", "Ve", "Ra", "Ke"}, "Mo": {"Sa", "Ve", "Ra", "Ke", "Me"}, "Ma": {"Me", "Ve", "Sa", "Ra", "Ke"},
             "Me": {"Mo", "Ma"}, "Ju": {"Ve", "Sa", "Ra"}, "Ve": {"Su", "Mo", "Ma", "Ju"}, "Sa": {"Su", "Mo", "Ma", "Ju"},
             "Ra": {"Su", "Mo", "Ma", "Ju"}, "Ke": {"Su", "Mo", "Ma"}}

# Lal Kitab: pakka ghar (permanent house) of each planet.
PAKKA_GHAR = {"Su": 1, "Mo": 4, "Ma": 3, "Me": 7, "Ju": 2, "Ve": 7, "Sa": 8, "Ra": 12, "Ke": 6}

# Lal Kitab house-wise upay (selected practical, non-harmful items from the standard lists).
LK = {
 "Su": {
  1: ("Keep a water source (hand pump/tap) working at the ancestral home; avoid daytime intimacy.", "पैतृक घर में जल स्रोत (हैंडपंप/नल) चालू रखें; दिन में संबंध से बचें।"),
  2: ("Donate coconut, mustard oil and almonds at a place of worship; do not accept rice, silver or milk as charity.", "धर्मस्थल पर नारियल, सरसों तेल, बादाम दान करें; चावल, चाँदी या दूध दान में न लें।"),
  3: ("Keep your mother happy and take her blessings; serve others with rice or milk.", "माता को प्रसन्न रखें, आशीर्वाद लें; चावल या दूध से सेवा करें।"),
  4: ("Feed the needy, especially the blind; prefer gold, silver or cloth trade over iron and wood.", "ज़रूरतमंदों, विशेषकर नेत्रहीनों को भोजन; लोहा-लकड़ी के बजाय सोना-चाँदी-वस्त्र व्यापार।"),
  5: ("Do not delay having children; keep the kitchen in the East of the house.", "संतान में देरी न करें; रसोई घर के पूर्व में रखें।"),
  6: ("Keep Gangajal at home; sprinkle milk on the stove after dinner; offer wheat or jaggery to monkeys.", "घर में गंगाजल रखें; रात्रि भोजन के बाद चूल्हे पर दूध छिड़कें; बंदरों को गेहूँ या गुड़ दें।"),
  7: ("Eat less salt; take a little sweet with water before starting work; offer the first chapati piece to the fire.", "नमक कम खाएँ; काम से पहले मीठा खाकर पानी पिएँ; पहली रोटी का टुकड़ा अग्नि को।"),
  8: ("Avoid a south-facing house; eat something sweet and drink water before new work; flow jaggery in running water.", "दक्षिणमुखी घर से बचें; नए काम से पहले मीठा व पानी; बहते जल में गुड़ प्रवाहित करें।"),
  9: ("Do not accept silver as a gift; donate silver, rice or milk; keep ancestral brass utensils.", "चाँदी उपहार में न लें; चाँदी, चावल या दूध दान करें; पैतृक पीतल के बर्तन रखें।"),
  10: ("Avoid black and blue clothes; flow a copper coin in a river for 43 days; avoid liquor and meat.", "काले-नीले वस्त्र न पहनें; 43 दिन नदी में ताँबे का सिक्का; मदिरा-मांस से दूर।"),
  11: ("Avoid meat and wine; keep almonds or radish near the bed-head at night and offer them at a temple next day.", "मांस-मदिरा से दूर; रात सिरहाने बादाम या मूली रखें, अगले दिन मंदिर में चढ़ाएँ।"),
  12: ("Keep an open courtyard; be truthful and forgiving; feed jaggery and wheat to monkeys on Sunday.", "घर में खुला आँगन; सत्य व क्षमा; रविवार को बंदरों को गुड़-गेहूँ।"),
 },
 "Mo": {
  1: ("Drink water and milk from silver vessels; avoid making green your main colour.", "चाँदी के पात्र में जल-दूध पिएँ; हरा रंग प्रमुख न बनाएँ।"),
  2: ("Do not build a temple inside the house; gift green clothes to young girls for 43 days; take your mother's blessings.", "घर के भीतर मंदिर न बनाएँ; 43 दिन कन्याओं को हरे वस्त्र; माता का आशीर्वाद।"),
  3: ("Donate silver or rice after a daughter's birth; worship Goddess Durga.", "पुत्री जन्म पर चाँदी या चावल दान; दुर्गा उपासना।"),
  4: ("Never sell milk for profit; keep a vessel of milk at home before starting new work; respect your mother.", "दूध बेचकर लाभ न लें; नए काम से पहले घर में दूध का पात्र रखें; माता का सम्मान।"),
  5: ("Control your speech; avoid greed; do public service.", "वाणी पर नियंत्रण; लोभ से बचें; जनसेवा करें।"),
  6: ("Serve milk to your father with your own hands; do not drink milk at night.", "पिता को अपने हाथ से दूध दें; रात में दूध न पिएँ।"),
  7: ("Keep your mother happy; never sell milk or water for profit.", "माता को प्रसन्न रखें; दूध या पानी बेचकर लाभ न लें।"),
  8: ("Avoid gambling and speculation; perform Shraddha for ancestors.", "जुआ-सट्टे से दूर; पितरों का श्राद्ध करें।"),
  9: ("Keep a square piece of silver in the cupboard; serve labourers with milk; offer rice to fish.", "अलमारी में चाँदी का चौकोर टुकड़ा; मज़दूरों को दूध; मछलियों को चावल।"),
  10: ("Do not drink milk at night; keep rain or river water stored at home; avoid wine and meat.", "रात में दूध न पिएँ; घर में वर्षा/नदी जल रखें; मदिरा-मांस से दूर।"),
  11: ("Offer milk at a Bhairav temple; respect elders of the family.", "भैरव मंदिर में दूध चढ़ाएँ; परिवार के बड़ों का सम्मान।"),
  12: ("Wear gold in the ears; drink milk in which heated gold has been dipped.", "कान में सोना पहनें; तपाए सोने को डुबोया दूध पिएँ।"),
 },
 "Ma": {
  1: ("Never accept free gifts or charity; avoid lies; avoid ivory items.", "मुफ़्त उपहार या दान न लें; झूठ से बचें; हाथीदाँत की वस्तुएँ नहीं।"),
  2: ("Strengthen the Moon (silver, respect for mother); arrange drinking water for people.", "चंद्र को बल दें (चाँदी, माता का सम्मान); लोगों के लिए पेयजल की व्यवस्था।"),
  3: ("Be soft-spoken and humble; be good to brothers; wear a silver ring on the left hand.", "विनम्र व मृदुभाषी रहें; भाइयों से अच्छा व्यवहार; बाएँ हाथ में चाँदी की अंगूठी।"),
  4: ("Offer sweet milk at the roots of a banyan tree and apply the wet soil on the navel; keep a square silver piece.", "बरगद की जड़ में मीठा दूध चढ़ाकर गीली मिट्टी नाभि पर लगाएँ; चाँदी का चौकोर टुकड़ा रखें।"),
  5: ("Keep water near the bed at night and pour it on a plant in the morning; plant a Neem tree.", "रात सिरहाने पानी रखें, सुबह पौधे में डालें; नीम का पेड़ लगाएँ।"),
  6: ("Distribute salt instead of sweets at a son's birth; worship Lord Ganesha.", "पुत्र जन्म पर मिठाई के बजाय नमकीन बाँटें; गणेश पूजा।"),
  7: ("Keep a solid silver piece at home; offer sweets to daughters, sisters and widows.", "घर में ठोस चाँदी रखें; बेटियों, बहनों व विधवाओं को मिठाई।"),
  8: ("Seek blessings of widows; wear a silver chain; feed tandoor bread to dogs; eat in the kitchen.", "विधवाओं का आशीर्वाद; चाँदी की चेन; कुत्तों को तंदूरी रोटी; रसोई में भोजन।"),
  9: ("Respect your elder brother and his wife; offer rice, milk and jaggery at a place of worship.", "बड़े भाई व भाभी का सम्मान; धर्मस्थल पर चावल, दूध, गुड़ चढ़ाएँ।"),
  10: ("Never sell ancestral property or family gold; do not let milk boil over; help childless people.", "पैतृक संपत्ति या पारिवारिक सोना न बेचें; दूध उबलकर न गिरे; निःसंतानों की सहायता।"),
  11: ("Never sell ancestral property; keep sindoor or honey in an earthen pot.", "पैतृक संपत्ति न बेचें; मिट्टी के पात्र में सिंदूर या शहद रखें।"),
  12: ("Take honey first thing in the morning; eat and share sweets.", "सुबह सबसे पहले शहद लें; मिठाई खाएँ और बाँटें।"),
 },
 "Me": {
  1: ("Avoid meat, eggs and liquor; avoid excess green; prefer desk-based work.", "मांस, अंडा, मदिरा से दूर; अधिक हरा नहीं; बैठकर करने वाला कार्य।"),
  2: ("Avoid eggs, meat and liquor; do not keep sheep, goats or parrots as pets.", "अंडा, मांस, मदिरा से दूर; भेड़, बकरी या तोता न पालें।"),
  3: ("Clean teeth with alum daily; feed birds; distribute asthma medicines.", "रोज़ फिटकरी से दाँत साफ़; पक्षियों को दाना; दमा की दवा बाँटें।"),
  4: ("Wear a silver chain for peace; apply a saffron tilak for 43 days; feed jaggery to monkeys.", "शांति हेतु चाँदी की चेन; 43 दिन केसर तिलक; बंदरों को गुड़।"),
  5: ("Wear a copper coin in a white thread; serve cows.", "सफ़ेद धागे में ताँबे का सिक्का पहनें; गौ सेवा।"),
  6: ("Begin important work with flowers in hand or in the presence of a young girl; spouse wears a silver ring on the left hand.", "महत्वपूर्ण काम हाथ में फूल लेकर या कन्या की उपस्थिति में शुरू करें; जीवनसाथी बाएँ हाथ में चाँदी की अंगूठी।"),
  7: ("Avoid partnership business and speculation; keep relationships clean.", "साझेदारी व्यवसाय व सट्टे से बचें; संबंध स्वच्छ रखें।"),
  8: ("Keep milk or rain water in a vessel on the roof; avoid harsh speech.", "छत पर पात्र में दूध या वर्षा जल रखें; कठोर वाणी से बचें।"),
  9: ("Avoid green colour; offer mushrooms in an earthen pot at a religious place; do not accept amulets from sadhus.", "हरा रंग न पहनें; धर्मस्थल पर मिट्टी के पात्र में मशरूम; साधुओं से ताबीज़ न लें।"),
  10: ("Strictly avoid eggs, meat and liquor; offer rice and milk at a place of worship.", "अंडा, मांस, मदिरा से पूर्ण परहेज़; धर्मस्थल पर चावल व दूध।"),
  11: ("Wear a copper coin in white thread or a silver chain; avoid green and emerald; do not accept amulets.", "सफ़ेद धागे में ताँबे का सिक्का या चाँदी की चेन; हरा व पन्ना नहीं; ताबीज़ न लें।"),
  12: ("Flow a new empty pitcher in a river; wear a steel ring; take advice before new work.", "नदी में नया खाली घड़ा प्रवाहित करें; स्टील की अंगूठी; नए काम से पहले सलाह लें।"),
 },
 "Ju": {
  1: ("Serve cows; offer green moong, curd and black sesame at a temple; wear silver.", "गौ सेवा; मंदिर में हरी मूंग, दही, काले तिल; चाँदी धारण करें।"),
  2: ("Give charity; fill any pits on the road in front of your house.", "दान करें; घर के सामने सड़क के गड्ढे भरवाएँ।"),
  3: ("Worship Goddess Durga; give sweets and fruit to young girls and touch their feet; avoid flatterers.", "दुर्गा पूजा; कन्याओं को मिठाई-फल देकर चरण स्पर्श; चाटुकारों से दूर।"),
  4: ("Do not keep a temple inside the home; serve elders; be modest.", "घर के भीतर मंदिर न रखें; बड़ों की सेवा; विनम्रता।"),
  5: ("Do not accept donations or free gifts; serve priests and saints.", "दान या मुफ़्त उपहार न लें; पुरोहितों व संतों की सेवा।"),
  6: ("Offer chana dal and turmeric in a temple; give clothes to a priest; feed birds.", "मंदिर में चने की दाल व हल्दी; पुरोहित को वस्त्र; पक्षियों को दाना।"),
  7: ("Worship Lord Shiva; keep gold wrapped in yellow cloth; do not keep idols at home.", "शिव पूजा; पीले कपड़े में सोना बाँधकर रखें; घर में मूर्तियाँ न रखें।"),
  8: ("Offer wheat, barley and coconut to running water; offer ghee and camphor in a temple.", "बहते जल में गेहूँ, जौ, नारियल; मंदिर में घी व कपूर।"),
  9: ("Visit a temple daily; avoid alcohol; flow rice in running water.", "प्रतिदिन मंदिर; मदिरा से दूर; बहते जल में चावल।"),
  10: ("Apply a saffron tilak; flow copper coins in running water for 43 days; offer almonds at a temple.", "केसर तिलक; 43 दिन बहते जल में ताँबे के सिक्के; मंदिर में बादाम।"),
  11: ("Keep some gold on the body; wear a copper bangle; water a Peepal tree.", "शरीर पर सोना रखें; ताँबे का कड़ा; पीपल को जल।"),
  12: ("Never give false evidence; serve saints and the Peepal tree; keep water and fennel near the pillow.", "झूठी गवाही न दें; संतों व पीपल की सेवा; सिरहाने जल व सौंफ।"),
 },
 "Ve": {
  1: ("Feed and donate to a black cow; bathe with a little curd now and then; follow good advice.", "काली गाय को भोजन व दान; कभी-कभी दही से स्नान; अच्छी सलाह मानें।"),
  2: ("Offer cow ghee at a temple; feed cows; stay loyal in marriage.", "मंदिर में गाय का घी; गायों को भोजन; दांपत्य में निष्ठा।"),
  3: ("Respect your spouse and never insult them; avoid flirting.", "जीवनसाथी का सम्मान, अपमान कभी नहीं; छेड़छाड़ से दूर।"),
  4: ("Flow gram dal and saffron in running water; keep the roof clean.", "बहते जल में चने की दाल व केसर; छत साफ़ रखें।"),
  5: ("Serve cows and elderly women; do not marry against parents' wishes; stay loyal.", "गौ व वृद्ध महिलाओं की सेवा; माता-पिता की इच्छा के विरुद्ध विवाह नहीं; निष्ठा।"),
  6: ("Keep your spouse well dressed (gold hair clip); do not let them walk barefoot.", "जीवनसाथी को सजा-सँवरा रखें (सोने का क्लिप); नंगे पाँव न चलने दें।"),
  7: ("Serve cows; donate jowar; avoid keeping white cows at home.", "गौ सेवा; ज्वार दान; घर में सफ़ेद गाय न रखें।"),
  8: ("Do not accept free charity; bow your head at places of worship.", "मुफ़्त दान न लें; धर्मस्थलों पर सिर झुकाएँ।"),
  9: ("Bury silver and honey in the foundation of the house; bury silver under a Neem tree.", "मकान की नींव में चाँदी व शहद; नीम के नीचे चाँदी दबाएँ।"),
  10: ("Avoid wine and non-vegetarian food; keep the west wall of the house sturdy.", "मदिरा व मांसाहार से दूर; घर की पश्चिमी दीवार मज़बूत रखें।"),
  11: ("Follow Mercury's remedies; donate oil on Saturdays; drink milk dipped with heated gold.", "बुध के उपाय करें; शनिवार को तेल दान; तपाए सोने वाला दूध।"),
  12: ("Respect and love your spouse; let your spouse give charity; serve cows.", "जीवनसाथी को प्रेम व सम्मान; उनसे दान करवाएँ; गौ सेवा।"),
 },
 "Sa": {
  1: ("Avoid alcohol and non-veg food; serve monkeys; offer sweet milk at the roots of a banyan tree.", "मदिरा-मांस से दूर; बंदरों की सेवा; बरगद की जड़ में मीठा दूध।"),
  2: ("Walk barefoot to a temple for 43 days; apply a tilak of curd or milk.", "43 दिन नंगे पाँव मंदिर जाएँ; दही या दूध का तिलक।"),
  3: ("Feed three dogs; distribute free eye medicines; keep one dark room in the house.", "तीन कुत्तों को भोजन; मुफ़्त आँख की दवा; घर में एक अंधेरा कमरा।"),
  4: ("Offer milk or rice to crows; pour milk into a well.", "कौवों को दूध या चावल; कुएँ में दूध डालें।"),
  5: ("Distribute salty food on a son's birthday; offer almonds at a temple and keep half at home.", "पुत्र के जन्मदिन पर नमकीन बाँटें; मंदिर में बादाम चढ़ाकर आधे घर रखें।"),
  6: ("Feed and serve a black dog; flow coconut and almonds in running water.", "काले कुत्ते को भोजन व सेवा; बहते जल में नारियल व बादाम।"),
  7: ("Bury a flute filled with sugar in a deserted place; serve a black cow.", "सुनसान स्थान पर चीनी भरी बाँसुरी दबाएँ; काली गाय की सेवा।"),
  8: ("Keep a square piece of silver; add a little milk to bathing water and sit on wood while bathing.", "चाँदी का चौकोर टुकड़ा रखें; स्नान जल में थोड़ा दूध, लकड़ी पर बैठकर स्नान।"),
  9: ("Flow rice or almonds in running water; support with Jupiter (saffron) and Moon (silver) items.", "बहते जल में चावल या बादाम; गुरु (केसर) व चंद्र (चाँदी) की वस्तुओं का साथ।"),
  10: ("Visit a temple; abstain from meat, wine and eggs; feed ten blind people.", "मंदिर जाएँ; मांस, मदिरा, अंडा नहीं; दस नेत्रहीनों को भोजन।"),
  11: ("Keep good conduct and avoid drinking; before important work keep a water-filled vessel for 43 days.", "सदाचार, मदिरा से दूर; महत्वपूर्ण काम से पहले 43 दिन जलपूर्ण पात्र रखें।"),
  12: ("Tie 12 almonds in a black cloth and keep them in an iron pot in a dark room.", "12 बादाम काले कपड़े में बाँधकर लोहे के पात्र में अंधेरे कमरे में रखें।"),
 },
 "Ra": {
  1: ("Wear silver at the neck; flow barley with milk and a coconut in running water.", "गले में चाँदी; बहते जल में दूध मिला जौ व नारियल।"),
  2: ("Keep a solid silver ball in the pocket; keep good relations with your mother; wear gold or yellow.", "जेब में ठोस चाँदी की गोली; माता से अच्छे संबंध; सोना या पीला पहनें।"),
  3: ("Never keep ivory or ivory articles at home.", "घर में हाथीदाँत की वस्तुएँ कभी न रखें।"),
  4: ("Wear silver; flow 400 g of coriander or almonds in running water.", "चाँदी पहनें; बहते जल में 400 ग्राम धनिया या बादाम।"),
  5: ("Keep a silver elephant at home; avoid alcohol and meat; stay loyal in marriage.", "घर में चाँदी का हाथी; मदिरा-मांस से दूर; दांपत्य में निष्ठा।"),
  6: ("Keep or feed a black dog; carry a lead nail in the pocket; never hurt your siblings.", "काला कुत्ता पालें या खिलाएँ; जेब में सीसे की कील; भाई-बहनों को कष्ट न दें।"),
  7: ("Avoid marriage before 21; flow six coconuts in a river.", "21 वर्ष से पहले विवाह नहीं; नदी में छह नारियल प्रवाहित करें।"),
  8: ("Keep a square piece of silver; keep fennel under the pillow; avoid jobs in the power sector.", "चाँदी का चौकोर टुकड़ा; तकिए के नीचे सौंफ; बिजली विभाग के काम से बचें।"),
  9: ("Apply a saffron tilak daily; wear gold; keep a dog; keep good relations with in-laws.", "प्रतिदिन केसर तिलक; सोना पहनें; कुत्ता पालें; ससुराल से अच्छे संबंध।"),
  10: ("Keep the head covered; offer 400 g of khand at a temple or in flowing water; feed the blind.", "सिर ढककर रखें; मंदिर या बहते जल में 400 ग्राम खांड; नेत्रहीनों को भोजन।"),
  11: ("Wear iron; drink water from a silver glass; refuse electrical gifts; avoid blue sapphire and ivory.", "लोहा पहनें; चाँदी के गिलास से जल; बिजली के उपहार न लें; नीलम व हाथीदाँत नहीं।"),
  12: ("Take meals in the kitchen; keep fennel and khand under the pillow.", "रसोई में भोजन करें; तकिए के नीचे सौंफ व खांड।"),
 },
 "Ke": {
  1: ("Feed jaggery to monkeys; apply a saffron tilak; donate a black-and-white blanket at a temple.", "बंदरों को गुड़; केसर तिलक; मंदिर में काला-सफ़ेद कंबल दान।"),
  2: ("Apply a turmeric or saffron tilak; visit temples and bow your head.", "हल्दी या केसर तिलक; मंदिर जाकर सिर झुकाएँ।"),
  3: ("Apply a saffron tilak; wear gold; flow jaggery and rice in running water.", "केसर तिलक; सोना पहनें; बहते जल में गुड़ व चावल।"),
  4: ("Keep a dog; wear silver for peace; flow yellow items in running water.", "कुत्ता पालें; शांति हेतु चाँदी; बहते जल में पीली वस्तुएँ।"),
  5: ("Donate milk and sugar; follow Jupiter's remedies.", "दूध व चीनी दान; गुरु के उपाय।"),
  6: ("Wear a gold ring on the left hand; drink milk with saffron; keep a dog.", "बाएँ हाथ में सोने की अंगूठी; केसर वाला दूध; कुत्ता पालें।"),
  7: ("Never make false promises or speak abusively; apply a saffron tilak.", "झूठे वादे या अपशब्द नहीं; केसर तिलक।"),
  8: ("Keep a dog; donate a black-and-white blanket at a temple; worship Lord Ganesha.", "कुत्ता पालें; मंदिर में काला-सफ़ेद कंबल; गणेश पूजा।"),
  9: ("Keep a dog; keep a rectangular piece of gold at home; respect elders, especially father-in-law.", "कुत्ता पालें; घर में सोने का आयताकार टुकड़ा; बड़ों, विशेषकर ससुर का सम्मान।"),
  10: ("Keep a silver pot of honey at home; keep a dog; follow Moon and Jupiter remedies.", "घर में शहद भरा चाँदी का पात्र; कुत्ता पालें; चंद्र व गुरु के उपाय।"),
  11: ("Keep or feed a black dog; wear onyx only after a chart check.", "काला कुत्ता पालें या खिलाएँ; कुंडली जाँच के बाद ही गोमेद/ओनिक्स।"),
  12: ("Worship Lord Ganesha; keep a dog; keep fennel and khand under the pillow.", "गणेश पूजा; कुत्ता पालें; तकिए के नीचे सौंफ व खांड।"),
 },
}

# LK upay that tell you to avoid the planet's own colour/gem: skip them when that planet is the
# Lagna lord or a functional benefic you are strengthening (Vedic rule overrides).
LK_WEAKENING = {("Me", 1), ("Me", 9), ("Me", 11)}

# Cheiro compound numbers (Book of Numbers, ch. on compound numbers). (EN, HI, tone)
COMPOUND = {
 10: ("Wheel of Fortune – honour and self-confidence; rise or fall by your own will.", "भाग्य चक्र – सम्मान व आत्मविश्वास; अपनी इच्छाशक्ति से उत्थान।", "G"),
 11: ("Clenched hand – hidden trials and treachery from others; stay alert.", "बंद मुट्ठी – छिपी परीक्षाएँ, दूसरों से छल; सतर्क रहें।", "R"),
 12: ("The Sacrifice – anxiety from others' plans; guard your interests.", "बलिदान – दूसरों की योजनाओं से चिंता; अपने हित सुरक्षित रखें।", "R"),
 13: ("Change and regeneration – upheaval that is good if used wisely.", "परिवर्तन व पुनर्जन्म – बुद्धिमानी से उपयोग पर शुभ उथल-पुथल।", "A"),
 14: ("Movement and people – good for trade, risky in speculation.", "गति व लोग – व्यापार हेतु अच्छा, सट्टे में जोखिम।", "A"),
 15: ("Magic and eloquence – gifts and money through others.", "जादू व वाक्पटुता – दूसरों से उपहार व धन।", "G"),
 16: ("Shattered citadel – sudden setbacks; plan carefully.", "टूटा दुर्ग – अचानक झटके; सावधानी से योजना।", "R"),
 17: ("Star of the Magi – peace, love and a lasting name.", "मैगी का तारा – शांति, प्रेम और स्थायी नाम।", "G"),
 18: ("Conflict and deception – quarrels and materialism; protect peace.", "संघर्ष व छल – विवाद; शांति की रक्षा करें।", "R"),
 19: ("Prince of Heaven – success, esteem and happiness.", "स्वर्ग का राजकुमार – सफलता, सम्मान, सुख।", "G"),
 20: ("The Awakening – new purpose and a call to action.", "जागृति – नया उद्देश्य और कर्म का आह्वान।", "A"),
 21: ("Crown of the Magi – advancement and honours after struggle.", "मैगी का मुकुट – संघर्ष के बाद उन्नति व सम्मान।", "G"),
 22: ("Good man blinded by folly – illusion and false judgement.", "भ्रम में भला व्यक्ति – मोह व गलत निर्णय।", "R"),
 23: ("Royal Star of the Lion – success and help from superiors.", "सिंह का राजसी तारा – सफलता, उच्चाधिकारियों से सहयोग।", "G"),
 24: ("Love, money and creativity – help from people in authority.", "प्रेम, धन, सृजन – प्रभावशाली लोगों से सहायता।", "G"),
 25: ("Strength through experience – success after trials.", "अनुभव से शक्ति – परीक्षा के बाद सफलता।", "G"),
 26: ("Grave warnings – bad advice and risky partnerships.", "गंभीर चेतावनी – गलत सलाह व जोखिम भरी साझेदारी।", "R"),
 27: ("The Sceptre – authority, command and rewards of intellect.", "राजदंड – अधिकार, नेतृत्व, बुद्धि का फल।", "G"),
 28: ("Contradictions – promise lost through trust in others.", "विरोधाभास – दूसरों पर भरोसे से हानि।", "R"),
 29: ("Uncertainty and deception – trials through others.", "अनिश्चितता व छल – दूसरों से परीक्षा।", "R"),
 30: ("Thoughtful deduction – mental power more than money.", "चिंतनशील बुद्धि – धन से अधिक मानसिक शक्ति।", "A"),
 31: ("Self-contained and lonely – success needs company.", "आत्मकेंद्रित, एकाकी – सफलता हेतु साथ चाहिए।", "A"),
 32: ("Magic of 5 – fortunate when you trust your own judgement.", "5 का जादू – अपने निर्णय पर चलें तो शुभ।", "G"),
 33: ("As 24 – love, money and support.", "24 के समान – प्रेम, धन, सहयोग।", "G"),
 34: ("As 25 – strength through experience.", "25 के समान – अनुभव से शक्ति।", "G"),
 35: ("As 26 – warnings in partnerships.", "26 के समान – साझेदारी में चेतावनी।", "R"),
 36: ("As 27 – authority and reward.", "27 के समान – अधिकार व फल।", "G"),
 37: ("Good friendships and partnerships, love and luck.", "अच्छी मित्रता, साझेदारी, प्रेम व भाग्य।", "G"),
 38: ("As 29 – uncertainty from others.", "29 के समान – दूसरों से अनिश्चितता।", "R"),
 39: ("As 30 – mental power.", "30 के समान – मानसिक शक्ति।", "A"),
 40: ("As 31 – isolation.", "31 के समान – एकाकीपन।", "A"),
 41: ("As 32 – fortunate.", "32 के समान – शुभ।", "G"),
 42: ("As 24 – fortunate.", "24 के समान – शुभ।", "G"),
 43: ("Revolution and upheaval – unfortunate.", "क्रांति व उथल-पुथल – अशुभ।", "R"),
 44: ("As 26 – warnings.", "26 के समान – चेतावनी।", "R"),
 45: ("As 27 – good.", "27 के समान – शुभ।", "G"),
 46: ("As 37 – good.", "37 के समान – शुभ।", "G"),
 47: ("As 29 – warnings.", "29 के समान – चेतावनी।", "R"),
 48: ("As 30 – mental power.", "30 के समान – मानसिक शक्ति।", "A"),
 49: ("As 31 – isolation.", "31 के समान – एकाकीपन।", "A"),
 50: ("As 32 – fortunate; magic of communication.", "32 के समान – शुभ; संवाद का जादू।", "G"),
 51: ("The Warrior – sudden advancement, but guard against enemies.", "योद्धा – अचानक उन्नति, शत्रुओं से सावधान।", "A"),
 52: ("As 43 – upheaval.", "43 के समान – उथल-पुथल।", "R"),
}
CHALDEAN = {**dict.fromkeys("AIJQY", 1), **dict.fromkeys("BKR", 2), **dict.fromkeys("CGLS", 3), **dict.fromkeys("DMT", 4),
            **dict.fromkeys("EHNX", 5), **dict.fromkeys("UVW", 6), **dict.fromkeys("OZ", 7), **dict.fromkeys("FP", 8)}

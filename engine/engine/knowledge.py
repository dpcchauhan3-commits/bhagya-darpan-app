"""Bilingual interpretation tables for the client-agnostic report."""

NUM_PLANET = {1: "Su", 2: "Mo", 3: "Ju", 4: "Ra", 5: "Me", 6: "Ve", 7: "Ke", 8: "Sa", 9: "Ma"}
PLANET_NUM = {v: k for k, v in NUM_PLANET.items()}

NUM_TRAIT = {
 1: ("Leader, independent, confident, original thinker", "नेतृत्वकर्ता, स्वतंत्र, आत्मविश्वासी, मौलिक विचारक"),
 2: ("Sensitive, caring, imaginative, diplomatic", "संवेदनशील, स्नेही, कल्पनाशील, कूटनीतिक"),
 3: ("Wise, expressive, disciplined, natural teacher", "बुद्धिमान, अभिव्यक्तिशील, अनुशासित, स्वाभाविक शिक्षक"),
 4: ("Hard-working, unconventional, technical, sudden changes", "परिश्रमी, अलग सोच, तकनीकी, अचानक परिवर्तन"),
 5: ("Quick, communicative, business-minded, loves variety", "तेज़, संवादकुशल, व्यापारिक बुद्धि, विविधता-प्रिय"),
 6: ("Charming, artistic, family-loving, comfort-seeking", "आकर्षक, कलात्मक, परिवार-प्रिय, सुख-प्रिय"),
 7: ("Intuitive, spiritual, researcher, independent", "अंतर्ज्ञानी, आध्यात्मिक, शोधकर्ता, स्वतंत्र"),
 8: ("Patient, serious, karmic worker, late but solid success", "धैर्यवान, गंभीर, कर्मठ, देर से पर ठोस सफलता"),
 9: ("Energetic, courageous, humanitarian, quick-tempered", "ऊर्जावान, साहसी, मानवतावादी, शीघ्र क्रोधी"),
}
NUM_GIFT = {  # what a present number gives in the Lo Shu grid
 1: ("Self-expression and communication", "आत्म-अभिव्यक्ति व संवाद"), 2: ("Sensitivity, intuition, cooperation", "संवेदनशीलता, अंतर्ज्ञान, सहयोग"),
 3: ("Memory, imagination, learning", "स्मरण, कल्पना, अध्ययन"), 4: ("Order, method, practical skill", "व्यवस्था, विधि, व्यावहारिक कौशल"),
 5: ("Balance, willpower, centre of the grid", "संतुलन, इच्छाशक्ति, ग्रिड का केंद्र"), 6: ("Home, family, creativity", "घर, परिवार, सृजन"),
 7: ("Learning through experience, spirituality", "अनुभव से सीख, आध्यात्मिकता"), 8: ("Money sense, discipline, detail", "धन-बुद्धि, अनुशासन, सूक्ष्मता"),
 9: ("Ambition, idealism, energy", "महत्वाकांक्षा, आदर्श, ऊर्जा"),
}
MISSING = {  # challenge, remedy (colour · crystal · direction · mantra · habit)
 1: ("Hesitation in expressing self, low confidence", "संकोच, आत्मविश्वास में कमी",
     "Red/copper · Red Jasper · North · Sunday, Surya arghya + ॐ घृणि सूर्याय नमः 108 · speak first in meetings",
     "लाल/ताँबा · रेड जैस्पर · उत्तर · रविवार सूर्य अर्घ्य + ॐ घृणि सूर्याय नमः 108 · बैठकों में पहले बोलें"),
 2: ("Impatience, mood swings, overthinking", "अधीरता, मनोदशा में उतार-चढ़ाव, अधिक सोच",
     "White/silver · Moonstone · South-West · Monday, ॐ सों सोमाय नमः 108 · water in a silver glass",
     "सफ़ेद/चाँदी · मूनस्टोन · नैऋत्य · सोमवार, ॐ सों सोमाय नमः 108 · चाँदी के गिलास से जल"),
 3: ("Weak memory, scattered study, low imagination", "कमज़ोर स्मरण, बिखरा अध्ययन, कल्पना में कमी",
     "Yellow · Yellow Citrine · East · Thursday, ॐ बृं बृहस्पतये नमः 108 · read 15 minutes daily",
     "पीला · सिट्रीन · पूर्व · गुरुवार, ॐ बृं बृहस्पतये नमः 108 · प्रतिदिन 15 मिनट पढ़ें"),
 4: ("Disorder, lack of system, unfinished plans", "अव्यवस्था, प्रणाली की कमी, अधूरी योजनाएँ",
     "Blue/grey · Hematite · South-East · Saturday, ॐ रां राहवे नमः 108 · daily written to-do list",
     "नीला/स्लेटी · हेमेटाइट · आग्नेय · शनिवार, ॐ रां राहवे नमः 108 · प्रतिदिन लिखित कार्य-सूची"),
 5: ("Scattered energy, money ups and downs", "बिखरी ऊर्जा, धन में उतार-चढ़ाव",
     "Green · Green Aventurine · Centre of home kept open · Wednesday, ॐ बुं बुधाय नमः 108 · green grass to cows",
     "हरा · ग्रीन एवेन्चुरीन · घर का केंद्र खुला · बुधवार, ॐ बुं बुधाय नमः 108 · गाय को हरी घास"),
 6: ("Less home comfort, duties feel heavy", "घर में कम सुख, दायित्व भारी",
     "White/pink · Rose Quartz · North-West · Friday, ॐ शुं शुक्राय नमः 108 · fresh flowers at home",
     "सफ़ेद/गुलाबी · रोज़ क्वार्ट्ज़ · वायव्य · शुक्रवार, ॐ शुं शुक्राय नमः 108 · घर में ताज़े फूल"),
 7: ("Luck feels delayed, lessons through loss", "भाग्य में देरी, हानि से सीख",
     "Grey/white · Amethyst · West · feed dogs, ॐ कें केतवे नमः 108 · 10 minutes meditation",
     "स्लेटी/सफ़ेद · एमेथिस्ट · पश्चिम · कुत्तों को भोजन, ॐ कें केतवे नमः 108 · 10 मिनट ध्यान"),
 8: ("Weak money discipline, delays", "धन-अनुशासन में कमी, विलंब",
     "Navy/black · Black Obsidian · North-East clean · Saturday, ॐ शं शनैश्चराय नमः 108 · help workers",
     "गहरा नीला/काला · ब्लैक ऑब्सीडियन · ईशान साफ़ · शनिवार, ॐ शं शनैश्चराय नमः 108 · श्रमिकों की सहायता"),
 9: ("Low drive, unfinished goals, weak stamina", "कम ऊर्जा, अधूरे लक्ष्य, कमज़ोर सहनशक्ति",
     "Red · Carnelian · South · Tuesday, Hanuman Chalisa · daily exercise",
     "लाल · कार्नेलियन · दक्षिण · मंगलवार हनुमान चालीसा · प्रतिदिन व्यायाम"),
}
PLANES = [  # (name en, name hi, digits, full meaning, empty meaning)
 ("Mental 4-9-2", "मानसिक 4-9-2", (4, 9, 2), ("Sharp intellect and planning", "तीव्र बुद्धि व योजना"), ("Needs focus and study habits", "एकाग्रता व अध्ययन-अभ्यास चाहिए")),
 ("Emotional 3-5-7", "भावनात्मक 3-5-7", (3, 5, 7), ("Emotionally balanced and spiritual", "भावनात्मक संतुलन व आध्यात्मिकता"), ("Keeps feelings inside", "भावनाएँ भीतर रखते हैं")),
 ("Practical 8-1-6", "व्यावहारिक 8-1-6", (8, 1, 6), ("Practical, good with money and material life", "व्यावहारिक, धन व भौतिक जीवन में कुशल"), ("Ideas need a system to become results", "विचारों को परिणाम हेतु व्यवस्था चाहिए")),
 ("Thought 4-3-8", "विचार 4-3-8", (4, 3, 8), ("Good planner with practical ideas", "व्यावहारिक विचारों वाले योजनाकार"), ("Plan before acting", "कार्य से पहले योजना बनाएँ")),
 ("Will 9-5-1", "इच्छाशक्ति 9-5-1", (9, 5, 1), ("Strong determination", "दृढ़ निश्चय"), ("Build willpower with small daily goals", "छोटे दैनिक लक्ष्यों से इच्छाशक्ति बढ़ाएँ")),
 ("Action 2-7-6", "कर्म 2-7-6", (2, 7, 6), ("Turns plans into action", "योजनाओं को कार्य में बदलते हैं"), ("Delay in execution – work to deadlines", "निष्पादन में देरी – समय-सीमा से काम करें")),
 ("Golden 4-5-6", "स्वर्ण 4-5-6", (4, 5, 6), ("Wealth and property yoga", "धन व संपत्ति योग"), ("Wealth grows step by step", "धन धीरे-धीरे बढ़ता है")),
 ("Silver 2-5-8", "रजत 2-5-8", (2, 5, 8), ("Political/social success and influence", "सामाजिक सफलता व प्रभाव"), ("Avoid speculation; save steadily", "सट्टे से बचें; नियमित बचत")),
]
LOSHU_POS = [[4, 9, 2], [3, 5, 7], [8, 1, 6]]

KUA_DIR = {  # good: Sheng Chi, Tien Yi, Nien Yen, Fu Wei ; bad: Ho Hai, Wu Kwei, Lui Sha, Chueh Ming
 1: (["SE", "E", "S", "N"], ["W", "NE", "NW", "SW"]), 2: (["NE", "W", "NW", "SW"], ["E", "SE", "S", "N"]),
 3: (["S", "N", "SE", "E"], ["SW", "NW", "NE", "W"]), 4: (["N", "S", "E", "SE"], ["NW", "SW", "W", "NE"]),
 6: (["W", "NE", "SW", "NW"], ["SE", "E", "S", "N"]), 7: (["NW", "SW", "NE", "W"], ["N", "S", "SE", "E"]),
 8: (["SW", "NW", "W", "NE"], ["S", "N", "E", "SE"]), 9: (["E", "SE", "N", "S"], ["NE", "W", "SW", "NW"]),
}
DIR_HI = {"N": "उत्तर", "S": "दक्षिण", "E": "पूर्व", "W": "पश्चिम", "NE": "ईशान (उ-पू)", "NW": "वायव्य (उ-प)", "SE": "आग्नेय (द-पू)", "SW": "नैऋत्य (द-प)"}
KUA_USE = [("Wealth & success – face it while working", "धन व सफलता – काम करते समय इस ओर मुख"),
           ("Health – sleep with head this way", "स्वास्थ्य – इस ओर सिर करके सोएँ"),
           ("Relationships – family photos, bedroom", "संबंध – परिवार की तस्वीरें, शयनकक्ष"),
           ("Personal growth – study/meditation corner", "व्यक्तिगत विकास – अध्ययन/ध्यान कोना")]

SIGN_BODY = {1: ("head, eyes, blood pressure", "सिर, आँखें, रक्तचाप"), 2: ("throat, face, thyroid", "गला, चेहरा, थायरॉइड"),
             3: ("nerves, lungs, shoulders", "स्नायु, फेफड़े, कंधे"), 4: ("chest, stomach, emotions", "छाती, पेट, भावनाएँ"),
             5: ("heart, spine, vitality", "हृदय, रीढ़, जीवनशक्ति"), 6: ("digestion, intestines, skin", "पाचन, आँतें, त्वचा"),
             7: ("kidneys, lower back, skin", "गुर्दे, कमर, त्वचा"), 8: ("reproductive organs, hidden ailments", "प्रजनन अंग, गुप्त रोग"),
             9: ("hips, thighs, liver", "कूल्हे, जाँघ, यकृत"), 10: ("knees, bones, joints", "घुटने, हड्डियाँ, जोड़"),
             11: ("ankles, circulation, nerves", "टखने, रक्त संचार, स्नायु"), 12: ("feet, sleep, immunity", "पैर, नींद, रोग-प्रतिरोध")}
PLANET_BODY = {"Su": ("heart, eyes, bones", "हृदय, आँखें, हड्डियाँ"), "Mo": ("mind, sleep, fluids", "मन, नींद, जल तत्व"),
               "Ma": ("blood, injuries, inflammation", "रक्त, चोट, सूजन"), "Me": ("nerves, skin, speech", "स्नायु, त्वचा, वाणी"),
               "Ju": ("liver, weight, sugar", "यकृत, वज़न, शुगर"), "Ve": ("kidneys, hormones, throat", "गुर्दे, हार्मोन, गला"),
               "Sa": ("joints, teeth, chronic issues", "जोड़, दाँत, पुराने रोग"), "Ra": ("allergies, anxiety, unusual issues", "एलर्जी, चिंता, असामान्य रोग"),
               "Ke": ("infections, injuries, mystery ailments", "संक्रमण, चोट, अज्ञात रोग")}
CAREER = {"Su": ("Government, administration, leadership, medicine", "सरकार, प्रशासन, नेतृत्व, चिकित्सा"),
          "Mo": ("Hospitality, nursing, food, public dealing, travel", "आतिथ्य, नर्सिंग, खाद्य, जन-व्यवहार, यात्रा"),
          "Ma": ("Engineering, defence, police, sports, real estate", "इंजीनियरिंग, रक्षा, पुलिस, खेल, रियल एस्टेट"),
          "Me": ("Commerce, accounts, IT, writing, sales, media", "वाणिज्य, लेखा, आईटी, लेखन, बिक्री, मीडिया"),
          "Ju": ("Teaching, law, finance, banking, counselling", "शिक्षण, कानून, वित्त, बैंकिंग, परामर्श"),
          "Ve": ("Arts, fashion, design, beauty, luxury, entertainment", "कला, फ़ैशन, डिज़ाइन, सौंदर्य, विलासिता, मनोरंजन"),
          "Sa": ("Manufacturing, labour-intensive industry, oil, mining, service", "विनिर्माण, उद्योग, तेल, खनन, सेवा"),
          "Ra": ("Technology, research, foreign companies, aviation, data", "तकनीक, शोध, विदेशी कंपनियाँ, विमानन, डेटा"),
          "Ke": ("Research, spirituality, healing, coding, occult sciences", "शोध, आध्यात्म, उपचार, कोडिंग, गूढ़ विद्या")}
MANTRA = {"Su": "ॐ ह्रां ह्रीं ह्रौं सः सूर्याय नमः", "Mo": "ॐ श्रां श्रीं श्रौं सः चन्द्रमसे नमः", "Ma": "ॐ क्रां क्रीं क्रौं सः भौमाय नमः",
          "Me": "ॐ ब्रां ब्रीं ब्रौं सः बुधाय नमः", "Ju": "ॐ ग्रां ग्रीं ग्रौं सः गुरवे नमः", "Ve": "ॐ द्रां द्रीं द्रौं सः शुक्राय नमः",
          "Sa": "ॐ प्रां प्रीं प्रौं सः शनैश्चराय नमः", "Ra": "ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः", "Ke": "ॐ स्रां स्रीं स्रौं सः केतवे नमः"}
JAPA = {"Su": 7000, "Mo": 11000, "Ma": 10000, "Me": 9000, "Ju": 19000, "Ve": 16000, "Sa": 23000, "Ra": 18000, "Ke": 17000}
DAY = {"Su": ("Sunday", "रविवार"), "Mo": ("Monday", "सोमवार"), "Ma": ("Tuesday", "मंगलवार"), "Me": ("Wednesday", "बुधवार"),
       "Ju": ("Thursday", "गुरुवार"), "Ve": ("Friday", "शुक्रवार"), "Sa": ("Saturday", "शनिवार"), "Ra": ("Saturday", "शनिवार"), "Ke": ("Tuesday", "मंगलवार")}
DEITY = {"Su": ("Surya arghya at sunrise", "सूर्योदय पर सूर्य अर्घ्य"), "Mo": ("Shiva abhishek with milk", "दूध से शिव अभिषेक"),
         "Ma": ("Hanuman Chalisa", "हनुमान चालीसा"), "Me": ("Ganesha pooja, Vishnu Sahasranama", "गणेश पूजा, विष्णु सहस्रनाम"),
         "Ju": ("Guru/Vishnu pooja, respect teachers", "गुरु/विष्णु पूजा, गुरुजनों का सम्मान"), "Ve": ("Lakshmi pooja, Shri Suktam", "लक्ष्मी पूजा, श्री सूक्त"),
         "Sa": ("Shani/Hanuman pooja, serve the elderly", "शनि/हनुमान पूजा, वृद्धों की सेवा"), "Ra": ("Durga pooja, feed dogs", "दुर्गा पूजा, कुत्तों को भोजन"),
         "Ke": ("Ganesha pooja, meditation", "गणेश पूजा, ध्यान")}
DONATE = {"Su": ("wheat, jaggery, copper", "गेहूँ, गुड़, ताँबा"), "Mo": ("rice, milk, white cloth", "चावल, दूध, सफ़ेद वस्त्र"),
          "Ma": ("red lentils, jaggery", "मसूर दाल, गुड़"), "Me": ("green moong, green cloth", "हरी मूंग, हरा वस्त्र"),
          "Ju": ("chana dal, turmeric, books", "चने की दाल, हल्दी, पुस्तकें"), "Ve": ("curd, rice, white sweets", "दही, चावल, सफ़ेद मिठाई"),
          "Sa": ("black sesame, mustard oil, blanket", "काले तिल, सरसों तेल, कंबल"), "Ra": ("blue cloth, coconut, food to dogs", "नीला वस्त्र, नारियल, कुत्तों को भोजन"),
          "Ke": ("blanket, food to dogs", "कंबल, कुत्तों को भोजन")}
RUDRA = {"Su": "1/12", "Mo": "2", "Ma": "3", "Me": "4", "Ju": "5", "Ve": "6", "Sa": "7", "Ra": "8", "Ke": "9"}
METAL_FINGER = {"Su": ("gold/copper, ring finger, Sunday", "सोना/ताँबा, अनामिका, रविवार"), "Mo": ("silver, little finger, Monday", "चाँदी, कनिष्ठा, सोमवार"),
                "Ma": ("gold/copper, ring finger, Tuesday", "सोना/ताँबा, अनामिका, मंगलवार"), "Me": ("gold, little finger, Wednesday", "सोना, कनिष्ठा, बुधवार"),
                "Ju": ("gold, index finger, Thursday", "सोना, तर्जनी, गुरुवार"), "Ve": ("silver/platinum, middle finger, Friday", "चाँदी/प्लैटिनम, मध्यमा, शुक्रवार"),
                "Sa": ("silver/panchdhatu, middle finger, Saturday", "चाँदी/पंचधातु, मध्यमा, शनिवार"), "Ra": ("silver/panchdhatu, middle finger, Saturday", "चाँदी/पंचधातु, मध्यमा, शनिवार"),
                "Ke": ("silver/panchdhatu, little finger, Tuesday", "चाँदी/पंचधातु, कनिष्ठा, मंगलवार")}
CRYSTAL = {1: ("Red Jasper", "रेड जैस्पर"), 2: ("Moonstone", "मूनस्टोन"), 3: ("Citrine", "सिट्रीन"), 4: ("Hematite", "हेमेटाइट"), 5: ("Green Aventurine", "ग्रीन एवेन्चुरीन"),
           6: ("Rose Quartz", "रोज़ क्वार्ट्ज़"), 7: ("Amethyst", "एमेथिस्ट"), 8: ("Black Obsidian", "ब्लैक ऑब्सीडियन"), 9: ("Carnelian", "कार्नेलियन")}
SWITCH = {"career": "REACH – SUCCESS – DONE – CHARM – TOGETHER – DIVINE", "money": "COUNT – FIND – DIVINE – RICH – SAVE – GOLD",
          "health": "DIVINE – HEAL – RELAX – ON", "study": "FIND – ADJUST – ON – CRYSTAL – DIVINE"}
PY_MEANING = {1: ("New beginnings – start, lead, launch", "नई शुरुआत – आरंभ, नेतृत्व, लॉन्च"), 2: ("Partnerships, patience, cooperation", "साझेदारी, धैर्य, सहयोग"),
              3: ("Expression, learning, social growth", "अभिव्यक्ति, अध्ययन, सामाजिक विकास"), 4: ("Hard work, foundations, discipline", "परिश्रम, नींव, अनुशासन"),
              5: ("Change, travel, freedom", "परिवर्तन, यात्रा, स्वतंत्रता"), 6: ("Home, family, responsibility", "घर, परिवार, ज़िम्मेदारी"),
              7: ("Reflection, study, inner growth", "चिंतन, अध्ययन, आंतरिक विकास"), 8: ("Money, power, results of effort", "धन, शक्ति, प्रयास का फल"),
              9: ("Completion – close old chapters", "पूर्णता – पुराने अध्याय बंद करें")}

"""Bhagya Darpan rules engine: turns a Chart into graded, bilingual findings.

Every finding is a dict with: tone ('G' favourable, 'A' mixed, 'R' take care),
en/hi text, and a 'why' reason so the report can show its evidence.
"""
import datetime as dt
from .astro import Chart, PLANETS, transit_signs, kp_lords, DASHA_ORDER
from .rules_data import *

P7 = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa"]


def pn(p, lang):
    return PNAME[p][0 if lang == "en" else 1]


def hn(h, lang):  # ordinal house name
    if lang == "hi":
        return f"{h}वें भाव"
    return f"{h}{'st' if h == 1 else 'nd' if h == 2 else 'rd' if h == 3 else 'th'}"


def rel(a, b):
    """House of b counted from a (1..12)."""
    return (b - a) % 12 + 1


class Engine:
    def __init__(self, chart: Chart, vargas=None):
        self.c = chart
        self.v = vargas or {}
        c = chart
        self.lord = {h: SIGN_LORD[c.house_sign(h)] for h in range(1, 13)}
        self.owns = {p: [h for h in range(1, 13) if self.lord[h] == p] for p in PLANETS}

    # ------------------------------------------------------------------ basics
    def dignity(self, p, sign=None, deg=None):
        s = sign or self.c.sign[p]
        d = self.c.deg_in_sign(p) if deg is None else deg
        if EXALT.get(p) == s: return "exalted"
        if DEBIL.get(p) == s: return "debilitated"
        m = MOOLA.get(p)
        if m and m[0] == s and m[1] <= d < m[2]: return "moolatrikona"
        if s in OWN.get(p, []): return "own"
        lord = SIGN_LORD[s]
        if lord in FRIENDS.get(p, []): return "friend"
        if lord in ENEMIES.get(p, []): return "enemy"
        return "neutral"

    def aspects(self, p):
        """Houses (from lagna) aspected by planet p (Parashari graha drishti)."""
        h = self.c.house[p]
        offs = [7] + SPECIAL_ASPECT.get(p, [])
        return {(h + o - 2) % 12 + 1 for o in offs}

    def aspected_by(self, house):
        return [p for p in PLANETS if p not in ("Ra", "Ke") and house in self.aspects(p)]

    def conj(self, a, b):
        return self.c.sign[a] == self.c.sign[b]

    def associated(self, a, b):
        """Conjunction, mutual aspect or sign exchange (Parashari sambandha)."""
        if a == b: return None
        c = self.c
        if self.conj(a, b): return "conjunction"
        if c.house[b] in self.aspects(a) and c.house[a] in self.aspects(b): return "mutual aspect"
        if SIGN_LORD[c.sign[a]] == b and SIGN_LORD[c.sign[b]] == a: return "exchange"
        return None

    def combust(self, p):
        if p not in COMBUST: return False
        orb = COMBUST_RETRO.get(p, COMBUST[p]) if self.c.retro.get(p) else COMBUST[p]
        d = abs((self.c.lon_[p] - self.c.lon_["Su"] + 180) % 360 - 180)
        return d <= orb

    def functional(self, p):
        """BPHS ch.34 functional nature for this Lagna: 'yogakaraka','benefic','neutral','malefic'."""
        if p in ("Ra", "Ke"):
            return self.functional(SIGN_LORD[self.c.sign[p]]) if SIGN_LORD[self.c.sign[p]] not in ("Ra", "Ke") else "neutral"
        hs = set(self.owns[p])
        kendra = hs & {4, 7, 10}; trik = hs & {5, 9}
        if kendra and trik: return "yogakaraka"
        if 1 in hs: return "benefic"
        # Dual lordship with a dusthana: the moolatrikona sign decides (classical rule)
        if len(hs) == 2 and hs & {6, 8, 12} and p in MOOLA:
            mt_house = (MOOLA[p][0] - self.c.lagna) % 12 + 1
            if mt_house in {5, 9}: return "benefic"
            if mt_house in {3, 6, 8, 11}: return "malefic"
        if trik: return "benefic"
        if hs & {3, 6, 11} or (8 in hs): return "malefic"
        if kendra and p in NATURAL_BENEFIC:  # Kendradhipati dosha
            return "mixed"
        return "neutral"

    def strength_note(self, p):
        """A compact 0-10 strength from dignity, house, combustion, D9."""
        s = {"exalted": 4, "moolatrikona": 3.5, "own": 3, "friend": 2, "neutral": 1.5, "enemy": 0.5, "debilitated": 0}[self.dignity(p)]
        h = self.c.house[p]
        s += 2.5 if h in KENDRA | TRIKONA else 1.5 if h in {3, 11, 2} else 0
        if p == "Su" and h == 10 or p == "Mo" and h == 4 or p in ("Ju", "Me") and h == 1 or p == "Sa" and h == 7 or p in ("Ma",) and h == 10 or p == "Ve" and h == 4:
            s += 1.5  # dig-bala
        if self.combust(p): s -= 1.5
        if "D9" in self.v and p in self.v["D9"]:
            d9 = self.v["D9"][p]
            if d9 == self.c.sign[p]: s += 1.5  # vargottama
            dg = self.dignity(p, d9, 15)
            s += {"exalted": 1.5, "own": 1, "moolatrikona": 1, "friend": 0.5, "debilitated": -1.5, "enemy": -0.5}.get(dg, 0)
        return max(0, min(10, round(s, 1)))

    # ------------------------------------------------------------------ yogas
    def yogas(self):
        c, out = self.c, []
        def add(tone, en, hi, why_en, why_hi, key):
            out.append(dict(tone=tone, en=en, hi=hi, why_en=why_en, why_hi=why_hi, key=key))
        # Pancha Mahapurusha (Phaladeepika 6.1)
        mp = {"Ma": ("Ruchaka", "रुचक"), "Me": ("Bhadra", "भद्र"), "Ju": ("Hamsa", "हंस"), "Ve": ("Malavya", "मालव्य"), "Sa": ("Shasha", "शश")}
        for p, (en, hi) in mp.items():
            if c.house[p] in KENDRA and self.dignity(p) in ("own", "exalted", "moolatrikona"):
                add("G", f"{en} Mahapurusha yoga", f"{hi} महापुरुष योग", f"{pn(p,'en')} in own/exalted sign in a kendra", f"{pn(p,'hi')} केंद्र में स्व/उच्च राशि", "mahapurusha")
        # Gajakesari (Jupiter in kendra from Moon)
        if rel(c.sign["Mo"], c.sign["Ju"]) in KENDRA:
            weak = self.dignity("Ju") == "debilitated" or self.combust("Ju")
            add("A" if weak else "G", "Gajakesari yoga", "गजकेसरी योग", f"Jupiter in the {hn(rel(c.sign['Mo'], c.sign['Ju']),'en')} from Moon", f"गुरु चंद्र से {rel(c.sign['Mo'], c.sign['Ju'])}वें", "gajakesari")
        # Budhaditya
        if self.conj("Su", "Me"):
            add("A" if self.combust("Me") else "G", "Budhaditya yoga", "बुधादित्य योग", "Sun with Mercury" + (" (Mercury combust: partial)" if self.combust("Me") else ""), "सूर्य-बुध युति" + (" (बुध अस्त: आंशिक)" if self.combust("Me") else ""), "budhaditya")
        # Chandra-Mangala
        if self.associated("Mo", "Ma") in ("conjunction", "mutual aspect"):
            add("G", "Chandra-Mangala yoga", "चंद्र-मंगल योग", "Moon and Mars associated – earning drive", "चंद्र-मंगल संबंध – कमाने की प्रबल इच्छा", "chandramangala")
        # Raja yogas: kendra lord + trikona lord (BPHS ch.41)
        seen = set()
        for k in (1, 4, 7, 10):
            for t in (5, 9):
                a, b = self.lord[k], self.lord[t]
                if a == b:
                    if k != 1 and (a, a) not in seen:
                        seen.add((a, a))
                        add("G", f"Yogakaraka {pn(a,'en')}", f"योगकारक {pn(a,'hi')}", f"{pn(a,'en')} rules both the {hn(k,'en')} and {hn(t,'en')}", f"{pn(a,'hi')} {k}वें व {t}वें दोनों का स्वामी", "yogakaraka")
                    continue
                r = self.associated(a, b)
                if r and frozenset((a, b)) not in seen:
                    seen.add(frozenset((a, b)))
                    nm = ("Dharma-Karmadhipati Raja yoga", "धर्म-कर्माधिपति राज योग") if {k, t} == {10, 9} else ("Raja yoga", "राज योग")
                    add("G", nm[0], nm[1], f"{hn(k,'en')} lord {pn(a,'en')} and {hn(t,'en')} lord {pn(b,'en')} in {r}",
                        f"{k}वें भाव के स्वामी {pn(a,'hi')} व {t}वें भाव के स्वामी {pn(b,'hi')} का संबंध", "raja")
        # Dhana yogas: lords of 2/11 with 1/5/9
        for x in (2, 11):
            for y in (1, 5, 9):
                a, b = self.lord[x], self.lord[y]
                if a != b and self.associated(a, b) and frozenset((a, b, "dh")) not in seen:
                    seen.add(frozenset((a, b, "dh")))
                    add("G", "Dhana yoga", "धन योग", f"{hn(x,'en')} lord {pn(a,'en')} linked with {hn(y,'en')} lord {pn(b,'en')}", f"{x}वें भाव के स्वामी {pn(a,'hi')} का {y}वें भाव के स्वामी {pn(b,'hi')} से संबंध", "dhana")
            # lord of 5/9 placed in 11 or 2
        for y in (5, 9):
            if c.house[self.lord[y]] in (2, 11):
                add("G", "Dhana yoga", "धन योग", f"{hn(y,'en')} lord {pn(self.lord[y],'en')} in the {hn(c.house[self.lord[y]],'en')}", f"{y}वें भाव के स्वामी {pn(self.lord[y],'hi')} {c.house[self.lord[y]]}वें भाव में", "dhana")
        # Bhagya: lagna lord with 9th lord
        if self.lord[1] != self.lord[9] and self.associated(self.lord[1], self.lord[9]):
            add("G", "Bhagya yoga", "भाग्य योग", f"Lagna lord {pn(self.lord[1],'en')} with 9th lord {pn(self.lord[9],'en')}", f"लग्नेश {pn(self.lord[1],'hi')} व नवमेश {pn(self.lord[9],'hi')} का संबंध", "bhagya")
        # Viparita raja yogas
        vn = {6: ("Harsha", "हर्ष"), 8: ("Sarala", "सरल"), 12: ("Vimala", "विमल")}
        for h, (en, hi) in vn.items():
            p = self.lord[h]
            if c.house[p] in DUSTHANA and not (set(self.owns[p]) & {1, 5, 9}):
                add("G", f"{en} Viparita Raja yoga", f"{hi} विपरीत राज योग", f"{hn(h,'en')} lord {pn(p,'en')} in the {hn(c.house[p],'en')}", f"{h}वें भाव के स्वामी {pn(p,'hi')} {c.house[p]}वें भाव में", "viparita")
        # Parivartana
        for i, a in enumerate(P7):
            for b in P7[i + 1:]:
                if SIGN_LORD[c.sign[a]] == b and SIGN_LORD[c.sign[b]] == a:
                    add("G", "Parivartana (exchange) yoga", "परिवर्तन योग", f"{pn(a,'en')} and {pn(b,'en')} exchange signs", f"{pn(a,'hi')} व {pn(b,'hi')} का राशि परिवर्तन", "parivartana")
        # Neecha bhanga (Phaladeepika 7.26)
        for p in P7:
            if self.dignity(p) == "debilitated":
                dl, el = SIGN_LORD[c.sign[p]], SIGN_LORD[EXALT[p]]
                canc = [q for q in (dl, el) if c.house[q] in KENDRA or rel(c.sign["Mo"], c.sign[q]) in KENDRA]
                if canc:
                    add("G", f"Neecha-bhanga of {pn(p,'en')}", f"{pn(p,'hi')} का नीच-भंग", f"debility cancelled by {pn(canc[0],'en')} in a kendra", f"{pn(canc[0],'hi')} केंद्र में – नीच भंग", "neechabhanga")
                else:
                    add("R", f"Debilitated {pn(p,'en')}", f"नीच {pn(p,'hi')}", f"{pn(p,'en')} in {SIGNS[c.sign[p]-1][0]} without cancellation", f"{pn(p,'hi')} {SIGNS[c.sign[p]-1][1]} में, भंग नहीं", "neecha")
        # Named yogas of BPHS ch.36 / Jataka Parijata ch.7 / Phaladeepika ch.6
        ll_strong = self.strength_note(self.lord[1]) >= 5
        def mk(a, b): return rel(c.sign[a], c.sign[b]) in KENDRA
        l9 = self.lord[9]
        if c.house[l9] in KENDRA | TRIKONA and self.dignity(l9) in ("own", "exalted", "moolatrikona") and ll_strong:
            add("G", "Lakshmi yoga", "लक्ष्मी योग", "9th lord strong in a kendra/trikona, Lagna lord strong", "नवमेश केंद्र/त्रिकोण में बली, लग्नेश बली", "lakshmi")
        if mk(self.lord[4], self.lord[9]) and self.lord[4] != self.lord[9] and ll_strong:
            add("G", "Kahala yoga", "कहल योग", "4th and 9th lords in mutual kendras, Lagna lord strong", "चतुर्थेश-नवमेश परस्पर केंद्र में, लग्नेश बली", "kahala")
        if mk(self.lord[5], self.lord[6]) and self.lord[5] != self.lord[6] and ll_strong:
            add("G", "Sankha yoga", "शंख योग", "5th and 6th lords in mutual kendras, Lagna lord strong", "पंचमेश-षष्ठेश परस्पर केंद्र में, लग्नेश बली", "sankha")
        ben_k = [p for p in ("Ju", "Ve", "Me", "Mo") if c.house[p] in KENDRA]
        if ben_k and not any(c.house[p] in (6, 8) for p in ("Su", "Ma", "Sa", "Ra", "Ke")):
            add("G", "Parvata yoga", "पर्वत योग", "benefics in kendras, 6th and 8th free of malefics", "केंद्र में शुभ ग्रह, 6/8 पापरहित", "parvata")
        if all(c.house[p] in KENDRA | TRIKONA | {2} for p in ("Ju", "Ve", "Me")) and self.dignity("Ju") in ("own", "exalted", "moolatrikona", "friend"):
            add("G", "Saraswati yoga", "सरस्वती योग", "Jupiter, Venus, Mercury in kendra/trikona/2nd, Jupiter strong", "गुरु, शुक्र, बुध केंद्र/त्रिकोण/द्वितीय में, गुरु बली", "saraswati")
        if c.house[self.lord[7]] == 10 and self.dignity(self.lord[7]) == "exalted" and self.associated(self.lord[10], self.lord[9]):
            add("G", "Shrinatha yoga", "श्रीनाथ योग", "exalted 7th lord in the 10th, 10th lord with 9th lord", "उच्च सप्तमेश दशम में, दशमेश-नवमेश संबंध", "shrinatha")
        # Lunar yogas (Saravali ch.13)
        s2 = [p for p in ("Ma", "Me", "Ju", "Ve", "Sa") if rel(c.sign["Mo"], c.sign[p]) == 2]
        s12 = [p for p in ("Ma", "Me", "Ju", "Ve", "Sa") if rel(c.sign["Mo"], c.sign[p]) == 12]
        if s2 and s12: add("G", "Durudhara yoga", "दुरुधरा योग", "planets on both sides of the Moon", "चंद्र के दोनों ओर ग्रह", "durudhara")
        elif s2: add("G", "Sunapha yoga", "सुनफा योग", f"{', '.join(pn(p,'en') for p in s2)} in 2nd from Moon", f"चंद्र से दूसरे भाव में {', '.join(pn(p,'hi') for p in s2)}", "sunapha")
        elif s12: add("G", "Anapha yoga", "अनफा योग", f"{', '.join(pn(p,'en') for p in s12)} in 12th from Moon", f"चंद्र से बारहवें भाव में {', '.join(pn(p,'hi') for p in s12)}", "anapha")
        else:
            cancelled = any(c.house[p] in KENDRA for p in P7 if p != "Mo") or c.house["Mo"] in KENDRA
            add("A" if cancelled else "R", "Kemadruma yoga" + (" (cancelled)" if cancelled else ""), "केमद्रुम योग" + (" (भंग)" if cancelled else ""),
                "no planet beside the Moon" + ("; cancelled by kendra planets" if cancelled else ""), "चंद्र के दोनों ओर कोई ग्रह नहीं" + ("; केंद्र ग्रहों से भंग" if cancelled else ""), "kemadruma")
        ad = [p for p in ("Me", "Ju", "Ve") if rel(c.sign["Mo"], c.sign[p]) in (6, 7, 8)]
        if len(ad) >= 2: add("G", "Adhi yoga", "अधि योग", "benefics in 6/7/8 from Moon", "चंद्र से 6/7/8 में शुभ ग्रह", "adhi")
        for base, lbl in (("La", ("Lagna", "लग्न")), ("Mo", ("Moon", "चंद्र"))):
            bs = c.lagna if base == "La" else c.sign["Mo"]
            ben = [p for p in ("Ju", "Ve", "Me") if rel(bs, c.sign[p]) == 10]
            if ben:
                add("G", "Amala yoga", "अमल योग", f"{pn(ben[0],'en')} in 10th from {lbl[0]}", f"{lbl[1]} से दशम में {pn(ben[0],'hi')}", "amala"); break
        # Solar yogas
        v2 = [p for p in ("Ma", "Me", "Ju", "Ve", "Sa") if rel(c.sign["Su"], c.sign[p]) == 2]
        v12 = [p for p in ("Ma", "Me", "Ju", "Ve", "Sa") if rel(c.sign["Su"], c.sign[p]) == 12]
        if v2 and v12: add("G", "Ubhayachari yoga", "उभयचरी योग", "planets on both sides of the Sun", "सूर्य के दोनों ओर ग्रह", "ubhayachari")
        elif v2: add("G", "Vesi yoga", "वेशि योग", f"{pn(v2[0],'en')} in 2nd from Sun", f"सूर्य से दूसरे में {pn(v2[0],'hi')}", "vesi")
        elif v12: add("G", "Vasi yoga", "वाशि योग", f"{pn(v12[0],'en')} in 12th from Sun", f"सूर्य से बारहवें में {pn(v12[0],'hi')}", "vasi")
        # Dig-bala
        db = {"Su": 10, "Ma": 10, "Mo": 4, "Ve": 4, "Ju": 1, "Me": 1, "Sa": 7}
        for p, h in db.items():
            if c.house[p] == h:
                add("G", f"Dig-bala {pn(p,'en')}", f"दिग्बली {pn(p,'hi')}", f"{pn(p,'en')} in the {hn(h,'en')} house – directional strength", f"{pn(p,'hi')} {h}वें भाव में – दिशा बल", "digbala")
        # Vargottama
        if "D9" in self.v:
            for p in PLANETS:
                if self.v["D9"].get(p) == c.sign[p]:
                    add("G", f"Vargottama {pn(p,'en')}", f"वर्गोत्तम {pn(p,'hi')}", "same sign in D1 and D9", "D1 व D9 में एक ही राशि", "vargottama")
        return out

    # ------------------------------------------------------------------ doshas
    def doshas(self):
        c, out = self.c, []
        def add(tone, en, hi, why_en, why_hi, key):
            out.append(dict(tone=tone, en=en, hi=hi, why_en=why_en, why_hi=why_hi, key=key))
        # Mangal dosha from Lagna, Moon, Venus with classical exceptions
        mh = {1, 2, 4, 7, 8, 12}
        refs = [("Lagna", "लग्न", c.lagna), ("Moon", "चंद्र", c.sign["Mo"]), ("Venus", "शुक्र", c.sign["Ve"])]
        hits = [(en, hi) for en, hi, s in refs if rel(s, c.sign["Ma"]) in mh]
        exc = []
        if self.dignity("Ma") in ("own", "exalted", "moolatrikona"): exc.append(("Mars in own/exalted sign", "मंगल स्व/उच्च राशि में"))
        if self.conj("Ma", "Ju") or c.house["Ma"] in self.aspects("Ju"): exc.append(("Jupiter's aspect/conjunction", "गुरु की दृष्टि/युति"))
        if c.sign["Ma"] in (4, 5) and rel(c.lagna, c.sign["Ma"]) in (2, 8, 12): exc.append(("Mars in Cancer/Leo", "मंगल कर्क/सिंह में"))
        if not hits:
            add("G", "Mangal dosha: not present", "मंगल दोष: नहीं", f"Mars in the {hn(c.house['Ma'],'en')} from Lagna, {hn(rel(c.sign['Mo'], c.sign['Ma']),'en')} from Moon, {hn(rel(c.sign['Ve'], c.sign['Ma']),'en')} from Venus",
                f"मंगल लग्न से {c.house['Ma']}, चंद्र से {rel(c.sign['Mo'], c.sign['Ma'])}, शुक्र से {rel(c.sign['Ve'], c.sign['Ma'])}वें", "mangal")
        else:
            tone = "A" if exc else "R"
            add(tone, "Mangal dosha" + (" (reduced)" if exc else ""), "मंगल दोष" + (" (शमित)" if exc else ""),
                "from " + ", ".join(h[0] for h in hits) + ("; reduced by " + ", ".join(e[0] for e in exc) if exc else ""),
                ", ".join(h[1] for h in hits) + " से" + ("; शमन: " + ", ".join(e[1] for e in exc) if exc else ""), "mangal")
        # Kaal Sarp: all 7 planets strictly on one side of the Rahu-Ketu axis
        ra = c.lon_["Ra"]
        side = [((c.lon_[p] - ra) % 360) < 180 for p in P7]
        if all(side) or not any(side):
            add("R", "Kaal Sarp yoga", "काल सर्प योग", "all seven planets lie on one side of the Rahu–Ketu axis", "सातों ग्रह राहु-केतु अक्ष के एक ओर", "kaalsarp")
        else:
            out_p = [p for p, s in zip(P7, side) if s != (sum(side) > 3)]
            add("G", "Kaal Sarp: not present", "काल सर्प: नहीं", f"{', '.join(pn(p,'en') for p in out_p)} outside the Rahu–Ketu hemisphere", f"{', '.join(pn(p,'hi') for p in out_p)} राहु-केतु घेरे से बाहर", "kaalsarp")
        # Node conjunctions
        for n in ("Ra", "Ke"):
            if self.conj("Ju", n): add("R", "Guru-Chandal yoga", "गुरु-चांडाल योग", f"Jupiter with {pn(n,'en')}", f"गुरु {pn(n,'hi')} के साथ", "guruchandal")
            for l in ("Su", "Mo"):
                if self.conj(l, n): add("R", "Grahan yoga", "ग्रहण योग", f"{pn(l,'en')} with {pn(n,'en')}", f"{pn(l,'hi')} {pn(n,'hi')} के साथ", "grahan")
        if self.conj("Sa", "Ra"): add("R", "Shrapit yoga", "श्रापित योग", "Saturn with Rahu", "शनि राहु के साथ", "shrapit")
        if c.house["Ra"] == 9 or (self.conj("Su", "Ra") or self.conj("Su", "Sa")) and c.house["Su"] in (9, 1, 5, 10):
            add("A", "Pitra dosha indication", "पितृ दोष संकेत", "Sun/9th house with Rahu or Saturn", "सूर्य/नवम भाव पर राहु या शनि", "pitra")
        if self.conj("Ma", "Sa"):
            add("A", "Mars–Saturn conjunction", "मंगल-शनि युति", f"together in the {hn(c.house['Ma'],'en')} – effort vs. delay", f"{c.house['Ma']}वें भाव में साथ – प्रयास बनाम विलंब", "masa")
        for p in P7:
            if p != "Su" and self.combust(p):
                add("A", f"Combust {pn(p,'en')}", f"अस्त {pn(p,'hi')}", f"within {COMBUST[p]}° of the Sun", f"सूर्य से {COMBUST[p]}° के भीतर", "combust")
        return out

    # ------------------------------------------------------------------ house lords
    def bhavesh(self):
        c, rows = self.c, []
        for h in range(1, 13):
            p = self.lord[h]; ph = c.house[p]; dg = self.dignity(p)
            spec = BHAVESH_SPECIAL.get((h, ph))
            if spec:
                en, hi = spec
            else:
                e0 = PLACEMENT_EFFECT[ph][0]
                en = f"{e0[0].upper()}{e0[1:]}."
                hi = f"{PLACEMENT_EFFECT[ph][1]}।"
            if ph in DUSTHANA and h not in DUSTHANA:
                tone = "G" if dg in ("own", "exalted", "moolatrikona") else "A" if dg in ("friend", "neutral") else "R"
            elif h in DUSTHANA and ph in DUSTHANA:
                tone = "G"
            elif ph in KENDRA | TRIKONA | {11}:
                tone = "A" if dg in ("debilitated", "enemy") else "G"
            else:
                tone = "A"
            if dg in ("exalted", "own", "moolatrikona"):
                en += " Strong lord – results come fully."; hi += " बलवान स्वामी – पूर्ण फल।"
            elif dg == "debilitated":
                en += " Weak lord – needs remedy."; hi += " निर्बल स्वामी – उपाय आवश्यक।"
            rows.append(dict(h=h, lord=p, placed=ph, dignity=dg, tone=tone, en=en, hi=hi))
        return rows

    # ------------------------------------------------------------------ KP
    def kp(self):
        c = self.c
        cusp = c.kp_cusps
        # Placidus occupancy
        def occ(p):
            L = c.kp_lon[p]
            for h in range(1, 13):
                a, b = cusp[h], cusp[h % 12 + 1]
                if (L - a) % 360 < (b - a) % 360: return h
        occupy = {p: occ(p) for p in PLANETS}
        owns = {p: [h for h in range(1, 13) if SIGN_LORD[int(cusp[h] // 30) + 1] == p] for p in PLANETS}
        def sig(p):
            """Houses signified by p (KP four-level, condensed): its star lord's houses first, then its own."""
            _, star, _, _ = kp_lords(c.kp_lon[p])
            if p in ("Ra", "Ke"):
                disp = SIGN_LORD[int(c.kp_lon[p] // 30) + 1]
                own = {occupy[p], occupy[disp], *owns[disp]}
            else:
                own = {occupy[p], *owns[p]}
            if star in ("Ra", "Ke"):
                d2 = SIGN_LORD[int(c.kp_lon[star] // 30) + 1]
                st = {occupy[star], occupy[d2], *owns[d2]}
            else:
                st = {occupy[star], *owns[star]}
            return st, own
        res = []
        for key, (en, hi), cu, good, bad in KP_EVENTS:
            _, star, sub, _ = kp_lords(cusp[cu])
            st, own = sig(sub)
            allh = st | own
            g = sorted(allh & set(good)); b = sorted(allh & set(bad))
            if st & set(good) and len(g) >= len(b): tone = "G"
            elif g: tone = "A"
            else: tone = "R"
            res.append(dict(key=key, en=en, hi=hi, cusp=cu, csl=sub, star=star, sig=sorted(allh), good=g, bad=b, tone=tone))
        return res, occupy

    # ------------------------------------------------------------------ ashtakavarga
    def ashtakavarga(self):
        c = self.c
        pos = {p: c.sign[p] for p in P7}; pos["La"] = c.lagna
        bav = {}
        for p, contrib in BAV.items():
            row = [0] * 12
            for k, hs in contrib.items():
                for h in hs:
                    row[(pos[k] + h - 2) % 12] += 1
            assert sum(row) == BAV_TOTAL[p], (p, sum(row))
            bav[p] = row  # index = sign-1
        sav = [sum(bav[p][i] for p in bav) for i in range(12)]
        assert sum(sav) == 337
        return bav, sav

    # ------------------------------------------------------------------ gemstones
    def gem_check(self, p, as_dasha=False):
        """Returns (ok, reasons_en, reasons_hi). Implements the project rule: D1 + D9 checks."""
        c = self.c; ok = True; en = []; hi = []
        h = c.house[p]
        good_h = {3, 6, 10, 11} if p in ("Ra", "Ke") else (KENDRA | TRIKONA | {11, 2, 3})
        if h in good_h: en.append(f"D1 {hn(h,'en')} house ✓"); hi.append(f"D1 {h}वाँ भाव ✓")
        else: ok = False; en.append(f"D1 {hn(h,'en')} house ✗"); hi.append(f"D1 {h}वाँ भाव ✗")
        if p not in ("Ra", "Ke"):
            dg = self.dignity(p)
            if dg == "debilitated": ok = False; en.append("debilitated ✗"); hi.append("नीच ✗")
            if self.functional(p) == "malefic" and 1 not in self.owns[p]: ok = False; en.append("functional malefic ✗"); hi.append("कारक-अशुभ ✗")
            if p != "Su" and self.combust(p): en.append("combust (weak)"); hi.append("अस्त (निर्बल)")
        else:
            disp = SIGN_LORD[c.sign[p]]; nl = DASHA_ORDER[int(c.lon_[p] // (360 / 27)) % 9]
            if c.house[disp] in DUSTHANA and c.house[disp] != 6: ok = False; en.append(f"dispositor {pn(disp,'en')} in dusthana ✗"); hi.append(f"राशि स्वामी {pn(disp,'hi')} दुःस्थान में ✗")
            else: en.append(f"dispositor {pn(disp,'en')} in {hn(c.house[disp],'en')} ✓"); hi.append(f"राशि स्वामी {pn(disp,'hi')} {c.house[disp]}वें ✓")
            en.append(f"star lord {pn(nl,'en')}"); hi.append(f"नक्षत्र स्वामी {pn(nl,'hi')}")
            if self.conj(p, "Su") or self.conj(p, "Mo"): ok = False; en.append("with Sun/Moon ✗"); hi.append("सूर्य/चंद्र के साथ ✗")
        if "D9" in self.v and p in self.v["D9"]:
            d9 = self.v["D9"][p]; d9h = rel(self.v["D9"]["La"], d9)
            bad9 = d9h in DUSTHANA or DEBIL.get(p) == d9
            if bad9: ok = False; en.append(f"D9 {hn(d9h,'en')} ✗"); hi.append(f"D9 {d9h}वाँ ✗")
            else: en.append(f"D9 {hn(d9h,'en')} ({SIGNS[d9-1][0]}) ✓"); hi.append(f"D9 {d9h}वाँ ({SIGNS[d9-1][1]}) ✓")
        return ok, en, hi

    def gemstones(self, when):
        md, ad, _ = self.c.running(when)
        ll = self.lord[1]
        rec = []
        ok, en, hi = self.gem_check(ll)
        rec.append(dict(p=ll, role=("Lagna lord (life stone)", "लग्नेश (जीवन रत्न)"), ok=ok, en=en, hi=hi))
        if md != ll:
            ok2, en2, hi2 = self.gem_check(md, True)
            clash = md in GEM_CLASH.get(ll, set()) or ll in GEM_CLASH.get(md, set())
            if clash: ok2 = False; en2.append(f"clashes with {GEM[ll][0]} ✗"); hi2.append(f"{GEM[ll][1]} से विरोध ✗")
            rec.append(dict(p=md, role=("Running Mahadasha lord (period stone)", "चल रही महादशा स्वामी (दशा रत्न)"), ok=ok2, en=en2, hi=hi2))
        return rec

    # ------------------------------------------------------------------ Lal Kitab
    def lal_kitab(self, when, n=7):
        """Prioritise LK upay: running dasha lords first, then weak/afflicted planets, then others."""
        c = self.c
        md, ad, _ = c.running(when)
        score = {}
        for p in PLANETS:
            s = 0
            if p == md: s += 10
            if p == ad: s += 6
            if c.house[p] in DUSTHANA: s += 3
            if p not in ("Ra", "Ke"):
                if self.dignity(p) in ("debilitated", "enemy"): s += 3
                if p != "Su" and self.combust(p): s += 2
                if any(self.conj(p, m) for m in ("Ra", "Ke", "Sa") if m != p): s += 2
            if c.house[p] == PAKKA_GHAR[p]: s -= 2  # planet in its own LK house is settled
            score[p] = s
        order = sorted(PLANETS, key=lambda p: -score[p])
        rows = []
        for p in order[:n]:
            why = []
            if p == md: why.append(("running Mahadasha", "चल रही महादशा"))
            if p == ad: why.append(("running Antardasha", "चल रही अंतर्दशा"))
            if c.house[p] in DUSTHANA: why.append((f"{hn(c.house[p],'en')} house", f"{c.house[p]}वाँ भाव"))
            if p not in ("Ra", "Ke") and self.dignity(p) in ("debilitated", "enemy"): why.append((self.dignity(p) + " sign", "शत्रु/नीच राशि"))
            if c.house[p] == PAKKA_GHAR[p]: why.append(("in its pakka ghar", "पक्के घर में"))
            conflict = (p, c.house[p]) in LK_WEAKENING and (p == self.lord[1] or self.functional(p) in ("benefic", "yogakaraka"))
            rows.append(dict(p=p, h=c.house[p], upay=LK[p][c.house[p]], why=why, score=score[p], conflict=conflict))
        return rows

    # ------------------------------------------------------------------ dasha + transit forecast
    def period_quality(self, md, ad):
        """Grade an antardasha: AD lord's functional nature, house, dignity, and position from MD lord (BPHS ch.51-60)."""
        c = self.c; s = 0; why_en = []; why_hi = []
        fn = self.functional(ad)
        w = 0.5 if ad in ("Ra", "Ke") else 1
        s += w * {"yogakaraka": 2, "benefic": 1.5, "neutral": 0, "mixed": -0.3, "malefic": -1.5}[fn]
        h = c.house[ad]
        if ad in NATURAL_MALEFIC and h in {3, 6, 11}:
            s += 1; why_en.append(f"{pn(ad,'en')} strong in {hn(h,'en')}"); why_hi.append(f"{pn(ad,'hi')} {h}वें में बली")
        elif h in DUSTHANA: s -= 1.5; why_en.append(f"{pn(ad,'en')} in {hn(h,'en')}"); why_hi.append(f"{pn(ad,'hi')} {h}वें")
        elif h in KENDRA | TRIKONA | {11}: s += 1; why_en.append(f"{pn(ad,'en')} in {hn(h,'en')}"); why_hi.append(f"{pn(ad,'hi')} {h}वें")
        rm = rel(c.sign["Mo"], c.sign[ad])  # B.V. Raman (HPA): judge the lord from Chandra Lagna too
        if rm in (6, 8, 12) and ad not in NATURAL_MALEFIC: s -= 0.5
        elif rm in KENDRA | TRIKONA: s += 0.25
        r = rel(c.sign[md], c.sign[ad])
        if r in (6, 8, 12): s -= 1.5; why_en.append(f"{r}th from {pn(md,'en')}"); why_hi.append(f"{pn(md,'hi')} से {r}वें")
        elif r in (1, 5, 9, 4, 7, 10, 11): s += 0.5
        if ad not in ("Ra", "Ke"):
            s += (self.strength_note(ad) - 5) / 3
            dg = self.dignity(ad)
            s += {"exalted": 1, "own": 1, "moolatrikona": 1, "debilitated": -1, "enemy": -0.5}.get(dg, 0)
        if ad == "Ma" and md == "Ra" or ad == "Ra" and md == "Ma": s -= 1  # classical 'angarak' combination
        tone = "G" if s >= 1.5 else "R" if s <= -1.5 else "A"
        return tone, round(s, 1), why_en, why_hi

    def transit_report(self, start, end, step_days=15):
        """Saturn/Jupiter/Rahu transits with Gochara (from Moon), Vedha, SAV bindus and double transit."""
        c = self.c
        bav, sav = self.ashtakavarga()
        out = []
        t = start
        while t < end:
            ts = transit_signs(t)
            row = {"date": t}
            for p in ("Sa", "Ju", "Ra"):
                s = ts[p]
                fm = rel(c.sign["Mo"], s)
                good = fm in GOCHARA[p]
                vedha = False
                if good:
                    vh = GOCHARA[p][fm]
                    vedha = any(rel(c.sign["Mo"], ts[q]) == vh for q in P7 + ["Ra", "Ke"] if q != p and frozenset((p, q)) not in NO_VEDHA)
                bin_ = bav[p][s - 1] if p in bav else None
                row[p] = dict(sign=s, from_moon=fm, from_lagna=rel(c.lagna, s), good=good and not vedha, vedha=vedha, bav=bin_, sav=sav[s - 1])
            # double transit (K.N. Rao): houses influenced by both Saturn and Jupiter from Lagna
            def infl(p, s):
                offs = [1, 7] + {"Ju": [5, 9], "Sa": [3, 10]}[p]
                return {(rel(c.lagna, s) + o - 2) % 12 + 1 for o in offs}
            row["double"] = sorted(infl("Ju", ts["Ju"]) & infl("Sa", ts["Sa"]))
            sa_m = rel(c.sign["Mo"], ts["Sa"])
            row["sadesati"] = sa_m in (12, 1, 2)
            row["dhaiya"] = sa_m in (4, 8)
            row["rahu_moon"] = ts["Ra"] == c.sign["Mo"] or ts["Ke"] == c.sign["Mo"]
            out.append(row)
            t += dt.timedelta(days=step_days)
        return out

    def forecast_pd(self, start, end):
        """Pratyantar-level rows (BPHS: sub-period lord judged from the antardasha lord) with transit evidence."""
        c = self.c; rows = []
        for md, ms, me, ads in c.dashas(3, end.year + 2):
            for ad, a, b, pds in ads:
                if b <= start or a >= end: continue
                at, asc_, _, _ = self.period_quality(md, ad)
                for pd, x, y in pds:
                    if y <= start or x >= end: continue
                    pt, ps, wen, whi = self.period_quality(ad, pd)
                    tr = self.transit_report(max(x, start), min(y, end), 10)
                    sa_sav = round(sum(r["Sa"]["sav"] for r in tr) / len(tr))
                    ju_sav = round(sum(r["Ju"]["sav"] for r in tr) / len(tr))
                    ju_good = sum(r["Ju"]["good"] for r in tr) > len(tr) / 2
                    sa_good = sum(r["Sa"]["good"] for r in tr) > len(tr) / 2
                    sc = 0.5 * asc_ + ps + (0.5 if ju_good else -0.25) + (0.5 if sa_good else -0.25) + (0.5 if sa_sav >= 28 else -0.5 if sa_sav < 25 else 0)
                    tone = "G" if sc >= 1.5 else "R" if sc <= -1 else "A"
                    rows.append(dict(md=md, ad=ad, pd=pd, start=x, end=y, score=round(sc, 1), tone=tone, why_en=wen, why_hi=whi,
                                     sa_sign=tr[0]["Sa"]["sign"], ju_sign=tr[0]["Ju"]["sign"], sa_sav=sa_sav, ju_sav=ju_sav,
                                     ju_good=ju_good, sa_good=sa_good, sadesati=any(r["sadesati"] for r in tr),
                                     dhaiya=any(r["dhaiya"] for r in tr), rahu_moon=any(r["rahu_moon"] for r in tr),
                                     double=sorted({h for r in tr for h in r["double"]})))
        return rows

    def forecast(self, start, end):
        """One row per antardasha overlapping [start,end), with dasha grade + transit evidence."""
        c = self.c
        rows = []
        for md, ms, me, ads in c.dashas(2, end.year + 2):
            for ad, a, b, _ in ads:
                if b <= start or a >= end: continue
                tone, score, wen, whi = self.period_quality(md, ad)
                mid = a + (min(b, end) - max(a, start)) / 2 if a < start else a + (min(b, end) - a) / 2
                tr = self.transit_report(max(a, start), min(b, end), 30)
                dbl = sorted({h for r in tr for h in r["double"]})
                sa_sav = round(sum(r["Sa"]["sav"] for r in tr) / len(tr)) if tr else None
                ju_good = any(r["Ju"]["good"] for r in tr)
                sa_good = any(r["Sa"]["good"] for r in tr)
                ts = sum([ju_good, sa_good]) + (1 if sa_sav and sa_sav >= 28 else -1 if sa_sav and sa_sav < 25 else 0)
                overall = {"G": 1, "A": 0, "R": -1}[tone] + (1 if ts >= 2 else -1 if ts <= 0 else 0)
                o_tone = "G" if overall >= 1 else "R" if overall <= -1 else "A"
                rows.append(dict(md=md, ad=ad, start=max(a, start), end=min(b, end), dasha_tone=tone, score=score, why_en=wen, why_hi=whi,
                                 double=dbl, sa_sav=sa_sav, ju_good=ju_good, sa_good=sa_good, tone=o_tone))
        return rows

    # ------------------------------------------------------------------ numerology
    @staticmethod
    def chaldean(name):
        total = sum(CHALDEAN.get(ch, 0) for ch in name.upper() if ch.isalpha())
        root = total
        while root > 9: root = sum(map(int, str(root)))
        comp = total if 10 <= total <= 52 else None
        if total > 52:
            comp = total
            while comp > 52: comp = sum(map(int, str(comp)))
            comp = comp if comp >= 10 else None
        return total, root, COMPOUND.get(comp) if comp else None

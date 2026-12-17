"""Chart calculator for Bhagya Darpan.

Sidereal (Lahiri) positions from PyEphem, mean lunar nodes, whole-sign houses,
Vimshottari dasha, Placidus cusps with KP star/sub lords, and transit lookups.
Input once: name, date, time, UTC offset, latitude, longitude.
"""
import math, datetime as dt
import ephem

PLANETS = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa", "Ra", "Ke"]
_BODY = {"Su": ephem.Sun, "Mo": ephem.Moon, "Ma": ephem.Mars, "Me": ephem.Mercury,
         "Ju": ephem.Jupiter, "Ve": ephem.Venus, "Sa": ephem.Saturn}

# Vimshottari order and years
DASHA_ORDER = ["Ke", "Ve", "Su", "Mo", "Ma", "Ra", "Ju", "Sa", "Me"]
DASHA_YEARS = {"Ke": 7, "Ve": 20, "Su": 6, "Mo": 10, "Ma": 7, "Ra": 18, "Ju": 16, "Sa": 19, "Me": 17}
YEAR_DAYS = 365.2425
NAK_SPAN = 360 / 27


def lahiri(jd_tt):
    """Lahiri (Chitrapaksha) ayanamsa, degrees. 23°51'11" at J2000, IAU precession rate."""
    t = (jd_tt - 2451545.0) / 36525.0
    return 23.853056 + (5029.0966 * t + 1.11113 * t * t) / 3600.0


def kp_ayanamsa(jd_tt):
    """KP (Krishnamurti) ayanamsa is ~6' less than Lahiri."""
    return lahiri(jd_tt) - 0.1


def _jd(d):  # ephem.Date -> Julian day
    return float(d) + 2415020.0


def _norm(x):
    return x % 360.0


def mean_node(jd):
    t = (jd - 2451545.0) / 36525.0
    return _norm(125.0445479 - 1934.1362891 * t + 0.0020754 * t * t)


def tropical_longitudes(utc):
    d = ephem.Date(utc)
    out, speed = {}, {}
    for k, B in _BODY.items():
        for dd, store in ((d, out), (ephem.Date(d + 0.5), speed)):
            b = B(dd)
            store[k] = math.degrees(ephem.Ecliptic(b, epoch=dd).lon)
    retro = {k: ((speed[k] - out[k] + 540) % 360 - 180) < 0 for k in out}
    nn = mean_node(_jd(d))
    out["Ra"], out["Ke"] = nn, _norm(nn + 180)
    retro["Ra"] = retro["Ke"] = True
    return out, retro


def obliquity(jd):
    t = (jd - 2451545.0) / 36525.0
    return 23.4392911 - 0.0130042 * t


def ramc(utc, lon):
    o = ephem.Observer(); o.lon = str(lon); o.lat = "0"; o.date = ephem.Date(utc)
    return math.degrees(o.sidereal_time())  # local apparent sidereal time = RAMC


def ascendant(ramc_deg, lat, eps):
    r, e, f = map(math.radians, (ramc_deg, eps, lat))
    asc = math.degrees(math.atan2(math.cos(r), -(math.sin(r) * math.cos(e) + math.tan(f) * math.sin(e))))
    return _norm(asc)


def mc(ramc_deg, eps):
    r, e = map(math.radians, (ramc_deg, eps))
    return _norm(math.degrees(math.atan2(math.sin(r), math.cos(r) * math.cos(e))))


def placidus(ramc_deg, lat, eps):
    """Tropical Placidus cusps 1..12 (iterative semi-arc method)."""
    e, f = math.radians(eps), math.radians(lat)
    cusps = {1: ascendant(ramc_deg, lat, eps), 10: mc(ramc_deg, eps)}

    def solve(offset, frac, above):
        ra = ramc_deg + offset
        for _ in range(60):
            lam = math.degrees(math.atan2(math.sin(math.radians(ra)), math.cos(math.radians(ra)) * math.cos(e)))
            dec = math.asin(math.sin(e) * math.sin(math.radians(lam)))
            x = max(-1, min(1, math.tan(f) * math.tan(dec)))
            ad = math.degrees(math.asin(x))
            ra_new = ramc_deg + (frac * (90 + ad) if above else 180 - frac * (90 - ad))
            if abs(ra_new - ra) < 1e-7:
                break
            ra = ra_new
        lam = math.degrees(math.atan2(math.sin(math.radians(ra)), math.cos(math.radians(ra)) * math.cos(e)))
        return _norm(lam)
    cusps[11] = solve(30, 1 / 3, True)
    cusps[12] = solve(60, 2 / 3, True)
    cusps[2] = solve(120, 2 / 3, False)
    cusps[3] = solve(150, 1 / 3, False)
    for h in (4, 5, 6, 7, 8, 9):
        cusps[h] = _norm(cusps[h - 6 if h > 6 else h + 6] + 180)
    return cusps


def nakshatra(lon):
    i = int(lon // NAK_SPAN)
    pada = int((lon % NAK_SPAN) // (NAK_SPAN / 4)) + 1
    return i, pada


def kp_lords(lon):
    """(sign lord, star lord, sub lord, sub-sub lord) for a sidereal longitude."""
    from .rules_data import SIGN_LORD
    star_i = int(lon // NAK_SPAN)
    star = DASHA_ORDER[star_i % 9]
    rem = (lon % NAK_SPAN) / NAK_SPAN * 120.0  # years-scaled position in the star
    i0 = DASHA_ORDER.index(star)
    sub = None
    for j in range(9):
        p = DASHA_ORDER[(i0 + j) % 9]
        if rem < DASHA_YEARS[p]:
            sub = p; break
        rem -= DASHA_YEARS[p]
    sub = sub or DASHA_ORDER[(i0 + 8) % 9]
    rem2 = rem / DASHA_YEARS[sub] * 120.0
    k0 = DASHA_ORDER.index(sub)
    ss = None
    for j in range(9):
        p = DASHA_ORDER[(k0 + j) % 9]
        if rem2 < DASHA_YEARS[p]:
            ss = p; break
        rem2 -= DASHA_YEARS[p]
    return SIGN_LORD[int(lon // 30) + 1], star, sub, ss or sub


class Chart:
    def __init__(self, name, date, time, tz_hours, lat, lon, place=""):
        self.name, self.place, self.lat, self.lon = name, place, lat, lon
        local = dt.datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
        self.local = local
        self.utc = local - dt.timedelta(hours=tz_hours)
        jd = _jd(ephem.Date(self.utc))
        self.ayan = lahiri(jd)
        trop, self.retro = tropical_longitudes(self.utc)
        self.lon_ = {k: _norm(v - self.ayan) for k, v in trop.items()}
        eps = obliquity(jd)
        rm = ramc(self.utc, lon)
        self.asc = _norm(ascendant(rm, lat, eps) - self.ayan)
        kpa = kp_ayanamsa(jd)
        self.kp_cusps = {h: _norm(c - kpa) for h, c in placidus(rm, lat, eps).items()}
        self.kp_lon = {k: _norm(v - kpa) for k, v in trop.items()}
        self.lagna = int(self.asc // 30) + 1
        self.sign = {k: int(v // 30) + 1 for k, v in self.lon_.items()}
        self.house = {k: (s - self.lagna) % 12 + 1 for k, s in self.sign.items()}

    # ---- helpers ----
    def house_sign(self, h):
        return (self.lagna + h - 2) % 12 + 1

    def planets_in_house(self, h):
        return [p for p in PLANETS if self.house[p] == h]

    def deg_in_sign(self, p):
        return self.lon_[p] % 30

    # ---- Vimshottari ----
    def dashas(self, levels=2, until_year=2100):
        mlon = self.lon_["Mo"]
        i = int(mlon // NAK_SPAN)
        lord = DASHA_ORDER[i % 9]
        frac_left = 1 - (mlon % NAK_SPAN) / NAK_SPAN
        start = self.local - dt.timedelta(days=(1 - frac_left) * DASHA_YEARS[lord] * YEAR_DAYS)
        out = []
        idx = DASHA_ORDER.index(lord)
        t = start
        while t.year < until_year:
            md = DASHA_ORDER[idx % 9]
            md_len = DASHA_YEARS[md] * YEAR_DAYS
            md_end = t + dt.timedelta(days=md_len)
            ads = []
            a_t = t
            for j in range(9):
                ad = DASHA_ORDER[(DASHA_ORDER.index(md) + j) % 9]
                ad_len = md_len * DASHA_YEARS[ad] / 120
                ad_end = a_t + dt.timedelta(days=ad_len)
                pds = []
                if levels > 2:
                    p_t = a_t
                    for k in range(9):
                        pd = DASHA_ORDER[(DASHA_ORDER.index(ad) + k) % 9]
                        pl = ad_len * DASHA_YEARS[pd] / 120
                        pds.append((pd, p_t, p_t + dt.timedelta(days=pl)))
                        p_t += dt.timedelta(days=pl)
                ads.append((ad, a_t, ad_end, pds))
                a_t = ad_end
            out.append((md, t, md_end, ads))
            t = md_end; idx += 1
        return out

    def running(self, when):
        for md, s, e, ads in self.dashas(3):
            if s <= when < e:
                for ad, a, b, pds in ads:
                    if a <= when < b:
                        for pd, c, d, in pds:
                            if c <= when < d:
                                return md, ad, pd
        return None


def transit_signs(when):
    """Sidereal signs of slow planets at a datetime (UTC)."""
    trop, _ = tropical_longitudes(when)
    a = lahiri(_jd(ephem.Date(when)))
    return {k: int(_norm(v - a) // 30) + 1 for k, v in trop.items()}


def varga_sign(lon, n):
    """Parashari divisional sign (1..12) for D2, D3, D4, D7, D9, D10, D12."""
    s = int(lon // 30) + 1; d = lon % 30; odd = s % 2 == 1
    if n == 2:
        first = d < 15
        return (5 if first else 4) if odd else (4 if first else 5)
    part = int(d // (30 / n))
    if n == 3: return (s - 1 + [0, 4, 8][part]) % 12 + 1
    if n == 4: return (s - 1 + [0, 3, 6, 9][part]) % 12 + 1
    if n == 7: return (s - 1 + (0 if odd else 6) + part) % 12 + 1
    if n == 9: return ([1, 10, 7, 4][(s - 1) % 4] - 1 + part) % 12 + 1
    if n == 10: return (s - 1 + (0 if odd else 8) + part) % 12 + 1
    if n == 12: return (s - 1 + part) % 12 + 1
    return s


def vargas(chart):
    out = {}
    for n in (1, 2, 3, 4, 7, 9, 10, 12):
        d = {p: varga_sign(chart.lon_[p], n) for p in PLANETS}
        d["La"] = varga_sign(chart.asc, n)
        out[f"D{n}"] = d
    return out

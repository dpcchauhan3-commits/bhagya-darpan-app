"""Pure-Python stand-in for the small part of PyEphem the report engine uses, so the engine runs
inside the phone browser (Pyodide). Positions come from Astronomy Engine (MIT licence, Don Cross).
Checked against PyEphem 1940-2030: see test notes, sidereal time within 0.2 arcsec."""
import math, datetime as _dt
import astronomy as _A

_EPOCH = _dt.datetime(1899, 12, 31, 12, 0)   # PyEphem Dublin Julian Date zero


class Date(float):
    def __new__(cls, v):
        if isinstance(v, _dt.datetime):
            v = (v - _EPOCH).total_seconds() / 86400.0
        return float.__new__(cls, float(v))

    def datetime(self):
        return _EPOCH + _dt.timedelta(days=float(self))


def _time(d):
    return _A.Time(float(d) + 2415020.0 - 2451545.0)   # Astronomy Engine counts days from J2000 (UT)


class _Body:
    _b = None
    def __init__(self, d=None):
        self.d = Date(d) if d is not None else None


def _mk(name):
    return type(name, (_Body,), {"_b": getattr(_A.Body, name)})

Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn = (_mk(n) for n in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"))


class Ecliptic:
    """Geocentric apparent ecliptic longitude of date (radians), like ephem.Ecliptic(body, epoch=date)."""
    def __init__(self, body, epoch=None):
        t = _time(body.d if body.d is not None else epoch)
        # PyEphem's Ecliptic(body, epoch=d) = astrometric position (light-time only, no aberration or
        # nutation) precessed to the MEAN equinox of date. Reproduce that exactly.
        v = _A.GeoVector(body._b, t, False)
        x, y, z = _A._precession([v.x, v.y, v.z], t, _A._PrecessDir.From2000)
        e = math.radians(_A._mean_obliq(t.tt))
        self.lon = math.atan2(y * math.cos(e) + z * math.sin(e), x) % (2 * math.pi)


class Observer:
    lon = "0"; lat = "0"; date = 0.0
    def sidereal_time(self):
        lon = float(self.lon) if not isinstance(self.lon, float) else self.lon
        st = _A.SiderealTime(_time(self.date)) * 15.0 + lon
        return math.radians(st % 360.0)

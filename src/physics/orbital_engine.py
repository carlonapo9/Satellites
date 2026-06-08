from sgp4.api import Satrec, jday
from datetime import datetime, timezone


class OrbitalEngine:

    def __init__(self, satellites):
        self.satellites = []

        for sat in satellites:
            satrec = Satrec.twoline2rv(sat["line1"], sat["line2"])
            self.satellites.append({
                "name": sat["name"],
                "satrec": satrec
            })

    def get_positions(self, dt=None):
        if dt is None:
            dt = datetime.now(timezone.utc)

        jd, fr = jday(
            dt.year, dt.month, dt.day,
            dt.hour, dt.minute, dt.second
        )

        positions = []

        for sat in self.satellites:
            e, r, v = sat["satrec"].sgp4(jd, fr)

            if e == 0:
                positions.append({
                    "name": sat["name"],
                    "position_km": r,
                    "velocity_km_s": v
                })

        return positions
from datetime import datetime, timezone
import time
from src.data.tle_fetcher import fetch_tle_data
from src.physics.orbital_engine import OrbitalEngine


def main():
    print("Loading TLE data...")
    sats = fetch_tle_data()

    print("Initializing orbital engine...")
    engine = OrbitalEngine(sats)

    print("Computing positions...\n")

    while True:
        now = datetime.now(timezone.utc)

        positions = engine.get_positions(now)

        print("\nUTC Time:", now.isoformat())
        print(f"Satellites computed: {len(positions)}")

        print("Sample:", positions[0])

        time.sleep(1)


if __name__ == "__main__":
    main()
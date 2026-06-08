import requests
import os

URLS = [
    "https://celestrak.org/NORAD/elements/gp.php?GROUP=active&FORMAT=tle",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def fetch_tle_data(path="data/active.tle"):
    """
    1. Try download fresh TLE data
    2. If successful → overwrite local cache
    3. If fails → fallback to local file
    """

    # -------------------------
    # Step 1: try online fetch
    # -------------------------
    try:
        response = requests.get(URLS[0], headers=HEADERS, timeout=15)
        response.raise_for_status()

        text = response.text.strip()

        # basic validation (must contain TLE structure)
        if "1 " not in text or "2 " not in text:
            raise ValueError("Invalid TLE response")

        lines = [l.strip() for l in text.split("\n") if l.strip()]

        sats = []
        for i in range(0, len(lines), 3):
            if i + 2 >= len(lines):
                break

            sats.append({
                "name": lines[i],
                "line1": lines[i + 1],
                "line2": lines[i + 2]
            })

        # -------------------------
        # Save cache to disk
        # -------------------------
        os.makedirs(os.path.dirname(path), exist_ok=True)

        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

        print("TLE updated from online source.")

        return sats

    except Exception as e:
        print(f"Online fetch failed: {e}")
        print("Falling back to local file...")

    # -------------------------
    # Step 2: fallback local
    # -------------------------
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"No local TLE file found at {path}"
        )

    with open(path, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f.readlines() if l.strip()]

    sats = []

    for i in range(0, len(lines), 3):
        if i + 2 >= len(lines):
            break

        sats.append({
            "name": lines[i],
            "line1": lines[i + 1],
            "line2": lines[i + 2]
        })

    print("Loaded TLE from local cache.")

    return sats
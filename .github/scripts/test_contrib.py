"""Render all eight cards from a made-up calendar and check streaks, levels and that every SVG parses."""
import datetime as dt, os, sys, tempfile, xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(__file__))
import contrib

start = dt.date(2025, 12, 14)
counts = [0] * 300 + [3, 0, 5, 9, 1, 0, 0] + [i % 7 + 1 for i in range(58)]
days = [((start + dt.timedelta(i)).isoformat(), c, (start + dt.timedelta(i)).isoweekday() % 7) for i, c in enumerate(counts)]
fake = dict(weeks=[days[i:i + 7] for i in range(0, len(days), 7)], total=sum(counts), commits=10, prs=4, reviews=0,
            issues=2, repos=1, stars=3, forks=8, langs={"Go": (900, "#00ADD8"), "Python": (100, "#3572A5")})

with tempfile.TemporaryDirectory() as out:
    D = contrib.write_all(fake, out)
    assert (D["current"], D["longest"], D["max"]) == (58, 58, 9), (D["current"], D["longest"], D["max"])
    assert contrib.level(D, 0) == 0 and contrib.level(D, 9) == 4
    files = os.listdir(out)
    assert len(files) == 8, files
    for f in files:
        ET.parse(os.path.join(out, f))
print("contrib ok")

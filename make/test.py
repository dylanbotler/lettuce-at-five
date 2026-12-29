"""When is when? Run: python3 make/test.py"""
import importlib.machinery, os, sys
from datetime import datetime
sys.dont_write_bytecode = True
snail = importlib.machinery.SourceFileLoader(
    "snail", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "snail")).load_module()
now = datetime(2026, 12, 30, 14, 10, 20)
for text, want in {
    "17:00": "30 17:00:00", "5pm": "30 17:00:00", "5:30PM": "30 17:30:00", "9:05": "31 09:05:00",
    "12am": "31 00:00:00", "12pm": "31 12:00:00", "25m": "30 14:35:20", "1h30m": "30 15:40:20",
    "90s": "30 14:11:50", "2h": "30 16:10:20", "": None, "25": None, "25:00": None, "13pm": None,
    "0m": None, "soon": None, "-5m": None, "9:75": None}.items():
    got = snail.parse_when(text, now)
    got = got and got.strftime("%d %H:%M:%S")
    assert got == want, (text, got, want)
for w in range(40, 201):
    for h in range(28, 43, 2):
        g = snail.Garden(w, h, str(w), 12)
        assert g.end > g.start, (w, h)
        x, y = g.at(g.end)
        assert abs(x - g.nibble) < .6 and abs(y) < .1, (w, h, x, y)
        assert all(x0 >= 20 and x0 + t[0] <= w - 20 for x0, t in g.things), (w, h)
print("all fine")

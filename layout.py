# -*- coding: utf-8 -*-
"""Geometry of the three templates (used by the skin and the previews)."""
BAR_SIZE = (740, 56)
DIAL_SIZE, DIAL_STEPS = 420, 20
HINT = "OK / BLUE : style      YELLOW : color      EXIT : close"
ROWS = (("freq", "Frequency"), ("pol", "Polarization"), ("sr", "Symbol rate"), ("fec", "FEC"),
        ("system", "System"), ("mod", "Modulation"), ("sat", "Satellite"))
LOGOS = {"picon": (50, 30, 160, 90), "provlogo": (800, 30, 170, 90), "satlogo": (990, 30, 170, 90)}
HEADER = [("channel", 230, 30, 550, 56, 40, "C", "white", "left"),
          ("provider", 230, 86, 550, 36, 24, "C", "title", "left"),
          ("clock", 1460, 30, 400, 56, 44, "B", "value", "right"),
          ("lock", 1180, 86, 680, 36, 28, "B", "good", "right")]
HEADER += [(k + "_txt",) + v + (22, "B", "title", "center") for k, v in LOGOS.items()]


def table(x, y, step, w):
    texts = [(k, x + w - 200, y + i * step, 200, 46, 30, "B", "value", "right") for i, (k, _) in enumerate(ROWS)]
    return texts, [(t, x, y + i * step + 6) for i, (_, t) in enumerate(ROWS)]


def levels(x, y, gap, stats_y):
    texts = [("snr", x + 590, y, 150, 46, 40, "X", "white", "right"),
             ("agc", x + 590, y + gap, 150, 46, 40, "X", "white", "right"),
             ("stats", x, stats_y, 740, 40, 28, "B", "value", "center"),
             ("ber", x, stats_y + 45, 740, 40, 26, "B", "title", "center")]
    static = [("SNR  QUALITY", x, y + 5), ("AGC  RF POWER", x, y + gap + 5)]
    return texts, static, {"snr": (x, y + 50), "agc": (x, y + gap + 50)}


def service(x, y):
    return [("tuner", x, y, 430, 44, 28, "B", "white", "left"),
            ("res", x, y + 45, 430, 44, 28, "B", "value", "left"),
            ("pids", x, y + 95, 430, 80, 24, "M", "title", "left")]


def dial(x, y):
    return (x, y), [("db", x + 40, y + 155, 340, 90, 70, "X", "white", "center")]


def history(x, y, step, width, height):
    return [(x + i * step, y, width, height) for i in range(40)]


def build(panels, dial_at, lev, tab, extra, hist, hint):
    pos, dtext = dial_at
    ltext, lstatic, bars = lev
    ttext, tstatic = tab
    return {"panels": [(30, 20, 1860, 110, None)] + panels, "texts": HEADER + dtext + ltext + ttext + extra,
            "static": lstatic + tstatic, "bars": bars, "dial": pos, "hist": hist, "hint": hint}


LAYOUTS = {
    "pro": build(
        [(30, 150, 540, 560, "SIGNAL"), (590, 150, 800, 560, "LEVELS"), (1410, 150, 480, 560, "TRANSPONDER"),
         (30, 730, 1360, 260, "LIVE HISTORY"), (1410, 730, 480, 260, "SERVICE")],
        dial(90, 215), levels(620, 220, 170, 550), table(1435, 225, 65, 430),
        [("peak", 60, 645, 480, 36, 26, "M", "title", "center")] + service(1435, 795),
        history(60, 800, 33, 24, 165), True),
    "cockpit": build(
        [(30, 150, 480, 840, "TRANSPONDER"), (530, 150, 860, 840, "SIGNAL"), (1410, 150, 480, 300, "SERVICE"),
         (1410, 470, 480, 520, "LIVE HISTORY")],
        dial(750, 190), levels(590, 650, 125, 895), table(55, 240, 100, 430),
        [("peak", 660, 600, 600, 36, 26, "M", "title", "center")] + service(1435, 220),
        history(1440, 540, 11, 8, 420), True),
    "cinema": build(
        [(30, 600, 450, 450, None), (500, 600, 890, 450, "LEVELS"), (1410, 600, 480, 450, "TRANSPONDER")],
        dial(45, 610), levels(575, 640, 130, 910), table(1435, 660, 52, 430),
        [("peak", 575, 1005, 740, 34, 24, "M", "title", "center")], [], False),
}

from . import extra

for _name, _l in LAYOUTS.items():
    _l["bars"] = dict((k, v + BAR_SIZE) for k, v in _l["bars"].items())
    _l.update(logos=LOGOS, kind="blocks", theme="Neon", video=None, epg=None, clear=_name == "cinema", hint=False)
    _y = 535 if _name == "cinema" else 1000
    _l["texts"] += [("now", 60, _y, 1800, 40, 30, "C", "white", "center")]
    if _name != "cinema":
        _l["texts"] += [("next", 60, 1040, 1800, 34, 24, "C", "title", "center")]
LAYOUTS.update(extra.LAYOUTS)
LAYOUTS["giant"]["digits"] = [(382, 160, 172, 250), (554, 160, 172, 250), (726, 160, 88, 250), (814, 160, 172, 250), (986, 160, 172, 250), (1158, 160, 380, 250)]
LAYOUTS["bigdb"]["digits"] = [(125, 250, 249, 360), (374, 250, 249, 360), (623, 250, 126, 360), (749, 250, 249, 360), (998, 250, 249, 360), (1247, 250, 547, 360)]
LAYOUTS["allinfo"]["digits"] = [(1400, 556, 60, 126)] * 6
LAYOUTS["aurora"]["digits"] = [(60, 190, 100, 210)] * 6
LAYOUTS["towers"]["digits"] = [(600, 562, 100, 210)] * 6
LAYOUTS["pro"] = extra.PRO
LAYOUTS["pro"]["digits"] = [(150, 362, 50, 84)] * 6
for _n, _l in (("cockpit", extra.COCKPIT), ("cinema", extra.CINEMA), ("giant", extra.GIANT)):
    LAYOUTS[_n] = _l
    _l["digits"] = [(900, 360, 50, 84)] * 6
LAYOUTS["cockpit"]["histcolors"] = extra.PRO["histcolors"]
LAYOUTS["bigpicon"]["digits"] = [(1180, 150, 100, 180)] * 6
for _n in ("giant", "bigdb"):
    LAYOUTS[_n]["texts"] = [t for t in LAYOUTS[_n]["texts"] if t[0] != "db"]
ORDER = ["pro", "cockpit", "cinema", "giant", "infobar", "bigdb", "bigpicon", "allinfo", "aurora", "towers"]
LAYOUTS["dash"] = {'panels': [], 'texts': [('clock', 760, 28, 400, 62, 54, 'K', 'value', 'center'), ('date', 760, 90, 400, 36, 28, 'K', 'title', 'center'), ('channel', 745, 312, 430, 52, 36, 'C', 'white', 'center'), ('provider', 745, 362, 430, 32, 22, 'C', 'title', 'center'), ('picon_txt', 850, 172, 220, 132, 28, 'K', 'title', 'center'), ('peak', 745, 560, 430, 34, 24, 'K', 'title', 'center'), ('stats', 745, 600, 430, 34, 21, 'K', 'value', 'center'), ('lock', 745, 648, 430, 40, 30, 'K', 'good', 'center'), ('snr', 255, 636, 220, 60, 48, 'K', 'white', 'center'), ('agc', 1445, 636, 220, 60, 48, 'K', 'white', 'center'), ('now', 60, 988, 1800, 40, 30, 'C', 'white', 'center'), ('next', 60, 1028, 1800, 32, 22, 'C', 'title', 'center'), ('freq', 45, 915, 183, 52, 32, 'K', 'value', 'center'), ('pol', 228, 915, 183, 52, 32, 'K', 'value', 'center'), ('sr', 411, 915, 183, 52, 32, 'K', 'value', 'center'), ('fec', 594, 915, 183, 52, 32, 'K', 'value', 'center'), ('system', 777, 915, 183, 52, 32, 'K', 'value', 'center'), ('mod', 960, 915, 183, 52, 32, 'K', 'value', 'center'), ('sat', 1143, 915, 183, 52, 32, 'K', 'value', 'center'), ('ber', 1326, 915, 183, 52, 32, 'K', 'value', 'center'), ('tuner', 1509, 915, 183, 52, 32, 'K', 'value', 'center'), ('res', 1692, 915, 183, 52, 32, 'K', 'value', 'center')], 'static': [], 'bars': {}, 'logos': {'picon': (850, 172, 220, 132)}, 'kind': 'dash', 'theme': 'Champagne', 'themes': ['Champagne', 'Sapphire', 'Ruby'], 'hist': [], 'video': None, 'epg': (560, 1064, 800, 6), 'clear': False, 'dial': None, 'hint': False, 'digits': [(900, 430, 60, 110), (900, 430, 60, 110), (900, 430, 60, 110), (900, 430, 60, 110), (900, 430, 60, 110), (900, 430, 60, 110)], 'needles': [(85, 198, 560, 560), (1275, 198, 560, 560)]}
ORDER.append("dash")

FOUR = ("#00ff1a2e", "#00ffe600", "#0000e63c", "#00008cff")
for _n in ("pro", "cockpit"):
    LAYOUTS[_n]["histcolors"] = [FOUR[i * 4 // 40] for i in range(40)]

# ---- version 7: each template has its own bar shape, plus the Reactor template
for _n, _k in (("pro", "battery"), ("cockpit", "stairs"), ("cinema", "laser"), ("infobar", "beads"), ("bigpicon", "hex")):
    LAYOUTS[_n]["kind"] = _k

def _move(style, name, **kw):
    t = LAYOUTS[style]["texts"]
    for i, v in enumerate(t):
        if v[0] == name:
            n, x, y, w, h, size, font, color, align = v
            t[i] = (n, kw.get("x", x), kw.get("y", y), kw.get("w", w), kw.get("h", h), kw.get("size", size), font, color, align)

_move("allinfo", "now", y=798)
_move("allinfo", "next", y=880)
LAYOUTS["allinfo"].update(epg=(460, 860, 1000, 10), bars={"snr": (1095, 680, 660, 42), "agc": (1095, 724, 660, 42)})
_move("aurora", "now", y=956)
_move("aurora", "next", y=999)
LAYOUTS["aurora"]["epg"] = (660, 1043, 600, 7)
_move("towers", "channel", y=434)
_move("towers", "provider", y=500)
LAYOUTS["pro"]["hist"] = [(60 + i * 66, 775, 52, 168) for i in range(20)]
LAYOUTS["pro"]["histcolors"] = LAYOUTS["pro"]["histcolors"][::2]

def _t(n, x, y, w, h, s, c="white", a="center", f="K"):
    return (n, x, y, w, h, s, f, c, a)

LAYOUTS["infobar"].update(panels=[(20, 800, 1880, 265)], static=[], epg=(290, 1004, 880, 6), tags=[("SNR", 1222, 921), ("AGC", 1222, 960)],
    boxes=[(c, x, 1018, w, 40) for c, x, w in (("ff0033", 40, 200), ("0090ff", 250, 150), ("00e040", 410, 230), ("ffd000", 650, 160),
           ("0090ff", 820, 560), ("00e040", 1390, 230), ("ff0033", 1630, 250))],
    logos={"picon": (40, 815, 230, 138), "provlogo": (920, 815, 120, 72), "satlogo": (1050, 815, 120, 72)},
    bars={"snr": (1265, 908, 515, 28), "agc": (1265, 946, 515, 28)},
    texts=[_t("channel", 290, 810, 620, 54, 40, "white", "left", "C"), _t("provider", 290, 862, 600, 30, 22, "title", "left", "C"),
        _t("summary", 290, 896, 880, 34, 28, "value", "left"), _t("now", 290, 934, 880, 34, 24, "white", "left", "C"),
        _t("next", 290, 970, 880, 28, 19, "title", "left", "C"), _t("clock", 1190, 808, 240, 50, 42, "title"),
        _t("date", 1190, 856, 240, 32, 26, "value"), _t("db", 1440, 806, 440, 86, 66, "value", "right"),
        _t("snr", 1788, 904, 92, 36, 27, "white", "right"), _t("agc", 1788, 942, 92, 36, 27, "white", "right"),
        _t("tuner", 40, 1020, 200, 36, 24), _t("ber", 250, 1020, 150, 36, 24), _t("res", 410, 1020, 230, 36, 24),
        _t("codec", 650, 1020, 160, 36, 24), _t("stats", 820, 1020, 560, 36, 23), _t("lock", 1390, 1020, 230, 36, 24, "good"),
        _t("crypt", 1630, 1020, 250, 36, 23)])

_c = []
for _x, _items in ((40, (("freq", "FREQUENCY"), ("pol", "POLARITY"), ("sr", "SYMBOL RATE"), ("fec", "FEC"), ("system", "SYSTEM"), ("mod", "MODULATION"))),
                   (1520, (("sat", "POSITION"), ("sid", "SID"), ("vpid", "VIDEO PID"), ("apid", "AUDIO PID"), ("res", "PICTURE"), ("codec", "CODEC")))):
    for _i, (_k, _l) in enumerate(_items):
        _c.append((_k, _l, "ff0033", _x, 180 + _i * 118, 360, 104))
LAYOUTS["reactor"] = dict(panels=[(20, 20, 1880, 140)], chips=_c, static=[], hist=[], video=None, clear=False, hint=False, theme="Main",
    kind="hex", epg=(660, 1068, 600, 6), dial=(580, 150), dialsize=760, digits=[(900, 470, 60, 120)] * 6,
    tags=[("SNR", 455, 934), ("AGC", 455, 982)], bars={"snr": (510, 918, 900, 34), "agc": (510, 966, 900, 34)},
    logos={"picon": (40, 34, 190, 112), "provlogo": (1090, 45, 150, 90), "satlogo": (1260, 45, 150, 90)},
    texts=[_t("picon_txt", 40, 34, 190, 112, 24, "title"), _t("channel", 250, 32, 820, 70, 50, "white", "left", "C"),
        _t("provider", 250, 102, 820, 42, 26, "title", "left", "C"), _t("clock", 1480, 30, 390, 70, 60, "value", "right"),
        _t("date", 1480, 102, 390, 40, 32, "title", "right"), _t("peak", 800, 396, 320, 40, 28, "title"), _t("lock", 800, 630, 320, 48, 38, "good"),
        _t("stats", 660, 868, 600, 36, 26, "value"), _t("snr", 1425, 914, 150, 42, 36, "white", "right"), _t("agc", 1425, 962, 150, 42, 36, "white", "right"),
        _t("now", 360, 1008, 1200, 34, 26, "white", "center", "C"), _t("next", 360, 1041, 1200, 26, 18, "title", "center", "C")]
        + [_t(k, x, y + 40, w, 58, 42) for k, _, _, x, y, w, h in _c])
ORDER.append("reactor")
LAYOUTS["reactor"]["texts"] += [("provlogo_txt", 1090, 45, 150, 90, 20, "K", "title", "center"),
                                ("satlogo_txt", 1260, 45, 150, 90, 30, "K", "value", "center")]

# Anar: a cut pomegranate whose seeds light up with the signal
LAYOUTS["anar"] = {'panels': [], 'static': [], 'hist': [], 'video': None, 'clear': False, 'hint': False, 'theme': 'Main', 'kind': 'beads', 'epg': (345, 1040, 720, 7), 'dial': (580, 82), 'dialsize': 760, 'digits': [(900, 407, 60, 110), (900, 407, 60, 110), (900, 407, 60, 110), (900, 407, 60, 110), (900, 407, 60, 110), (900, 407, 60, 110)], 'texts': [('lock', 50, 40, 520, 50, 40, 'K', 'good', 'left'), ('peak', 50, 95, 520, 40, 30, 'K', 'value', 'left'), ('stats', 50, 140, 560, 36, 22, 'K', 'title', 'left'), ('clock', 1450, 30, 420, 80, 66, 'K', 'value', 'right'), ('date', 1450, 112, 420, 40, 32, 'K', 'title', 'right'), ('snr', 50, 310, 360, 120, 100, 'K', 'white', 'center'), ('res', 50, 540, 360, 50, 34, 'K', 'value', 'center'), ('codec', 50, 610, 360, 50, 34, 'K', 'title', 'center'), ('fps', 50, 680, 360, 46, 28, 'K', 'white', 'center'), ('agc', 1510, 310, 360, 120, 100, 'K', 'white', 'center'), ('tuner', 1510, 540, 360, 50, 34, 'K', 'value', 'center'), ('ber', 1510, 610, 360, 50, 34, 'K', 'title', 'center'), ('crypt', 1510, 680, 360, 46, 28, 'K', 'white', 'center'), ('picon_txt', 90, 896, 230, 138, 26, 'K', 'title', 'center'), ('channel', 345, 884, 720, 62, 44, 'C', 'white', 'left'), ('now', 345, 950, 720, 42, 27, 'C', 'value', 'left'), ('next', 345, 998, 720, 36, 22, 'C', 'title', 'left'), ('summary', 1080, 896, 520, 44, 28, 'K', 'white', 'center'), ('sat', 1080, 948, 520, 40, 32, 'K', 'value', 'center'), ('provider', 1080, 996, 520, 36, 22, 'C', 'title', 'center'), ('satlogo_txt', 1640, 900, 190, 128, 40, 'K', 'value', 'center')], 'logos': {'picon': (90, 896, 230, 138), 'satlogo': (1640, 900, 190, 128)}, 'bars': {'snr': (70, 450, 320, 26), 'agc': (1530, 450, 320, 26)}, 'tags': [('SNR  QUALITY', 230, 286), ('AGC  RF POWER', 1690, 286)]}
ORDER.append("anar")

# the satellite line needs a place on every template
LAYOUTS["bigdb"]["texts"].append(("provider", 340, 192, 880, 42, 28, "C", "title", "left"))

# -*- coding: utf-8 -*-
"""Seven signature templates. Each has its own geometry, bar shape and default colors."""
W = "white"


def T(n, x, y, w, h, s, c=W, a="left", f="B"):
    return (n, x, y, w, h, s, f, c, a)


def rows(items, x, y, w, step, s=28):
    texts = [T(k, x + w // 2, y + i * step, w // 2, step - 4, s, "value", "right") for i, (k, _) in enumerate(items)]
    return texts, [(t, x, y + i * step + (step - 40) // 2) for i, (_, t) in enumerate(items)]


def logos(p=None, pr=None, sat=None):
    return dict((k, v) for k, v in (("picon", p), ("provlogo", pr), ("satlogo", sat)) if v)


def lay(panels, texts, bars, lg, kind, theme, static=(), hist=(), video=None, epg=None, see_through=False):
    return {"panels": panels, "texts": list(texts), "static": list(static), "bars": bars, "logos": lg,
            "kind": kind, "theme": theme, "hist": list(hist), "video": video, "epg": epg,
            "clear": see_through, "dial": None, "hint": False}


TP = (("freq", "Frequency"), ("pol", "Polarization"), ("sr", "Symbol rate"), ("fec", "FEC"), ("system", "System"),
      ("mod", "Modulation"), ("pilot", "Pilot"), ("rolloff", "Roll-off"), ("band", "LNB band"), ("sat", "Position"))
SV = (("sid", "SID"), ("vpid", "VPID"), ("apid", "APID"), ("pcr", "PCR PID"), ("pmt", "PMT"), ("tsid", "TSID"),
      ("onid", "ONID"), ("res", "Resolution"), ("fps", "Frame rate"), ("codec", "Video codec"))
_t1, _s1 = rows(TP, 50, 190, 430, 56, 26)
_t2, _s2 = rows(SV, 530, 190, 430, 56, 26)

PILLS = [('Frequency', 'ff3d9a', 45, 168, 215, 52), ('Polarization', 'ff6b4a', 45, 227, 215, 52), ('Symbol rate', 'ff8a1f', 45, 286, 215, 52), ('FEC', 'ffd21f', 45, 345, 215, 52), ('System', 'b8e62e', 45, 404, 215, 52), ('Modulation', '4cff6a', 45, 463, 215, 52), ('Pilot', '22e6c3', 45, 522, 215, 52), ('Roll-off', '22d9ff', 45, 581, 215, 52), ('LNB band', '5b8cff', 45, 640, 215, 52), ('Position', '9b6bff', 45, 699, 215, 52), ('SID', '9b6bff', 525, 168, 215, 52), ('Video PID', '5b8cff', 525, 227, 215, 52), ('Audio PID', '22d9ff', 525, 286, 215, 52), ('PCR PID', '22e6c3', 525, 345, 215, 52), ('PMT', '4cff6a', 525, 404, 215, 52), ('TSID', 'b8e62e', 525, 463, 215, 52), ('ONID', 'ffd21f', 525, 522, 215, 52), ('Resolution', 'ff8a1f', 525, 581, 215, 52), ('Frame rate', 'ff6b4a', 525, 640, 215, 52), ('Codec', 'ff3d9a', 525, 699, 215, 52)]
VALUES = [('freq', 270, 168, 215, 52, 'ff3d9a'), ('pol', 270, 227, 215, 52, 'ff6b4a'), ('sr', 270, 286, 215, 52, 'ff8a1f'), ('fec', 270, 345, 215, 52, 'ffd21f'), ('system', 270, 404, 215, 52, 'b8e62e'), ('mod', 270, 463, 215, 52, '4cff6a'), ('pilot', 270, 522, 215, 52, '22e6c3'), ('rolloff', 270, 581, 215, 52, '22d9ff'), ('band', 270, 640, 215, 52, '5b8cff'), ('sat', 270, 699, 215, 52, '9b6bff'), ('sid', 750, 168, 215, 52, '9b6bff'), ('vpid', 750, 227, 215, 52, '5b8cff'), ('apid', 750, 286, 215, 52, '22d9ff'), ('pcr', 750, 345, 215, 52, '22e6c3'), ('pmt', 750, 404, 215, 52, '4cff6a'), ('tsid', 750, 463, 215, 52, 'b8e62e'), ('onid', 750, 522, 215, 52, 'ffd21f'), ('res', 750, 581, 215, 52, 'ff8a1f'), ('fps', 750, 640, 215, 52, 'ff6b4a'), ('codec', 750, 699, 215, 52, 'ff3d9a')]
CARDS = (('TUNER', 'tuner', '22d9ff', 50, 250), ('BER', 'ber', '9b6bff', 315, 250), ('LOCK TIME', 'locktime', 'ffd21f', 580, 380), ('SIGNAL dB', 'stats', '4cff6a', 975, 590), ('ACCESS', 'crypt', 'ff3d9a', 1580, 290))
TCHIPS = [('freq', 'FREQUENCY', 'ff2d75', 390, 782, 185, 90), ('pol', 'POLARITY', 'ff6a00', 581, 782, 185, 90), ('sr', 'SYMBOL RATE', 'ffd000', 772, 782, 185, 90), ('fec', 'FEC', '5dff1f', 963, 782, 185, 90), ('system', 'SYSTEM', '00e5ff', 1154, 782, 185, 90), ('mod', 'MODULATION', 'c44dff', 1345, 782, 185, 90)]
ACHIPS = [('freq', 'FREQUENCY', 'ff2d75', 45, 862, 222, 88), ('pol', 'POLARITY', 'ff6a00', 276, 862, 222, 88), ('sr', 'SYMBOL RATE', 'ffd000', 507, 862, 222, 88), ('fec', 'FEC', '7dff00', 738, 862, 222, 88), ('system', 'SYSTEM', '00ffb3', 969, 862, 222, 88), ('mod', 'MODULATION', '00d9ff', 1200, 862, 222, 88), ('res', 'PICTURE', '4d7cff', 1431, 862, 222, 88), ('codec', 'CODEC', 'c44dff', 1662, 862, 222, 88)]
CHIPS = [('freq', 'FREQUENCY', 'ff3d9a', 55, 765, 290, 90), ('pol', 'POLARITY', 'ff8a1f', 358, 765, 290, 90), ('sr', 'SYMBOL RATE', 'ffd21f', 661, 765, 290, 90), ('fec', 'FEC', '4cff6a', 964, 765, 290, 90), ('system', 'SYSTEM', '22d9ff', 1267, 765, 290, 90), ('mod', 'MODULATION', '9b6bff', 1570, 765, 290, 90), ('sid', 'SID', '22d9ff', 55, 865, 290, 90), ('vpid', 'VIDEO PID', '9b6bff', 358, 865, 290, 90), ('apid', 'AUDIO PID', 'ff3d9a', 661, 865, 290, 90), ('pmt', 'PMT', 'ff8a1f', 964, 865, 290, 90), ('res', 'RESOLUTION', 'ffd21f', 1267, 865, 290, 90), ('codec', 'CODEC', '4cff6a', 1570, 865, 290, 90)]

LAYOUTS = {
    # 1. huge neon meter, readable from across the room
    "giant": lay([(20, 20, 1880, 1040)], [
        T("channel", 60, 40, 1200, 110, 80, f="C"), T("clock", 1500, 40, 360, 70, 56, "value", "right"),
        T("db", 60, 150, 1800, 300, 250, W, "center", "X"), T("snr", 1640, 480, 230, 170, 76, "good", "right", "X"),
        T("agc", 1640, 700, 230, 170, 76, "title", "right", "X"),
        T("summary", 60, 905, 1800, 70, 52, "value", "center"), T("now", 60, 985, 1800, 50, 34, "title", "center", "C")],
        {"snr": (170, 480, 1440, 170), "agc": (170, 700, 1440, 170)}, {}, "tube", "Laser",
        static=[("SNR", 60, 545), ("AGC", 60, 765)]),
    # 2. broadcast style infobar over the live picture
    "infobar": lay([(30, 700, 1860, 355)], [
        T("channel", 390, 718, 700, 62, 46, f="C"), T("provider", 390, 778, 480, 34, 24, "title", f="C"),
        T("db", 1440, 715, 420, 90, 72, "value", "right", "X"), T("snr", 1740, 850, 120, 36, 28, W, "right"),
        T("agc", 1740, 900, 120, 36, 28, W, "right"), T("summary", 390, 825, 750, 44, 32, "value"),
        T("now", 390, 880, 750, 40, 28, W, f="C"), T("next", 390, 925, 750, 36, 24, "title", f="C"),
        T("date", 1150, 768, 270, 34, 24, "value", "center"), T("pids", 60, 985, 1000, 60, 22, "title", f="M"), T("lock", 1500, 990, 360, 40, 30, "good", "right"),
        T("clock", 1150, 718, 270, 50, 36, "title", "center"), T("res", 1150, 990, 300, 40, 28, W, "center")],
        {"snr": (1180, 852, 540, 32), "agc": (1180, 902, 540, 32)},
        logos((60, 725, 300, 180), (880, 730, 130, 78), (1020, 730, 130, 78)), "blades", "Neon",
        epg=(390, 965, 750, 8), see_through=True),
    # 3. enormous italic dB over a 0-100 color scale
    "bigdb": lay([(30, 30, 1860, 1020)], [
        T("picon_txt", 70, 55, 240, 144, 30, "title", "center", "K"), T("channel", 340, 60, 900, 76, 56, f="C"),
        T("lock", 340, 138, 500, 48, 36, "good", f="K"), T("clock", 1240, 48, 600, 96, 84, "value", "right", "K"),
        T("date", 1240, 144, 600, 50, 40, "title", "right", "K"), T("snr", 80, 885, 300, 60, 48, W, f="K"),
        T("stats", 400, 885, 1440, 60, 38, W, "right", "K"), T("summary", 80, 945, 1760, 50, 40, "title", "center", "K"),
        T("now", 80, 997, 1760, 42, 30, W, "center", "C")],
        {"snr": (80, 725, 1760, 110)}, logos((70, 55, 240, 144)), "dots", "Rainbow",
        static=[("0", 80, 842), ("25", 510, 842), ("50", 942, 842), ("75", 1374, 842), ("100", 1785, 842)]),
    # 4. giant channel logo, everything about the channel in colored cards below it
    "bigpicon": dict(lay([(30, 30, 1080, 560), (1140, 30, 750, 560), (30, 610, 1860, 440)], [
        T("picon_txt", 155, 60, 830, 498, 60, "title", "center", "K"), T("date", 1175, 62, 340, 56, 42, "title", f="K"),
        T("clock", 1500, 50, 360, 76, 64, "value", "right", "K"),
        T("snr", 1725, 380, 140, 60, 46, W, "right", "K"), T("agc", 1725, 480, 140, 60, 46, W, "right", "K"),
        T("lock", 1180, 543, 320, 36, 30, "good", f="K"), T("crypt", 1450, 543, 410, 36, 30, "title", "right", "K"),
        T("channel", 60, 622, 1000, 86, 64, f="C"), T("provider", 60, 704, 800, 44, 30, "title", f="C"),
        T("provlogo_txt", 1470, 630, 190, 110, 26, "title", "center", "K"), T("satlogo_txt", 1680, 630, 190, 110, 40, "value", "center", "K"),
        T("now", 60, 962, 1250, 44, 34, W, f="C"), T("next", 60, 1006, 1250, 38, 26, "title", f="C")] + [
        T(k, x, y + 36, w, 50, 40, W, "center", "K") for k, _, _, x, y, w, h in CHIPS],
        {"snr": (1180, 380, 530, 60), "agc": (1180, 480, 530, 60)},
        logos((155, 60, 830, 498), (1470, 630, 190, 110), (1680, 630, 190, 110)), "gem", "Candy",
        epg=(1340, 990, 520, 14)), chips=CHIPS),
    # 5. every detail in centred cells, with a small live window
    "allinfo": dict(lay([(30, 150, 470, 620), (510, 150, 470, 620), (990, 150, 900, 620), (30, 790, 1860, 260)], [
        T("channel", 230, 30, 800, 56, 42, f="C"), T("provider", 230, 86, 600, 36, 24, "title", f="C"),
        T("clock", 1500, 30, 370, 60, 52, "value", "right", "K"), T("date", 1500, 90, 370, 40, 32, "title", "right", "K"),
        T("snr", 1765, 681, 110, 36, 30, W, "right", "K"), T("agc", 1765, 723, 110, 36, 30, W, "right", "K"),
        T("now", 60, 800, 1800, 48, 34, W, "center", "C"), T("next", 60, 868, 1800, 40, 26, "title", "center", "C")] + [
        T(k, x, y, w, h, 28, W, "center", "K") for k, x, y, w, h, _ in VALUES] + [
        T(k, x, 956, w, 66, 30, W, "center", "K") for _, k, _, x, w in CARDS],
        {"snr": (1095, 684, 660, 30), "agc": (1095, 726, 660, 30)},
        logos((50, 35, 160, 96), (1100, 35, 170, 90), (1290, 35, 170, 90)), "chevron", "Candy",
        video=(1100, 165, 680, 383), epg=(460, 853, 1000, 9)),
        pills=PILLS + [(n, c, x, 918, w, 112) for n, _, c, x, w in CARDS], tags=[("SNR", 1045, 699), ("AGC", 1045, 741)]),
    # 6. original: a vivid equalizer wave
    "aurora": dict(lay([(30, 25, 1860, 150), (30, 848, 1860, 207)], [
        T("picon_txt", 55, 48, 170, 104, 26, "title", "center", "K"), T("channel", 250, 38, 820, 72, 52, f="C"),
        T("provider", 250, 112, 820, 42, 28, "title", f="C"),
        T("provlogo_txt", 1090, 55, 170, 90, 22, "title", "center", "K"), T("satlogo_txt", 1280, 55, 170, 90, 34, "value", "center", "K"),
        T("clock", 1500, 38, 360, 76, 64, "value", "right", "K"), T("date", 1500, 116, 360, 42, 32, "title", "right", "K"),
        T("lock", 940, 210, 500, 56, 46, "good", "center", "K"), T("peak", 940, 272, 500, 40, 32, "title", "center", "K"),
        T("stats", 910, 322, 560, 40, 28, W, "center", "K"),
        T("snr", 1480, 186, 380, 140, 130, W, "right", "K"), T("agc", 1600, 330, 260, 50, 42, "value", "right", "K"),
        T("now", 60, 966, 1800, 44, 32, W, "center", "C"), T("next", 60, 1009, 1800, 34, 24, "title", "center", "C")] + [
        T(k, x, y + 34, w, 50, 36, W, "center", "K") for k, _, _, x, y, w, h in ACHIPS],
        {"snr": (60, 400, 1800, 370), "agc": (60, 792, 1800, 38)},
        logos((55, 48, 170, 104), (1090, 55, 170, 90), (1280, 55, 170, 90)), "wave", "Candy",
        epg=(660, 1045, 600, 7)), chips=ACHIPS, tags=[("SNR", 1540, 345), ("AGC", 1560, 355)][1:]),
    # 7. original: twin neon towers around the channel
    "towers": dict(lay([(30, 30, 300, 1020), (1590, 30, 300, 1020), (360, 30, 1200, 1020)], [
        T("snr", 40, 962, 280, 76, 66, "good", "center", "K"), T("agc", 1600, 962, 280, 76, 66, "title", "center", "K"),
        T("provlogo_txt", 400, 55, 170, 90, 22, "title", "center", "K"), T("satlogo_txt", 1350, 55, 170, 90, 34, "value", "center", "K"),
        T("date", 700, 46, 520, 42, 32, "title", "center", "K"), T("clock", 700, 90, 520, 78, 66, "value", "center", "K"),
        T("picon_txt", 735, 180, 450, 260, 44, "title", "center", "K"), T("channel", 390, 446, 1140, 72, 56, W, "center", "C"),
        T("provider", 390, 518, 1140, 40, 28, "title", "center", "C"), T("stats", 390, 884, 1140, 36, 28, W, "center", "K"),
        T("now", 390, 924, 1140, 44, 32, "value", "center", "C"), T("next", 390, 969, 1140, 34, 24, "title", "center", "C"),
        T("lock", 400, 1008, 540, 36, 28, "good", "left", "K"), T("peak", 980, 1008, 540, 36, 28, "title", "right", "K")] + [
        T(k, x, y + 36, w, 50, 34, W, "center", "K") for k, _, _, x, y, w, h in TCHIPS],
        {"snr": (80, 110, 200, 835), "agc": (1640, 110, 200, 835)},
        logos((735, 180, 450, 260), (400, 55, 170, 90), (1350, 55, 170, 90)), "tower", "Candy"),
        chips=TCHIPS, tags=[("SNR", 180, 72), ("AGC", 1740, 72)]),
}

PVALUES = [('freq', 1657, 222, 215, 54), ('pol', 1657, 287, 215, 54), ('sr', 1657, 352, 215, 54), ('fec', 1657, 417, 215, 54), ('system', 1657, 482, 215, 54), ('mod', 1657, 547, 215, 54), ('sat', 1657, 612, 215, 54)]
PPILLS = [('Frequency', 'ff2d75', 1432, 222, 215, 54), ('Polarization', 'ff6a00', 1432, 287, 215, 54), ('Symbol rate', 'ffd000', 1432, 352, 215, 54), ('FEC', '5dff1f', 1432, 417, 215, 54), ('System', '00e5ff', 1432, 482, 215, 54), ('Modulation', '4d7cff', 1432, 547, 215, 54), ('Satellite', 'c44dff', 1432, 612, 215, 54)]
# Pro: the first template, rebuilt with vivid colors
PRO = dict(lay([(30, 20, 1860, 130), (30, 170, 540, 520, "SIGNAL"), (590, 170, 800, 520, "LEVELS"), (1410, 170, 480, 520, "TRANSPONDER"),
        (30, 710, 1360, 250, "LIVE HISTORY"), (1410, 710, 480, 250, "SERVICE"), (30, 975, 1860, 90)], [
    T("picon_txt", 50, 35, 160, 96, 22, "title", "center", "K"), T("channel", 230, 30, 550, 60, 44, f="C"),
    T("provider", 230, 90, 550, 40, 26, "title", f="C"),
    T("provlogo_txt", 800, 40, 170, 90, 22, "title", "center", "K"), T("satlogo_txt", 990, 40, 170, 90, 34, "value", "center", "K"),
    T("clock", 1460, 30, 400, 66, 58, "value", "right", "K"), T("date", 1460, 98, 400, 38, 30, "title", "right", "K"),
    T("peak", 120, 458, 360, 36, 24, "title", "center", "K"), T("lock", 60, 626, 480, 48, 40, "good", "center", "K"),
    T("snr", 1200, 232, 160, 64, 54, W, "right", "K"), T("agc", 1200, 382, 160, 64, 54, W, "right", "K"),
    T("stats", 610, 540, 760, 44, 32, "value", "center", "K"), T("ber", 610, 598, 760, 44, 32, "title", "center", "K"),
    T("tuner", 1430, 765, 440, 46, 36, W, "center", "K"), T("res", 1430, 815, 440, 44, 34, "value", "center", "K"),
    T("pids", 1430, 868, 440, 80, 25, "title", "center", "K"),
    T("now", 60, 978, 1800, 46, 32, W, "center", "C"), T("next", 60, 1024, 1800, 36, 24, "title", "center", "C")] + [
    T(k, x, y, w, h, 34, W, "center", "K") for k, x, y, w, h in PVALUES],
    {"snr": (620, 300, 740, 56), "agc": (620, 450, 740, 56)},
    logos((50, 35, 160, 96), (800, 40, 170, 90), (990, 40, 170, 90)), "gem", "Candy",
    hist=[(60 + i * 33, 768, 24, 175) for i in range(40)]),
    pills=PPILLS, tags=[("SNR  QUALITY", 725, 268), ("AGC  RF POWER", 735, 418)], dial=(90, 195), histcolors=['#00ff1987', '#00ff196a', '#00ff194d', '#00ff192f', '#00ff2019', '#00ff3d19', '#00ff5a19', '#00ff7819', '#00ff9519', '#00ffb219', '#00ffcf19', '#00ffed19', '#00f3ff19', '#00d6ff19', '#00b9ff19', '#009bff19', '#007eff19', '#0061ff19', '#0043ff19', '#0026ff19', '#0019ff29', '#0019ff46', '#0019ff64', '#0019ff81', '#0019ff9e', '#0019ffbb', '#0019ffd9', '#0019fff6', '#0019eaff', '#0019cdff', '#0019afff', '#001992ff', '#001975ff', '#001958ff', '#00193aff', '#00191dff', '#003219ff', '#005019ff', '#006d19ff', '#008a19ff'])

CPILLS, CVALUES, MPILLS, MVALUES, GCHIPS = [('Frequency', 'ff2d75', 50, 232, 215, 60), ('Polarization', 'ff6a00', 50, 333, 215, 60), ('Symbol rate', 'ffd000', 50, 434, 215, 60), ('FEC', '5dff1f', 50, 535, 215, 60), ('System', '00e5ff', 50, 636, 215, 60), ('Modulation', '4d7cff', 50, 737, 215, 60), ('Satellite', 'c44dff', 50, 838, 215, 60)], [('freq', 275, 232, 215, 60), ('pol', 275, 333, 215, 60), ('sr', 275, 434, 215, 60), ('fec', 275, 535, 215, 60), ('system', 275, 636, 215, 60), ('mod', 275, 737, 215, 60), ('sat', 275, 838, 215, 60)], [('Frequency', 'ff2d75', 1432, 610, 215, 52), ('Polarization', 'ff6a00', 1432, 672, 215, 52), ('Symbol rate', 'ffd000', 1432, 734, 215, 52), ('FEC', '5dff1f', 1432, 796, 215, 52), ('System', '00e5ff', 1432, 858, 215, 52), ('Modulation', '4d7cff', 1432, 920, 215, 52), ('Satellite', 'c44dff', 1432, 982, 215, 52)], [('freq', 1657, 610, 215, 52), ('pol', 1657, 672, 215, 52), ('sr', 1657, 734, 215, 52), ('fec', 1657, 796, 215, 52), ('system', 1657, 858, 215, 52), ('mod', 1657, 920, 215, 52), ('sat', 1657, 982, 215, 52)], [('freq', 'FREQUENCY', 'ff2d75', 55, 812, 292, 108), ('pol', 'POLARIZATION', 'ff6a00', 358, 812, 292, 108), ('sr', 'SYMBOL RATE', 'ffd000', 661, 812, 292, 108), ('fec', 'FEC', '5dff1f', 964, 812, 292, 108), ('system', 'SYSTEM', '00e5ff', 1267, 812, 292, 108), ('mod', 'MODULATION', '4d7cff', 1570, 812, 292, 108)]

def header():
    return [T("picon_txt", 50, 35, 160, 96, 22, "title", "center", "K"), T("channel", 230, 30, 550, 60, 44, f="C"),
        T("provider", 230, 90, 550, 40, 26, "title", f="C"),
        T("provlogo_txt", 800, 40, 170, 90, 22, "title", "center", "K"), T("satlogo_txt", 990, 40, 170, 90, 34, "value", "center", "K"),
        T("clock", 1460, 30, 400, 66, 58, "value", "right", "K"), T("date", 1460, 98, 400, 38, 30, "title", "right", "K")]

def head_logos():
    return logos((50, 35, 160, 96), (800, 40, 170, 90), (990, 40, 170, 90))

def levels2(x, y1, y2):
    return [T("snr", x + 560, y1, 180, 52, 46, W, "right", "K"), T("agc", x + 560, y2, 180, 52, 46, W, "right", "K")]

COCKPIT = dict(lay([(30, 20, 1860, 130), (30, 170, 480, 790, "TRANSPONDER"), (530, 170, 860, 790, "SIGNAL"), (1410, 170, 480, 250, "SERVICE"),
        (1410, 440, 480, 520, "LIVE HISTORY"), (30, 975, 1860, 90)], header() + levels2(590, 650, 772) + [
    T("peak", 780, 452, 360, 36, 24, "title", "center", "K"), T("lock", 710, 598, 500, 46, 38, "good", "center", "K"),
    T("stats", 590, 892, 740, 34, 28, "value", "center", "K"), T("ber", 590, 926, 740, 30, 24, "title", "center", "K"),
    T("tuner", 1430, 222, 440, 46, 36, W, "center", "K"), T("res", 1430, 270, 440, 44, 34, "value", "center", "K"),
    T("pids", 1430, 322, 440, 80, 24, "title", "center", "K"),
    T("now", 60, 978, 1800, 46, 32, W, "center", "C"), T("next", 60, 1024, 1800, 36, 24, "title", "center", "C")] + [
    T(k, x, y, w, h, 36, W, "center", "K") for k, x, y, w, h in CVALUES],
    {"snr": (590, 706, 740, 52), "agc": (590, 828, 740, 52)}, head_logos(), "gem", "Candy",
    hist=[(1440 + i * 11, 505, 8, 435) for i in range(40)]),
    pills=CPILLS, tags=[("SNR  QUALITY", 700, 678), ("AGC  RF POWER", 710, 800)], dial=(750, 182))

CINEMA = dict(lay([(30, 20, 1860, 130), (30, 505, 1860, 78), (30, 595, 450, 460), (500, 595, 890, 460), (1410, 595, 480, 460)],
    header() + levels2(575, 624, 756) + [
    T("peak", 75, 868, 360, 36, 24, "title", "center", "K"), T("lock", 75, 990, 360, 46, 36, "good", "center", "K"),
    T("stats", 575, 892, 740, 40, 30, "value", "center", "K"), T("ber", 575, 942, 740, 36, 28, "title", "center", "K"),
    T("tuner", 575, 990, 240, 40, 30, W, "left", "K"), T("res", 1075, 990, 240, 40, 30, "value", "right", "K"),
    T("now", 60, 508, 1800, 42, 30, W, "center", "C"), T("next", 60, 548, 1800, 32, 22, "title", "center", "C")] + [
    T(k, x, y, w, h, 34, W, "center", "K") for k, x, y, w, h in MVALUES],
    {"snr": (575, 682, 740, 56), "agc": (575, 814, 740, 56)}, head_logos(), "gem", "Candy", see_through=True),
    pills=MPILLS, tags=[("SNR  QUALITY", 685, 650), ("AGC  RF POWER", 695, 782)], dial=(45, 605))

GIANT = dict(lay([(20, 20, 1880, 1040)], [
    T("picon_txt", 45, 40, 220, 132, 30, "title", "center", "K"), T("channel", 290, 40, 1050, 90, 68, f="C"),
    T("provider", 290, 130, 1050, 44, 30, "title", f="C"),
    T("date", 1360, 40, 500, 50, 40, "title", "right", "K"), T("clock", 1360, 92, 500, 86, 74, "value", "right", "K"),
    T("snr", 1650, 556, 220, 100, 74, W, "right", "K"), T("agc", 1650, 692, 220, 100, 74, "value", "right", "K"),
    T("now", 340, 934, 1240, 50, 36, W, "center", "C"), T("next", 340, 988, 1240, 40, 28, "title", "center", "C"),
    T("lock", 60, 965, 280, 50, 40, "good", "left", "K"), T("peak", 1560, 970, 300, 40, 28, "title", "right", "K")] + [
    T(k, x, y + 40, w, 62, 48, W, "center", "K") for k, _, _, x, y, w, h in GCHIPS],
    {"snr": (170, 548, 1460, 118), "agc": (170, 690, 1460, 100)}, logos((45, 40, 220, 132)), "tube", "Candy"),
    chips=GCHIPS, tags=[("SNR", 100, 607), ("AGC", 100, 740)])

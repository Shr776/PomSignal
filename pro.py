# -*- coding: utf-8 -*-
import os
from . import layout as L

HERE = os.path.dirname(os.path.abspath(__file__))
_done = False


def register_fonts():
    global _done
    if not _done:
        from enigma import addFont
        for alias, fn in (("PomM", "Medium"), ("PomB", "Bold"), ("PomX", "ExtraBold")):
            addFont(os.path.join(HERE, "fonts", "Inter-%s.otf" % fn), alias, 100, False)
        addFont(os.path.join(HERE, "fonts", "Cairo-Bold.ttf"), "PomC", 100, False)
        addFont(os.path.join(HERE, "fonts", "ChakraPetch-Bold.ttf"), "PomK", 100, False)
        _done = True


def img(name):
    return os.path.join(HERE, "images", name)


def label(name, x, y, w, h, size, font, color, align, static=None):
    if font == "C":  # Cairo is tall: give it room so letters are not cut
        y, h = y - 7, h + 14
    what = 'eLabel text="%s"' % static if static else 'widget name="%s"' % name
    return ('<%s position="%d,%d" size="%d,%d" font="Pom%s;%d" foregroundColor="%s" halign="%s" '
            'valign="center" transparent="1" zPosition="4"/>' % (what, x, y, w, h, font, size, color, align))


def skin(style, theme, colors):
    lay = L.LAYOUTS[style]
    bg, card, value, title, agc, snr = ["#00" + c for c in colors]
    role = {"white": "#00ffffff", "value": value, "title": title, "good": snr}
    parts = (("top", 0, 150), ("bottom", 500, 580)) if style == "cinema" else (("full", 0, 1080),)
    out = ['<ePixmap position="0,%d" size="1920,%d" pixmap="%s" alphatest="%s" zPosition="1"/>'
           % (y, h, img("bg_%s_%s_%s.png" % (style, theme, p)), "blend" if lay["clear"] else "off") for p, y, h in parts]
    for n, x, y, w, h, size, font, color, align in lay["texts"]:
        out.append(label(n, x, y, w, h, size, font, role[color], align))
    for text, x, y in lay["static"]:
        out.append(label(None, x, y, 240, 40, 26, "M", title, "left", text))
    for key, (x, y, w, h) in lay["bars"].items():
        up = ' orientation="orBottomToTop"' if lay["kind"] == "tower" else ""
        out.append('<widget name="%s_bar" position="%d,%d" size="%d,%d" pixmap="%s" transparent="1"%s '
                   'zPosition="4"/>' % (key, x, y, w, h, img("bar_%s_%s_%s.png" % (style, key, theme)), up))
    for key, box in lay["logos"].items():
        out.append('<widget name="%s" position="%d,%d" size="%d,%d" scale="1" alphatest="blend" zPosition="5"/>' % ((key,) + box))
    for i, box in enumerate(lay.get("digits", ())):
        out.append('<widget name="dg%d" position="%d,%d" size="%d,%d" alphatest="blend" zPosition="5"/>' % ((i,) + box))
    for i, box in enumerate(lay.get("needles", ())):
        out.append('<widget name="needle%d" position="%d,%d" size="%d,%d" alphatest="blend" zPosition="3"/>' % ((i,) + box))
    if lay["dial"]:
        out.append('<widget name="dial" position="%d,%d" size="%d,%d" alphatest="blend" zPosition="3"/>'
                   % (lay["dial"] + (lay.get("dialsize", L.DIAL_SIZE),) * 2))
    if lay["epg"]:
        out.append('<widget name="epg_bar" position="%d,%d" size="%d,%d" foregroundColor="%s" backgroundColor="%s" '
                   'zPosition="4"/>' % (lay["epg"] + (value, bg)))
    if lay["video"]:
        out.append('<widget source="session.VideoPicture" render="Pig" position="%d,%d" size="%d,%d" '
                   'backgroundColor="#ff000000" zPosition="6"/>' % lay["video"])
    for i, (x, y, w, h) in enumerate(lay["hist"]):
        i += 40 - len(lay["hist"])
        out.append('<widget name="g%d" position="%d,%d" size="%d,%d" orientation="orBottomToTop" '
                   'foregroundColor="%s" backgroundColor="%s" zPosition="4"/>' % (i, x, y, w, h, lay["histcolors"][i - 40 + len(lay["hist"])] if "histcolors" in lay else snr, card))
    out.append('<widget name="update_notice" position="1400,20" size="500,40" '
               'font="PomB;24" foregroundColor="#00ff2a" halign="right" '
               'valign="center" transparent="1" zPosition="6"/>')
    return '<screen position="0,0" size="1920,1080" flags="wfNoBorder" backgroundColor="%s">%s</screen>' % (
        "#ff000000" if lay["clear"] else bg, "".join(out))

# -*- coding: utf-8 -*-
"""PomSignal - transponder and signal viewer for Enigma2 (FHD 1920x1080)."""
import time
from enigma import ePoint, eSize, eTimer, eEPGCache, iServiceInformation as I, eDVBFrontendParametersSatellite as SP
from Components.Pixmap import Pixmap
from Tools.LoadPixmap import LoadPixmap
from . import pro, layout, picons, glyphs, satname, update
from Components.ActionMap import ActionMap
from Components.Label import Label
from Components.ProgressBar import ProgressBar
from Components.config import config, configfile, ConfigSubsection, ConfigSelection
from Plugins.Plugin import PluginDescriptor
from Screens.Screen import Screen

VERSION = "7.4"
STYLES = layout.ORDER
EXTRA = ("now", "next", "date", "sid", "vpid", "apid", "pcr", "pmt", "tsid", "onid", "fps", "codec", "crypt",
         "pilot", "rolloff", "band", "locktime")
BARS = 40

# name: (background, card, values, titles, AGC bar, SNR bar)
THEMES = {
    "Main": ("02030a", "0a0d26", "fff000", "00bbff", "ff0033", "00ff2a"),
    "Champagne": ("0c0907", "18110d", "ffecc8", "d6b478", "d6b478", "7dffa0"),
}
THEME_NAMES = ["Main"]


def theme_of(style):
    return "Champagne" if style == "dash" else "Main"


config.plugins.pomsignal = ConfigSubsection()
config.plugins.pomsignal.style = ConfigSelection(default="pro", choices=STYLES)
THEMES.update({"Champagne": ("0c0907", "18110d", "ffecc8", "d6b478", "d6b478", "7dffa0"),
               "Sapphire": ("060a12", "0a0f1b", "d7f0ff", "becadc", "3caaff", "7dffd0"),
               "Ruby": ("10050a", "1b090d", "ffe1e1", "c8bebe", "ff2846", "9dff8a")})


def make_skin(style, theme="Neon"):
    return pro.skin(style, theme, THEMES[theme])


def lookup(value, pairs):
    for const, label in pairs:
        if value == getattr(SP, const, None):
            return label
    return "-"


class PomSignalScreen(Screen):
    def __init__(self, session, style, theme):
        pro.register_fonts()
        self.skin = make_skin(style, theme)
        self.theme = theme
        Screen.__init__(self, session)
        self.style = style
        self.history = [0] * BARS
        self.peak = 0.0
        self._last_snr = None
        self.update_available = None
        for name in ("channel", "sat", "lock", "freq", "pol", "sr", "fec", "system",
                     "mod", "snr", "agc", "db", "ber", "summary", "peak",
                     "provider", "clock", "tuner", "res", "pids", "stats", "picon_txt", "provlogo_txt", "satlogo_txt") + EXTRA:
            self[name] = Label("-")
        self["update_notice"] = Label("")
        self["dial"] = Pixmap()
        for i in range(6):
            self["dg%d" % i] = Pixmap()
        self.digit_shown = {}
        self["needle0"] = Pixmap()
        self["needle1"] = Pixmap()
        self.needle_step = [None, None]
        self.digit_cache = {}
        for key in layout.LOGOS:
            self[key] = Pixmap()
        self.logos = {}
        self.dbs = []
        self.dial_step = None
        self.logo_key = None
        self["snr_bar"] = ProgressBar()
        self["agc_bar"] = ProgressBar()
        for i in range(BARS):
            self["g%d" % i] = ProgressBar()
        self["epg_bar"] = ProgressBar()
        self.locked_at = None
        self["actions"] = ActionMap(["OkCancelActions", "ColorActions", "DirectionActions"], {
            "left": lambda: self.zap(False), "right": lambda: self.zap(True),
            "cancel": self.close, "ok": self.next_style, "blue": self.next_style,
            "yellow": self.open_update}, -1)
        self.timer = eTimer()
        self.timer.callback.append(self.refresh)
        self.epg_timer = eTimer()
        self.epg_timer.callback.append(self.refresh_epg)
        self.onLayoutFinish.append(self.start)
        self.onClose.append(self.timer.stop)
        self.onClose.append(self.epg_timer.stop)

    def start(self):
        self.refresh()
        self.refresh_epg()
        self.timer.start(1500, False)
        self.epg_timer.start(15000, False)
        update.check_async(self._on_update_result)

    def _on_update_result(self, info):
        if info and info.has_update:
            self.update_available = info
            self["update_notice"].setText("Update %s available - YELLOW: update" % info.version)

    def open_update(self):
        self.session.open(update.UpdateScreen, self.update_available)

    def next_style(self):
        self.close((STYLES[(STYLES.index(self.style) + 1) % len(STYLES)], self.theme))

    def zap(self, forward):
        from Screens.InfoBar import InfoBar
        bar = InfoBar.instance
        if bar:
            bar.zapDown() if forward else bar.zapUp()

    def read(self):
        service = self.session.nav.getCurrentService()
        if service is None:
            return "-", {}
        info = service.info()
        frontend = service.frontendInfo()
        data = frontend.getAll(True) if frontend else None
        return (info.getName() if info else "-"), (data or {})

    def refresh(self):
        name, d = self.read()
        self["channel"].setText(name or "-")

        freq = d.get("frequency")
        sr = d.get("symbol_rate")
        freq = "%d" % round(freq / 1000.0) if freq else "-"
        sr = "%d" % round(sr / 1000.0) if sr else "-"
        pol = lookup(d.get("polarization"), (("Polarisation_Horizontal", "H"), ("Polarisation_Vertical", "V"),
                     ("Polarisation_CircularLeft", "L"), ("Polarisation_CircularRight", "R")))
        fec = lookup(d.get("fec_inner"), tuple(("FEC_" + f.replace("/", "_"), f) for f in
                     ("Auto", "1/2", "2/3", "3/4", "3/5", "4/5", "5/6", "6/7", "7/8", "8/9", "9/10")))
        system = lookup(d.get("system"), (("System_DVB_S", "DVB-S"), ("System_DVB_S2", "DVB-S2")))
        mod = lookup(d.get("modulation"), (("Modulation_QPSK", "QPSK"), ("Modulation_8PSK", "8PSK"),
                     ("Modulation_16APSK", "16APSK"), ("Modulation_32APSK", "32APSK"), ("Modulation_Auto", "Auto")))
        for key, value in (("freq", freq), ("pol", pol), ("sr", sr), ("fec", fec), ("system", system), ("mod", mod)):
            self[key].setText(value)
        self["summary"].setText("%s  %s  %s    FEC %s    %s  %s" % (freq, pol, sr, fec, system, mod))

        pos = d.get("orbital_position")
        sat = "-"
        if pos is not None:
            sat = "%.1f %s" % ((pos if pos <= 1800 else 3600 - pos) / 10.0, "E" if pos <= 1800 else "W")
        self["sat"].setText(sat)

        snr = int((d.get("tuner_signal_quality") or 0) * 100 // 65535)
        agc = int((d.get("tuner_signal_power") or 0) * 100 // 65535)
        for key, value in (("snr", snr), ("agc", agc)):
            self[key].setText(("SNR %d%%" if self.style == "bigdb" and key == "snr" else "%d%%") % value)
            self[key + "_bar"].setValue(value)

        raw = d.get("tuner_signal_quality_db")
        db = raw / 100.0 if raw is not None and 0 <= raw < 10000 else None
        self["db"].setText("%.2f dB" % db if db is not None else "N/A")
        if db is not None:
            self.peak = max(self.peak, db)
        self["peak"].setText("PEAK %.2f dB" % self.peak)

        ber = d.get("tuner_bit_error_rate")
        self["ber"].setText("BER %s" % (ber if ber is not None else "-"))
        state = d.get("tuner_state", "-")
        self["lock"].setText(str(state))

        for i, value in enumerate((snr, agc) if "needles" in layout.LAYOUTS[self.style] else ()):
            step, widget = int(round(value / 4.0)), self["needle%d" % i]
            if step != self.needle_step[i] and widget.instance:
                pixmap = LoadPixmap(pro.img("needle_%s_%d.png" % (self.theme, step)), cached=False)
                if pixmap:
                    widget.instance.setPixmap(pixmap)
                    self.needle_step[i] = step
        self.refresh_pro(db)
        if "digits" in layout.LAYOUTS[self.style]:
            self.draw_digits(db)
        if snr != self._last_snr:
            self._last_snr = snr
            self.history = self.history[1:] + [snr]
            for i, value in enumerate(self.history):
                self["g%d" % i].setValue(value)


def extra_info(self):
    service = self.session.nav.getCurrentService()
    return service.info() if service else None


def refresh_pro(self, db):
    self["clock"].setText(time.strftime("%H:%M:%S"))
    step = int(round(min(db or 0, 17.0) / 17.0 * layout.DIAL_STEPS))
    if layout.LAYOUTS[self.style]["dial"] and step != self.dial_step and self["dial"].instance:
        pixmap = LoadPixmap(pro.img("dial_%s_%d.png" % (self.style, step)), cached=False)
        if pixmap:
            self["dial"].instance.setPixmap(pixmap)
            self.dial_step = step
    if db is not None:
        self.dbs = (self.dbs + [db])[-BARS * 3:]
        self["stats"].setText("MIN %.2f    AVG %.2f    MAX %.2f" % (min(self.dbs), sum(self.dbs) / len(self.dbs), max(self.dbs)))
    frontend = self.session.nav.getCurrentService()
    frontend = frontend.frontendInfo() if frontend else None
    num = (frontend.getAll(True) or {}).get("tuner_number") if frontend else None
    self["tuner"].setText("Tuner %s" % "ABCDEFGH"[num] if num is not None and 0 <= num < 8 else "Tuner -")
    info = extra_info(self)
    if not info:
        return
    show_satline(self, info)

    def hexa(key):
        v = info.getInfo(key)
        return "%04X" % v if v >= 0 else "-"
    self["pids"].setText("SID %s   VPID %s   APID %s\nPMT %s   TSID %s" % tuple(
        hexa(k) for k in (I.sSID, I.sVideoPID, I.sAudioPID, I.sPMTPID, I.sTSID)))
    name = info.getName() or ""
    provider = info.getInfoString(I.sProvider) or ""
    playing = self.session.nav.getCurrentlyPlayingServiceReference()
    ref = playing.toString() if playing else ""
    data = self.read()[1]
    pos = data.get("orbital_position")
    if self.logo_key != (ref, name, provider, pos):
        self.logo_key = (ref, name, provider, pos)
        self.peak, self.dbs, self.history, self.locked_at = 0.0, [], [0] * BARS, None
        show_logo(self, "picon", picons.find("channel", picons.channel_names(ref, name)), "PICON")
        show_logo(self, "provlogo", picons.find("provider", picons.variants(provider)), provider[:14] or "PROVIDER")
        show_logo(self, "satlogo", picons.find("sat", picons.sat_names(pos)), self["sat"].getText())
    for key, const in (("sid", I.sSID), ("vpid", I.sVideoPID), ("apid", I.sAudioPID), ("pcr", I.sPCRPID),
                       ("pmt", I.sPMTPID), ("tsid", I.sTSID), ("onid", I.sONID)):
        self[key].setText(hexa(const))
    fps = info.getInfo(I.sFrameRate)
    self["fps"].setText("%g" % (fps / 1000.0) if fps > 0 else "-")
    self["codec"].setText({0: "MPEG2", 1: "H.264", 7: "HEVC"}.get(info.getInfo(I.sVideoType), "-"))
    self["crypt"].setText("SCRAMBLED" if info.getInfo(I.sIsCrypted) == 1 else "FREE TO AIR")
    self["pilot"].setText(lookup(data.get("pilot"), (("Pilot_On", "On"), ("Pilot_Off", "Off"), ("Pilot_Unknown", "Auto"))))
    self["rolloff"].setText(lookup(data.get("rolloff"), (("RollOff_alpha_0_35", "0.35"), ("RollOff_alpha_0_25", "0.25"),
                            ("RollOff_alpha_0_20", "0.20"), ("RollOff_auto", "Auto"))))
    freq = data.get("frequency") or 0
    self["band"].setText("High" if freq >= 11700000 else "Low")
    self["date"].setText(time.strftime("%d-%m-%Y"))
    if db is not None:
        self.locked_at = self.locked_at or time.time()
        secs = int(time.time() - self.locked_at)
        self["locktime"].setText("Locked %02d:%02d:%02d" % (secs // 3600, secs // 60 % 60, secs % 60))
    w, h = info.getInfo(I.sVideoWidth), info.getInfo(I.sVideoHeight)
    self["res"].setText("%dx%d" % (w, h) if w > 0 and h > 0 else "-")


def refresh_epg(self):
    """EPG is refreshed by its own timer (15s), not on every signal tick."""
    service = self.session.nav.getCurrentService()
    if not service:
        return
    playing = self.session.nav.getCurrentlyPlayingServiceReference()
    show_epg(self, playing)


def show_satline(screen, info):
    """Satellite name and transponder on every template; the provider too where the line is wide."""
    provider = info.getInfoString(I.sProvider) or ""
    sat = satname.describe(screen.read()[1].get("orbital_position"))
    parts = []
    if sat:
        parts = [sat, "%s %s %s" % tuple(screen[k].getText() for k in ("freq", "pol", "sr"))]
    width = max([t[3] for t in layout.LAYOUTS[screen.style]["texts"] if t[0] == "provider"] or [0])
    if provider and (width >= 800 or not parts):
        parts.append(provider)
    screen["provider"].setText("   |   ".join(parts) or "-")


def show_logo(screen, key, path, fallback):
    widget = screen[key]
    if not widget.instance:
        return
    if screen.logos.get(key) != path:
        screen.logos[key] = path
        pixmap = LoadPixmap(path, cached=False) if path else None
        if pixmap:
            widget.instance.setPixmap(pixmap)
            widget.show()
        else:
            widget.hide()
    elif not path:
        widget.hide()
    screen[key + "_txt"].setText("" if path else fallback)


def show_epg(screen, ref):
    cache = eEPGCache.getInstance()
    for key, direction, tag in (("now", 0, "NOW"), ("next", 1, "NEXT")):
        event = cache.lookupEventTime(ref, -1, direction) if ref else None
        if event:
            start = event.getBeginTime()
            screen[key].setText("%s  %s  %s" % (tag, time.strftime("%H:%M", time.localtime(start)), event.getEventName()))
            if key == "now" and event.getDuration() > 0:
                screen["epg_bar"].setValue(max(0, min(100, int((time.time() - start) * 100 / event.getDuration()))))
        else:
            screen[key].setText("%s  -" % tag)
            if key == "now":
                screen["epg_bar"].setValue(0)


PomSignalScreen.refresh_pro = refresh_pro
PomSignalScreen.refresh_epg = refresh_epg


def draw_digits(self, db):
    if self.style in glyphs.SETS:
        return draw_slanted(self, db)
    prefix = "xs"
    text = "%5.2f" % db if db is not None else "--.--"
    for i, char in enumerate(list(text) + ["dB"]):
        widget = self["dg%d" % i]
        if not widget.instance or self.digit_shown.get(i) == char:
            continue
        self.digit_shown[i] = char
        if char == " ":
            widget.hide()
            continue
        name = {".": "dot", "-": "dash", "dB": "unit"}.get(char, char)
        if name not in self.digit_cache:
            self.digit_cache[name] = LoadPixmap(pro.img("num_%s_%s.png" % (prefix, name)), cached=False)
        if self.digit_cache[name]:
            widget.instance.setPixmap(self.digit_cache[name])
            widget.show()


def draw_slanted(self, db):
    """Italic digits of different widths: each one is moved so there are no gaps, and the row stays centred."""
    text = "%.2f" % db if db is not None else "--.--"
    if self.digit_shown.get("text") == text:
        return
    names = [{".": "dot", "-": "dash"}.get(c, c) for c in text] + ["unit"]
    height, top, centre, advance, width, prefix = glyphs.SETS[self.style]
    x = centre - sum(advance[n] for n in names) // 2
    for i in range(6):
        widget = self["dg%d" % i]
        if not widget.instance:
            return
        if i >= len(names):
            widget.hide()
            continue
        name = names[i]
        if name not in self.digit_cache:
            self.digit_cache[name] = LoadPixmap(pro.img("num_%s_%s.png" % (prefix, name)), cached=False)
        widget.instance.resize(eSize(width[name], height))
        widget.instance.move(ePoint(x, top))
        if self.digit_cache[name]:
            widget.instance.setPixmap(self.digit_cache[name])
            widget.show()
        x += advance[name]
    self.digit_shown["text"] = text


PomSignalScreen.draw_digits = draw_digits


def open_screen(session):
    cfg = config.plugins.pomsignal

    def closed(choice=None):
        if choice:
            cfg.style.value = choice[0]
            cfg.style.save()
            configfile.save()
            open_screen(session)

    style = cfg.style.value
    session.openWithCallback(closed, PomSignalScreen, style, theme_of(style))


def main(session, **kwargs):
    open_screen(session)


def Plugins(**kwargs):
    return [PluginDescriptor(icon="plugin.png", name="PomSignal", description="Transponder and signal viewer %s" % VERSION,
                             where=[PluginDescriptor.WHERE_PLUGINMENU, PluginDescriptor.WHERE_EXTENSIONSMENU],
                             fnc=main)]

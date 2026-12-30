# -*- coding: utf-8 -*-
"""Satellite name for an orbital position, independent of any picon pack."""
import re
import xml.etree.ElementTree as ET

FALLBACK = {70: "Eutelsat 7E", 90: "Eutelsat 9E", 100: "Eutelsat 10E", 130: "Hot Bird", 160: "Eutelsat 16E",
            192: "Astra 1", 235: "Astra 3", 260: "Badr", 282: "Astra 2", 360: "Eutelsat 36E", 420: "Turksat",
            460: "AzerSpace", 520: "TurkmenAlem", 525: "Yahsat", 530: "Express AM6", 3530: "Nilesat / Eutelsat 7W",
            3520: "Eutelsat 8W", 3300: "Hispasat"}
_names = None


def _load():
    names = {}
    for path in ("/etc/tuxbox/satellites.xml", "/etc/enigma2/satellites.xml"):
        try:
            for sat in ET.parse(path).getroot().findall("sat"):
                pos = int(sat.get("position")) % 3600
                text = re.sub(r"\(?\s*-?\d+(\.\d+)?\s*\u00b0?\s*[EW]\b\s*\)?", "", sat.get("name") or "")
                text = text.strip(" -:,")
                if text:
                    names[pos] = text if len(text) <= 28 else text[:27] + "\u2026"
        except Exception:
            continue
    return names


def describe(pos):
    """'Hot Bird  13.0 E', or an empty string when the service is not from a satellite."""
    global _names
    if pos is None:
        return ""
    if _names is None:
        _names = _load()
    pos = pos % 3600
    degrees = "%.1f %s" % ((pos if pos <= 1800 else 3600 - pos) / 10.0, "E" if pos <= 1800 else "W")
    name = _names.get(pos) or FALLBACK.get(pos)
    return "%s  %s" % (name, degrees) if name else degrees

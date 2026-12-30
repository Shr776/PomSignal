# -*- coding: utf-8 -*-
"""Find channel, provider and satellite logos already installed on the receiver."""
import os
import re

ROOTS = ["/usr/lib/enigma2/python/Plugins/Extensions/PomSignal/logos", "/media/hdd", "/media/usb",
         "/media/mmc", "/usr/share/enigma2", "/"]
FOLDERS = {"channel": ("picon", "XPicons/picon"), "provider": ("piconProv", "XPicons/provider"),
           "sat": ("piconSat", "XPicons/satellite")}


def variants(name):
    name = (name or "").strip()
    out = []
    for n in (name, name.lower(), name.upper()):
        out += [n, n.replace(" ", ""), n.replace(" ", "_"), re.sub(r"[^A-Za-z0-9]", "", n)]
    return [n for n in out if n and "/" not in n]


def find(kind, names):
    for root in ROOTS:
        for folder in FOLDERS[kind]:
            base = os.path.join(root, folder)
            if not os.path.isdir(base):
                continue
            for name in names:
                path = os.path.join(base, name + ".png")
                if os.path.isfile(path):
                    return path
    return None


def channel_names(ref, name):
    out = []
    if ref:
        parts = ref.split(":")[:10]
        if len(parts) == 10:
            out.append("_".join(parts))
            # many picon packs only ship the DVB "1_0_1" variant
            out.append("_".join(["1", "0", "1"] + parts[3:]))
    return out + variants(name)


def sat_names(pos):
    if pos is None:
        return []
    side = "E" if pos <= 1800 else "W"
    deg = (pos if pos <= 1800 else 3600 - pos) / 10.0
    return ["%d%s" % (round(deg * 10), side), "%.1f%s" % (deg, side), "%.1f" % deg if side == "E" else "-%.1f" % deg, str(pos)]

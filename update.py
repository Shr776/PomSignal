# -*- coding: utf-8 -*-
"""Online updater for PomSignal.

Downloads installer.sh from GitHub and runs it. The installer itself
reads the repository tree, downloads every file and replaces the plugin.
"""
import os
import threading
import time
import urllib.request

from enigma import eTimer
from Components.ActionMap import ActionMap
from Components.Label import Label
from Components.ProgressBar import ProgressBar
from Screens.MessageBox import MessageBox
from Screens.Screen import Screen

PLUGIN_DIR = os.path.dirname(os.path.abspath(__file__))
VERSION_FILE = os.path.join(PLUGIN_DIR, "version.txt")
GITHUB_USER = "Shr776"
GITHUB_REPO = "PomSignal"
GITHUB_BRANCH = "main"
RAW_BASE = "https://raw.githubusercontent.com/%s/%s/%s" % (GITHUB_USER, GITHUB_REPO, GITHUB_BRANCH)
VERSION_URL = RAW_BASE + "/version.txt"
INSTALLER_URL = RAW_BASE + "/installer.sh"
INSTALLER_PATH = "/tmp/pomsignal_installer.sh"
FROM_PLUGIN_FLAG = "/tmp/pomsignal_from_plugin"
NEED_RESTART_FLAG = "/tmp/pomsignal_need_restart"


def read_current():
    try:
        with open(VERSION_FILE, "r") as f:
            return f.readline().strip()
    except Exception:
        return "0.0"


def read_remote(timeout=10):
    try:
        req = urllib.request.Request(VERSION_URL, headers={"User-Agent": "PomSignal"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "ignore").strip().splitlines()[0].strip()
    except Exception:
        return None


def _ver_tuple(v):
    try:
        return tuple(int(x) for x in v.replace("v", "").split("."))
    except Exception:
        return (0,)


def has_update(remote):
    if not remote:
        return False
    return _ver_tuple(remote) > _ver_tuple(read_current())


class UpdateInfo(object):
    def __init__(self, current, remote):
        self.current = current
        self.remote = remote
        self.has_update = has_update(remote)
        self.version = remote


def check_sync():
    cur = read_current()
    rem = read_remote()
    return UpdateInfo(cur, rem)


def check_async(callback):
    """Run check_sync() in a background thread and call callback(info) when done."""
    def worker():
        info = check_sync()
        try:
            callback(info)
        except Exception:
            pass
    t = threading.Thread(target=worker)
    t.daemon = True
    t.start()


def _download_installer(path=INSTALLER_PATH):
    req = urllib.request.Request(INSTALLER_URL, headers={"User-Agent": "PomSignal"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o755)
    return path


def _run_installer():
    """Run installer.sh in the background (does not block Enigma2)."""
    if os.path.exists(FROM_PLUGIN_FLAG):
        os.remove(FROM_PLUGIN_FLAG)
    open(FROM_PLUGIN_FLAG, "w").close()
    if os.path.exists(NEED_RESTART_FLAG):
        os.remove(NEED_RESTART_FLAG)
    return os.system("sh %s > /tmp/pomsignal_update.log 2>&1" % INSTALLER_PATH)


def restart_enigma2():
    os.system("init 4; sleep 2; init 3")


class UpdateScreen(Screen):
    """Small screen showing current/remote version and letting the user update."""

    skin = """
    <screen position="360,280" size="1200,520" title="PomSignal Update" backgroundColor="#ff101018">
        <widget name="title" position="40,20" size="1120,60" font="PomB;40" halign="center" valign="center" foregroundColor="#ffffffff"/>
        <widget name="line1" position="40,90" size="1120,50" font="PomM;30" halign="center" valign="center" foregroundColor="#ff00bbff"/>
        <widget name="line2" position="40,150" size="1120,50" font="PomB;36" halign="center" valign="center" foregroundColor="#fffff000"/>
        <widget name="status" position="40,220" size="1120,50" font="PomM;28" halign="center" valign="center" foregroundColor="#ffffffff"/>
        <widget name="bar" position="40,290" size="1120,30" foregroundColor="#ff00ff2a" backgroundColor="#ff0a0d26"/>
        <widget name="hint" position="40,440" size="1120,50" font="PomM;26" halign="center" valign="center" foregroundColor="#ff00bbff"/>
    </screen>
    """

    def __init__(self, session, info=None):
        Screen.__init__(self, session)
        self.info = info
        self["title"] = Label("PomSignal Update")
        self["line1"] = Label("")
        self["line2"] = Label("")
        self["status"] = Label("")
        self["bar"] = ProgressBar()
        self["hint"] = Label("")
        self.busy = False
        self["actions"] = ActionMap(["OkCancelActions"], {
            "ok": self.on_ok,
            "cancel": self.close,
        }, -1)
        self.onLayoutFinish.append(self.on_start)

    def on_start(self):
        if self.info is None:
            self["line1"].setText("Checking GitHub...")
            self["status"].setText("")
            self["hint"].setText("")
            self.timer = eTimer()
            self.timer.callback.append(self._check_done)
            self.timer.start(50, True)
            threading.Thread(target=self._check_worker, daemon=True).start()
        else:
            self._show_info(self.info)

    def _check_worker(self):
        info = check_sync()
        self._check_result = info
        # Trigger a timer tick on the main thread
        self.timer.start(50, True)

    def _check_done(self):
        self._show_info(getattr(self, "_check_result", None))

    def _show_info(self, info):
        if info is None:
            self["line1"].setText("Could not reach GitHub")
            self["line2"].setText("")
            self["status"].setText("Check your internet connection and try again.")
            self["hint"].setText("EXIT: close")
            self.info = None
            return
        self.info = info
        self["line1"].setText("Current: %s    Latest: %s" % (info.current, info.remote or "?"))
        if info.has_update:
            self["line2"].setText("Update available: %s" % info.version)
            self["status"].setText("Press OK to update now")
            self["hint"].setText("OK: update    EXIT: close")
        else:
            self["line2"].setText("You are up to date")
            self["status"].setText("")
            self["hint"].setText("EXIT: close")

    def on_ok(self):
        if self.busy:
            return
        if not self.info or not self.info.has_update:
            self.close()
            return
        self.busy = True
        self["bar"].setValue(5)
        self["status"].setText("Downloading installer...")
        self["hint"].setText("Please wait...")
        threading.Thread(target=self._update_worker, daemon=True).start()

    def _update_worker(self):
        try:
            _download_installer()
            self._set_status("Running installer...", 20)
            _run_installer()
            self._set_status("Done. Restart to apply.", 100)
            self._update_done(True)
        except Exception as e:
            self._set_status("Failed: %s" % e, 0)
            self._update_done(False)

    def _set_status(self, text, pct):
        self._pending_status = text
        self._pending_pct = pct
        self._status_timer = eTimer()
        self._status_timer.callback.append(self._apply_status)
        self._status_timer.start(10, True)

    def _apply_status(self):
        self["status"].setText(self._pending_status)
        self["bar"].setValue(self._pending_pct)

    def _update_done(self, ok):
        self._pending_done = ok
        self._done_timer = eTimer()
        self._done_timer.callback.append(self._on_done)
        self._done_timer.start(10, True)

    def _on_done(self):
        self.busy = False
        if getattr(self, "_pending_done", False):
            self.session.openWithCallback(self._after_restart,
                MessageBox, "Update finished. Restart Enigma2 now?", MessageBox.TYPE_YESNO)
        else:
            self["hint"].setText("EXIT: close")

    def _after_restart(self, answer):
        if answer:
            restart_enigma2()
        self.close()

#!/bin/sh
#
# ============================================================
#   PomSignal Plugin Installer v1.0
# ============================================================
#
#   Transponder and Signal Viewer for Enigma2
#
#   GitHub: https://github.com/Shr776/PomSignal
#
#   Reads the GitHub repository tree and installs every file
#   with the same folder structure (root files, fonts/ ...).
#   Files added to GitHub later are installed automatically.
# ============================================================

# --- Settings ---
PLUGIN_NAME="PomSignal"
PLUGIN_VERSION="7.5"
PLUGIN_DIR="/usr/lib/enigma2/python/Plugins/Extensions/PomSignal"
GITHUB_USER="Shr776"
GITHUB_REPO="PomSignal"
GITHUB_BRANCH="main"
GITHUB_RAW="https://raw.githubusercontent.com/${GITHUB_USER}/${GITHUB_REPO}/${GITHUB_BRANCH}"
GITHUB_API="https://api.github.com/repos/${GITHUB_USER}/${GITHUB_REPO}/git/trees/${GITHUB_BRANCH}?recursive=1"
TEMP_DIR="/tmp/pomsignal_install"
LOG_FILE="/tmp/pomsignal_install.log"

# Files that must exist, otherwise the installation is aborted
CRITICAL_FILES="__init__.py plugin.py version.txt"

: > "$LOG_FILE"

# --- Header ---
echo "=========================================="
echo "  PomSignal Plugin Installer v${PLUGIN_VERSION}"
echo "=========================================="
echo ""
echo " Installing to: $PLUGIN_DIR"
echo " Log file: $LOG_FILE"
echo ""

# --- Check wget ---
if ! which wget >/dev/null 2>&1; then
    echo "[ERROR] wget not found!"
    echo "Please install wget first:"
    echo "  opkg update && opkg install wget"
    exit 1
fi

# --- Prepare temp dir ---
rm -rf "$TEMP_DIR"
mkdir -p "$TEMP_DIR/files"

# ============================================================
# Build the list of files to install
# ============================================================
echo ">>> Reading file list from GitHub..."

LIST_RAW="$TEMP_DIR/list_raw.txt"
LIST="$TEMP_DIR/list.txt"
: > "$LIST_RAW"

# 1) Ask the GitHub API for the full tree of the repository
if wget -q --no-check-certificate "$GITHUB_API" -O "$TEMP_DIR/tree.json" 2>>"$LOG_FILE" && [ -s "$TEMP_DIR/tree.json" ]; then
    tr ',{}' '\n\n\n' < "$TEMP_DIR/tree.json" | awk '
        /"path"[ ]*:/ { p=$0; sub(/^.*"path"[ ]*:[ ]*"/, "", p); sub(/".*$/, "", p) }
        /"type"[ ]*:/ { if ($0 ~ /"blob"/ && p != "") print p; p="" }
    ' > "$LIST_RAW"
fi

# 2) Fallback: built-in list (used when the API is blocked or rate-limited)
if [ ! -s "$LIST_RAW" ]; then
    echo "    [WARNING] Could not read GitHub file list, using built-in list"
    cat > "$LIST_RAW" <<'FALLBACK_EOF'
__init__.py
plugin.py
update.py
layout.py
extra.py
glyphs.py
picons.py
pro.py
satname.py
version.txt
plugin.png
fonts/Inter-Medium.otf
fonts/Inter-Bold.otf
fonts/Inter-ExtraBold.otf
fonts/Cairo-Bold.ttf
fonts/ChakraPetch-Bold.ttf
FALLBACK_EOF
fi

# Remove repository-only files (not part of the plugin)
grep -v -E '(^|/)\.|^README\.md$|^installer\.sh$|^LICENSE' "$LIST_RAW" > "$LIST"

TOTAL=$(wc -l < "$LIST" | tr -d ' ')
echo "    Found $TOTAL files to install"
echo ""

# ============================================================
# Download function (3 attempts per file)
# ============================================================
download_file() {
    local rel="$1"
    local dest="$TEMP_DIR/files/$rel"
    local url="$GITHUB_RAW/$(echo "$rel" | sed 's/ /%20/g')"
    local try=1

    mkdir -p "$(dirname "$dest")"

    while [ "$try" -le 3 ]; do
        rm -f "$dest"
        if wget -q --no-check-certificate "$url" -O "$dest" 2>>"$LOG_FILE"; then
            # Empty files are only allowed for __init__.py
            if [ -s "$dest" ] || [ "$(basename "$rel")" = "__init__.py" ]; then
                return 0
            fi
        fi
        try=$((try + 1))
        sleep 1
    done

    echo "    [ERROR] Failed to download $rel"
    echo "FAILED: $url" >> "$LOG_FILE"
    rm -f "$dest"
    return 1
}

# --- Files whose name is worth showing (the rest only update the percentage) ---
is_important() {
    case "$1" in
        __init__.py|plugin.py|version.txt|update.py|installer.sh) return 0 ;;
        fonts/*) return 0 ;;
        *) return 1 ;;
    esac
}

# --- Download everything ---
echo ">>> Downloading plugin files..."
OK_COUNT=0
FAILED_COUNT=0
FAILED_LIST=""
INDEX=0
: > "$TEMP_DIR/ok.txt"

while IFS= read -r rel; do
    [ -z "$rel" ] && continue
    INDEX=$((INDEX + 1))

    PERCENT=$((INDEX * 100 / TOTAL))
    printf "\r[ %3d%% ]  %d/%d  " "$PERCENT" "$INDEX" "$TOTAL"

    if is_important "$rel"; then
        printf "\n  -> %s\n" "$rel"
    fi

    if download_file "$rel"; then
        OK_COUNT=$((OK_COUNT + 1))
        echo "$rel" >> "$TEMP_DIR/ok.txt"
    else
        FAILED_COUNT=$((FAILED_COUNT + 1))
        FAILED_LIST="$FAILED_LIST
      - $rel"
    fi
done < "$LIST"

printf "\n\n"

# --- Abort if a critical file is missing ---
for cf in $CRITICAL_FILES; do
    if [ ! -f "$TEMP_DIR/files/$cf" ]; then
        echo ""
        echo "[ERROR] Critical file missing: $cf"
        echo "        Installation aborted. Existing plugin was not changed."
        echo "        Check your internet connection and try again."
        echo "        Details: $LOG_FILE"
        rm -rf "$TEMP_DIR"
        exit 1
    fi
done

echo ""
echo ">>> Downloaded $OK_COUNT of $TOTAL files"
if [ "$FAILED_COUNT" -gt 0 ]; then
    echo "[WARNING] $FAILED_COUNT file(s) failed to download:$FAILED_LIST"
    echo "Continuing anyway..."
fi

# ============================================================
# Install (same folder structure as GitHub)
# ============================================================
echo ""
echo ">>> Installing plugin files..."

mkdir -p "$PLUGIN_DIR"
cp -rf "$TEMP_DIR/files/." "$PLUGIN_DIR/" 2>>"$LOG_FILE"

# --- Remove old pyc ---
echo ">>> Removing old .pyo / .pyc files..."
find "$PLUGIN_DIR" -name "*.pyo" -exec rm -f {} \; 2>/dev/null
find "$PLUGIN_DIR" -name "*.pyc" -exec rm -f {} \; 2>/dev/null
rm -rf "$PLUGIN_DIR/__pycache__" 2>/dev/null

# --- Permissions ---
find "$PLUGIN_DIR" -type d -exec chmod 755 {} \; 2>/dev/null
find "$PLUGIN_DIR" -type f -exec chmod 644 {} \; 2>/dev/null

# --- Verify that every downloaded file really landed in the plugin folder ---
MISSING=0
while IFS= read -r rel; do
    [ -z "$rel" ] && continue
    if [ ! -f "$PLUGIN_DIR/$rel" ]; then
        echo "    [ERROR] Not installed: $rel"
        MISSING=$((MISSING + 1))
    fi
done < "$TEMP_DIR/ok.txt"

if [ "$MISSING" -gt 0 ]; then
    echo "[WARNING] $MISSING file(s) were not copied. Check free space: df -h"
else
    echo "    [OK] All downloaded files verified"
fi

# --- Show version ---
NEW_VERSION=$(cat "$PLUGIN_DIR/version.txt" 2>/dev/null | head -n 1)
echo ""
echo "=========================================="
echo "  [OK] PomSignal installed successfully!"
echo "=========================================="
echo "  Version: $NEW_VERSION"
echo "  Path: $PLUGIN_DIR"
echo "  Files: $OK_COUNT"
echo ""

# --- Telegram Channels ---
echo ""
echo "======================================================"
echo "                 JOIN US ON TELEGRAM"
echo "======================================================"
echo "  Main Channel:      @VUSOLO"
echo "                     https://t.me/VuSolo"
echo ""
echo "  Feeds Channel:     @PomFeed"
echo "                     https://t.me/PomFeed"
echo ""
echo "  Support Group:     @PomSat"
echo "                     https://t.me/PomSat"
echo ""
echo "  Developer:         @Shr776"
echo "                     https://t.me/Shr776"
echo "======================================================"
echo ""

# --- Cleanup temp files BEFORE footer ---
rm -rf "$TEMP_DIR"

# ============================================================
# BIG ASCII TEXT FOOTER (Slim, Centered & Spaced)
# ============================================================
echo ""
echo ""
echo "         _     _                 __              _    _ _ "
echo "        | |   (_)_ __  _   ___  __/ _| ___  _ __ / \\  | | |"
echo "        | |   | | '_ \\| | | \\ \\/ / |_ / _ \\| '__/ _ \\ | | |"
echo "        | |___| | | | | |_| |>  <|  _| (_) | |  / ___ \\| | |"
echo "        |_____|_|_| |_|\\__,_/_/\\_\\_|  \\___/|_| /_/   \\_\\_|_|"
echo ""
echo "                     ======================="
echo ""
echo "              J o i n   u s :   h t t p s : / / t . m e / V u S o l o"
echo ""
echo "                     ======================="
echo ""
echo ""

# --- Horizontal Countdown ---
echo ">>> Restarting Enigma2 in 10 seconds:"
for i in 10 9 8 7 6 5 4 3 2 1; do
    echo -n "$i... "
    sleep 1
done
echo ""
echo ""
echo "   [OK] Restarting now!"

# --- Restart Flag ---
if [ -f /tmp/pomsignal_from_plugin ]; then
    echo ">>> Restart flag created for plugin update"
    touch /tmp/pomsignal_need_restart
fi

# --- Restart Enigma2 ---
if [ -f /tmp/pomsignal_from_plugin ]; then
    :
else
    echo ">>> Restarting Enigma2..."
    init 4 >/dev/null 2>&1
    sleep 2
    init 3 >/dev/null 2>&1
fi

exit 0

#!/bin/bash
# Tahap 5 — jadikan folder proyek HyperFrames 1920x1080 + salin pustaka SFX seri + template beats (+ logo channel bila ada).
# Pakai: init.sh <proyek> [file-logo.png|jpg]   (aman diulang; tidak menimpa .vox/beats.py yang sudah ada)
set -euo pipefail
P="$(mkdir -p "$1" && cd "$1" && pwd)"; SK="$(cd "$(dirname "$0")/.." && pwd)"
if [ ! -f "$P/hyperframes.json" ]; then
  T="$(dirname "$P")/.hf-init-$$"
  (cd "$(dirname "$P")" && npx -y hyperframes init "$(basename "$T")" --example blank --resolution landscape --non-interactive --skip-skills --skill hyperframes >/dev/null 2>&1)
  cp -Rn "$T/." "$P/" 2>/dev/null || true; rm -rf "$T"
fi
mkdir -p "$P/assets/sfx" "$P/assets/bgm" "$P/compositions" "$P/.vox"
cp -n "$SK"/assets/sfx/* "$P/assets/sfx/" 2>/dev/null || true
[ -f "$P/.vox/beats.py" ] || cp "$SK/templates/beats_blank.py" "$P/.vox/beats.py"
if [ "${2:-}" != "" ] && [ -f "$2" ]; then
  ext="${2##*.}"; ext="$(echo "$ext" | tr 'A-Z' 'a-z')"; [ "$ext" = "jpeg" ] && ext=jpg
  cp "$2" "$P/assets/logo.$ext"; echo "logo: assets/logo.$ext ($(sips -g pixelWidth "$P/assets/logo.$ext" 2>/dev/null | awk '/pixelWidth/{print $2}') px)"
fi
echo "proyek siap: $P  (lanjut: scripts/zones.sh, isi .vox/beats.py, lalu bake/run_audit.sh)"

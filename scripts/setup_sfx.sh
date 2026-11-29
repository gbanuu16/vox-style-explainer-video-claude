#!/bin/bash
# Lengkapi SFX yang tidak ikut di repo (lisensi Pixabay/HyperFrames tidak boleh disebar ulang sebagai file mentah).
# Diambil dari paket npm `hyperframes` (pustaka bawaan media-use), lalu turunan dibuat dengan ffmpeg.
# Pakai: bash scripts/setup_sfx.sh   (sekali setelah clone; aman diulang)
set -euo pipefail
SK="$(cd "$(dirname "$0")/.." && pwd)"; OUT="$SK/assets/sfx"; mkdir -p "$OUT"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
LIB="$(find "$HOME/.npm/_npx" -path '*node_modules/hyperframes/dist/skills/media-use/audio/assets/sfx' -type d 2>/dev/null | head -1 || true)"
if [ -z "$LIB" ]; then
  (cd "$TMP" && npm pack hyperframes --silent >/dev/null && tar xzf hyperframes-*.tgz)
  LIB="$TMP/package/dist/skills/media-use/audio/assets/sfx"
fi
[ -d "$LIB" ] || { echo "Pustaka SFX HyperFrames tidak ditemukan. Jalankan 'npx hyperframes --version' lalu ulangi."; exit 1; }
for f in pop ping whoosh-short chime click-soft key-press typing notification error sparkle; do
  [ -f "$OUT/$f.mp3" ] || cp "$LIB/$f.mp3" "$OUT/$f.mp3"; done
ff(){ [ -f "$OUT/$2" ] || ffmpeg -v error -y -i "$1" ${@:3} -c:a libmp3lame -q:a 2 "$OUT/$2"; }
ff "$LIB/impact-bass-1.mp3" crash.mp3
ff "$LIB/impact-bass-2.mp3" bass-drop.mp3
ff "$LIB/error.mp3" buzz.mp3 -af atrim=0.58:0.96,asetpts=PTS-STARTPTS
ff "$LIB/chime.mp3" slowdown.mp3 -af asetrate=44100*0.62,aresample=44100,atempo=0.8
ff "$LIB/ping.mp3" ding-serius.mp3 -af asetrate=44100*0.7,aresample=44100
ff "$LIB/ping.mp3" ding-kecil.mp3 -af asetrate=44100*1.2,aresample=44100,volume=0.8
# tear.mp3: pengganti suara robekan dari SFX kertas CC0 (ganti dengan suara transisi milikmu bila ada)
ff "$OUT/paper-spread.mp3" tear.mp3 -af atempo=1.6,highpass=f=900,afade=t=out:st=0.35:d=0.2
echo "SFX lengkap: $(ls "$OUT"/*.mp3 | wc -l | tr -d ' ') file di $OUT"

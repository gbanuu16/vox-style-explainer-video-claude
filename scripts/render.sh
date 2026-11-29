#!/bin/bash
# Tahap 8 — render final + verifikasi (durasi, loudness, contact sheet 12 frame).
# Pakai: render.sh <proyek> [out.mp4] [draft|looks|delivery]
set -euo pipefail
P="$(cd "$1" && pwd)"; OUT="${2:-$(dirname "$P")/$(basename "$P").mp4}"; Q="${3:-delivery}"
cd "$P"
npx hyperframes render --quality "$Q" -o "$OUT" > .vox/render.log 2>&1 || { tail -20 .vox/render.log; exit 1; }
grep -E "MB ·|rendered in" .vox/render.log | head -2
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
R=$(python3 -c "import re;print(re.search(r'data-composition-id=\"main\"[^>]*data-duration=\"([0-9.]+)\"',open('index.html').read()).group(1))")
echo "durasi MP4 $D dtk (root $R)"
ffmpeg -i "$OUT" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo
N=$(python3 -c "print(int($D*30))")
SEL=$(python3 -c "n=$N;print('+'.join(f'eq(n\\\\,{int(n*(i+.5)/12)})' for i in range(12)))")
ffmpeg -v error -y -i "$OUT" -vf "select='$SEL',scale=480:-2,tile=4x3" -frames:v 1 -fps_mode vfr "$P/.vox/final_sheet.png"
echo "MP4: $OUT"; echo "lembar frame: $P/.vox/final_sheet.png (WAJIB dilihat)"

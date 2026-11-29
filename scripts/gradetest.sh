#!/bin/bash
# Tahap 3 — bandingkan grade pada 1 frame: kiri-atas mentah, kanan-atas LUT saja, kiri-bawah LUT+koreksi seri (default), kanan-bawah koreksi saja.
# Pakai: gradetest.sh <proyek> [klip=c1] [detik=tengah] [lut.cube]   -> .vox/grades.png (lihat, pilih --grade untuk master.py)
set -euo pipefail
P="$(cd "$1" && pwd)"; C="${2:-c1}"; SK="$(cd "$(dirname "$0")/.." && pwd)"
LUT="${4:-$SK/assets/luts/dlogm-pocket3-rec709.cube}"
F=$(python3 -c "import json;print([c['path'] for c in json.load(open('$P/.vox/clips.json')) if c['id']=='$C'][0])")
T="${3:-$(python3 -c "import json;print([c['duration']/2 for c in json.load(open('$P/.vox/clips.json')) if c['id']=='$C'][0])")}"
CORR="colorbalance=rs=-0.05:bs=0.05:rm=-0.04:gm=0.005:bm=0.03:rh=-0.01:bh=0.01,eq=saturation=0.9:contrast=1.07,curves=master='0/0.015 0.2/0.18 0.8/0.82 1/0.985'"
[ -f "$LUT" ] || { echo "LUT tidak ada: $LUT — unduh LUT D-Log M → Rec.709 dari situs DJI, simpan di assets/luts/dlogm-pocket3-rec709.cube, atau beri path .cube sebagai argumen ke-4."; exit 1; }
cp "$LUT" "$P/.vox/grade.cube"
cd "$P/.vox" && ffmpeg -v error -y -ss "$T" -i "$F" -frames:v 1 -filter_complex "[0:v]scale=960:-2:flags=lanczos,format=gbrpf32le,split=4[a][b][c][d];[a]null[a1];[b]lut3d=grade.cube[b1];[c]lut3d=grade.cube,$CORR[c1];[d]$CORR[d1];[a1][b1]hstack[t];[c1][d1]hstack[u];[t][u]vstack,format=rgb24" grades.png
echo "$P/.vox/grades.png  (kiri-atas mentah | kanan-atas LUT | kiri-bawah LUT+koreksi = --grade dlogm | kanan-bawah koreksi = --grade rec709)"

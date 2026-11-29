#!/bin/bash
# Tahap 4c — ukur posisi pemateri di master untuk SEMUA jenis footage (kamera/framing apa pun).
# Pakai: zones.sh <proyek>  -> .vox/zones_grid.png (3 frame master + grid 100 px berlabel). LIHAT gambarnya, lalu tulis
# .vox/zones.json:  {"face":[x,y], "head":[x0,y0,x1,y1], "body":[x0,y0,x1,y1], "ok_pairs":[]}
#   face  = titik tengah wajah (pusat zoom close-up; dipakai juga build(face="xpx ypx"))
#   head  = kotak kepala+jilbab/rambut termasuk sedikit ruang;  body = bahu–dada sampai batas meja/laptop, termasuk tangan yang sering bergerak
# Kolom aman overlay TH = di luar head/body (kiri: x < body.x0-20, kanan: x > body.x1+30). Audit (bake/run_audit.sh) membaca file ini.
set -euo pipefail
P="$(cd "$1" && pwd)"; M="$P/assets/th.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M")
A=$(python3 -c "print(round($D*.15,2))"); B=$(python3 -c "print(round($D*.5,2))"); C=$(python3 -c "print(round($D*.85,2))")
F="drawgrid=w=100:h=100:t=1:c=red@0.55"
for t in $A $B $C; do ffmpeg -v error -y -ss "$t" -i "$M" -frames:v 1 -vf "scale=1920:1080,$F" "$P/.vox/zg_$t.png"; done
ffmpeg -v error -y -i "$P/.vox/zg_$A.png" -i "$P/.vox/zg_$B.png" -i "$P/.vox/zg_$C.png" -filter_complex "[0][1][2]vstack=3,scale=960:-1" "$P/.vox/zones_grid.png"
rm -f "$P"/.vox/zg_*.png
echo "lihat: $P/.vox/zones_grid.png  (frame di $A / $B / $C dtk) lalu tulis $P/.vox/zones.json"

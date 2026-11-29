#!/bin/bash
# Masker pemateri per frame (badan + TANGAN + laptop/meja di depan) untuk audit ketat.
# Zona statis zones.json dari 3 frame tidak menangkap tangan yang bergerak -> aset bisa "menghalangi pembicara".
# Pakai: mask.sh <proyek>    (setelah master.py + smooth.py; ±3 menit untuk 4 menit video di Apple Silicon)
# Hasil: .vox/mask192.gray (192x108 abu-abu, 4 fps, 1 byte/piksel) dan .vox/mask_sheet.png (cek visual)
set -euo pipefail
P="$(cd "$1" && pwd)"; cd "$P"
ffmpeg -v error -y -i assets/th.mp4 -vf "fps=4,scale=640:360" -an -c:v libx264 -crf 20 .vox/proxy4.mp4
npx hyperframes remove-background .vox/proxy4.mp4 -o .vox/proxy4_cut.mov 2>&1 | grep -E "Removed|rror" || true
ffmpeg -v error -y -i .vox/proxy4_cut.mov -vf "alphaextract,scale=192:108:flags=area,format=gray" -f rawvideo .vox/mask192.gray
ffmpeg -v error -y -i .vox/proxy4_cut.mov -vf "select='not(mod(n\,80))',alphaextract,scale=320:180,tile=4x3" -frames:v 1 .vox/mask_sheet.png
rm -f .vox/proxy4_cut.mov
echo "masker: $P/.vox/mask192.gray  ($(($(stat -f%z .vox/mask192.gray) / 20736)) frame) — lihat .vox/mask_sheet.png"

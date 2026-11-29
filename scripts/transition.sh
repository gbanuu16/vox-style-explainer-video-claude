#!/bin/bash
# Transisi TH<->BR dari FILE pengguna (mis. kertas sobek .mov ProRes 4444 / .webm ber-alpha di folder video).
# Pakai: transition.sh <proyek> <file-transisi>
# Hasil: assets/transition.webm (VP9 alpha), assets/sfx/transition.mp3 (bila file bersuara),
#        .vox/transition.json {"mid": detik kertas menutup penuh (tengah), "dur": durasi, "audio": bool}
# Di beats.py: use_file_transition(P, SEG) sebelum build(), add_file_transition(P, SEG) di akhir (voxmotion).
set -euo pipefail
P="$(cd "$1" && pwd)"; SRC="$2"
mkdir -p "$P/assets/sfx" "$P/.vox"
ffmpeg -v error -y -i "$SRC" -an -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 6M -auto-alt-ref 0 "$P/assets/transition.webm"
AUD=false
if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$SRC" | grep -q .; then
  ffmpeg -v error -y -i "$SRC" -vn -c:a libmp3lame -q:a 2 "$P/assets/sfx/transition.mp3"; AUD=true
fi
FPS=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 "$SRC")
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
ALPHA=$(ffprobe -v error -select_streams v -show_entries stream=pix_fmt -of csv=p=0 "$SRC")
ffmpeg -v error -i "$SRC" -vf "alphaextract,format=gray,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -f null - 2>/dev/null \
  | grep YAVG | sed 's/.*=//' > "$P/.vox/transition_alpha.txt" || true
python3 - "$P" "$FPS" "$DUR" "$AUD" "$ALPHA" <<'PY'
import sys, json
P, fps, dur, aud, pix = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4] == 'true', sys.argv[5]
a, b = fps.split('/'); fps = float(a) / float(b or 1)
v = [float(x) for x in open(f'{P}/.vox/transition_alpha.txt').read().split()]
full = [i for i, x in enumerate(v) if x >= 250]
if not v or not full:
    print(f'PERINGATAN: tidak ada alpha / tidak pernah menutup penuh (pix_fmt {pix}). Pakai titik tengah durasi.')
    mid = dur / 2
else:
    mid = (full[0] + full[-1] + 1) / 2 / fps
    print(f'kertas menutup penuh: {full[0]/fps:.2f}–{(full[-1]+1)/fps:.2f} dtk (tengah {mid:.2f})')
json.dump({'mid': round(mid, 3), 'dur': round(dur, 3), 'audio': aud}, open(f'{P}/.vox/transition.json', 'w'))
print('transisi siap:', json.load(open(f'{P}/.vox/transition.json')))
PY

#!/bin/bash
# Tahap 6b — gerbang kualitas: check (0 error wajib) + snapshot di detik tertentu (WAJIB dilihat).
# Pakai: qa.sh <proyek> "1.2,3.4,5.6"     (beri detik tiap beat + tiap transisi)
set -uo pipefail
P="$(cd "$1" && pwd)"; cd "$P"
npx hyperframes check --json > .vox/check.json 2>/dev/null
python3 - <<'PY'
import json;d=json.load(open('.vox/check.json'));out=[]
def w(o):
  if isinstance(o,dict):
    if o.get('severity') in('error','warning'): out.append((o['severity'],o.get('code'),str(o.get('selector',''))[:40],str(o.get('time',''))[:7],o.get('message','')[:140]))
    else: [w(v) for v in o.values()]
  elif isinstance(o,list): [w(v) for v in o]
w(d); IGN={'negative_z_index','font_face_local_only','timeline_track_too_dense','gsap_timeline_set_initial_hide'}
e=[x for x in out if x[0]=='error']; print(f'check: {len(e)} error, {len(out)-len(e)} warning')
[print(' ',*x) for x in out if x[1] not in IGN]
PY
[ -n "${2:-}" ] && npx hyperframes snapshot --at "$2" 2>&1 | grep -E "contact-sheet" || true

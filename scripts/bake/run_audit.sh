#!/bin/bash
# Tahap 6f+6g: build (beats.py) -> bake (aset bisa diedit di Studio) -> audit tata letak TH -> laporan tabrakan
# Pakai: run_audit.sh <proyek>   (zona pemateri dari .vox/zones.json — buat dengan scripts/zones.sh)
set -eo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; export B
cd "$1"
python3 .vox/beats.py | tail -1
python3 "$B/bake.py" . | grep -v "^('" | grep -v "bad $" || true
python3 - <<'P'
import re,subprocess,glob,os
idx=open('index.html').read()
specs=[f"{m.group(1)}:{m.group(2)}:{m.group(3)}" for m in re.finditer(r'data-composition-id="([^"]+)" data-composition-src="[^"]+" data-start="([\d.]+)" data-duration="([\d.]+)"', idx) if m.group(1).endswith('-th') or m.group(1) in ('subs','chapters')]
G=sorted(glob.glob(os.path.expanduser('~/.npm/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js')),key=os.path.getmtime)[-1]
N=G.split('/hyperframes/dist/')[0]
C=subprocess.run(['npx','hyperframes','browser','path'],capture_output=True,text=True).stdout.strip().split('\n')[-1]
r=subprocess.run(['node',os.environ['B']+'/audit.mjs',C,G,N+'/puppeteer-core',os.getcwd(),'.vox/audit.json',*specs],capture_output=True,text=True)
print(r.stderr[-500:])
if r.returncode: raise SystemExit('audit gagal')
P
python3 "$B/analyze.py"

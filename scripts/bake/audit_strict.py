#!/usr/bin/env python3
"""Audit KETAT (jalankan dari folder proyek, setelah run_audit.sh):
  (1) aset TH vs MASKER pemateri per frame (scripts/mask.sh; ikut kamera zoom + geser split),
  (2) tumpukan antar-aset di TH DAN B-roll (run_audit/analyze.py hanya TH),
  (3) aset vs label bab / logo.
Pakai: python3 ~/.claude/skills/vox-talkinghead-edit/scripts/bake/audit_strict.py [--rec]
  --rec  rekam ulang kotak semua komposisi (wajib setelah build baru)
Diabaikan sebagai latar: id berakhiran bd / sp / tb / hl / slt (papan, panel split & kontainernya, tabel, sorotan, slot kosong),
coretan <path>, dan pasangan di zones.json "ok_pairs". Momen < 0.4 dtk (masuk/keluar) tidak dilaporkan.
Target: hanya momen <= 1 dtk saat masuk/keluar."""
import json, os, re, sys, glob, subprocess, collections
P = os.getcwd()
B = os.path.dirname(os.path.abspath(__file__))
OUT = '.vox/audit_all.json'
if '--rec' in sys.argv or not os.path.exists(OUT):
    idx = open('index.html').read()
    specs = [f"{m.group(1)}:{m.group(2)}:{m.group(3)}" for m in re.finditer(r'data-composition-id="([^"]+)" data-composition-src="[^"]+" data-start="([\d.]+)" data-duration="([\d.]+)"', idx)]
    G = sorted(glob.glob(os.path.expanduser('~/.npm/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js')), key=os.path.getmtime)[-1]
    N = G.split('/hyperframes/dist/')[0]
    C = subprocess.run(['npx', 'hyperframes', 'browser', 'path'], capture_output=True, text=True).stdout.strip().split('\n')[-1]
    r = subprocess.run(['node', f'{B}/audit.mjs', C, G, N + '/puppeteer-core', P, OUT, *specs], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-800:]); sys.exit(1)
A = json.load(open(OUT))
Z = json.load(open('.vox/zones.json')) if os.path.exists('.vox/zones.json') else {'face': [950, 420]}
FX, FY = Z['face']
OK = set(tuple(p) for p in Z.get('ok_pairs', []))
cam = {round(t, 1): (s, x) for t, s, x in A['cam']}
def camat(t): return cam.get(round(round(t / .2) * .2, 1), (1, 0))
MW, MH = 192, 108
MASK = '.vox/mask192.gray'
raw = open(MASK, 'rb').read() if os.path.exists(MASK) else b''
NF = len(raw) // (MW * MH)
if not NF:
    print('PERINGATAN: .vox/mask192.gray belum ada — jalankan scripts/mask.sh <proyek>. Cek pemateri pakai zona statis.')
    HEAD, BODY = Z.get('head', (790, 190, 1100, 570)), Z.get('body', (600, 540, 1300, 720))
def talent_hits(t, box, s, x, pad=14):
    """kotak aset (layar) -> sumber; hitung piksel masker (1 px = 10x10 layar) / atau irisan zona statis."""
    x0 = FX + (box[0] - pad - x - FX) / s; x1 = FX + (box[2] + pad - x - FX) / s
    y0 = FY + (box[1] - pad - FY) / s;     y1 = FY + (box[3] + pad - FY) / s
    if not NF:
        n = 0
        for z in (HEAD, BODY):
            w = min(x1, z[2]) - max(x0, z[0]); h = min(y1, z[3]) - max(y0, z[1])
            if w > 8 and h > 8: n += int(w * h / 100)
        return n
    f = min(NF - 1, max(0, round(t * 4))); base = f * MW * MH
    a, b = max(0, int(x0 / 10)), min(MW, int(x1 / 10) + 1)
    c, d = max(0, int(y0 / 10)), min(MH, int(y1 / 10) + 1)
    return sum(1 for yy in range(c, d) for v in raw[base + yy * MW + a: base + yy * MW + b] if v > 110)
def ov(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return (w, h) if w > 8 and h > 8 and w * h > 600 else None
chp = {round(t, 1): v for t, v in A['comps'].get('chapters', [])}
LOGO = ('wm-logo', 1806, 18, 1888, 100, 0) if 'id="wm-logo"' in open('index.html').read() else None
BG = re.compile(r'(bd|sp|tb|hl|slt)$')
iss = collections.defaultdict(list)
for cid, fr in A['comps'].items():
    if cid in ('chapters', 'subs'): continue
    th = cid.endswith('-th')
    for t, vis in fr:
        s, x = camat(t) if th else (1, 0)
        k = round(round(t / .2) * .2, 1)
        for i, a in enumerate(vis):
            if th and not a[0].endswith('sp'):
                n = talent_hits(t, a[1:5], s, x)
                if n >= 4: iss[(cid, a[0], 'PEMATERI')].append((t, n))
            for c in vis[i + 1:]:
                if a[5] or c[5] or BG.search(a[0]) or BG.search(c[0]) or (a[0], c[0]) in OK or (c[0], a[0]) in OK: continue
                o = ov(a[1:5], c[1:5])
                if o: iss[(cid, a[0], c[0])].append((t, o[0] * o[1]))
            if a[5] or (th and x < -100): continue          # saat split: label bab & logo disembunyikan
            for c in [('CH:' + v[0],) + tuple(v[1:]) for v in chp.get(k, [])] + ([LOGO] if LOGO else []):
                o = ov(a[1:5], c[1:5])
                if o: iss[(cid, a[0], 'LABEL/LOGO')].append((t, o[0] * o[1]))
rows = []
for (cid, a, b), v in iss.items():
    if len(v) < 2: continue
    rows.append((cid, v[0][0], v[-1][0], len(v) * .2, a, b, max(n for _, n in v)))
rows.sort(key=lambda r: r[1])
for r in rows: print(f"{r[0]} {r[1]:7.1f}-{r[2]:7.1f} ({r[3]:4.1f}s) {r[4]:>10} x {r[5]:<12} {r[6]}")
long = [r for r in rows if r[3] > 1.0]
print(len(rows), 'momen,', len(long), 'lebih dari 1 dtk', '-> PERBAIKI' if long else '-> LULUS')

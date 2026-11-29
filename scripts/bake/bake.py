#!/usr/bin/env python3
"""Jadikan semua aset bisa diedit di HyperFrames Studio:
 - tiap aset (elemen ber-id yang dianimasikan) = klip sendiri (data-start/duration/track) -> bisa digeser di timeline
 - semua animasi helper (POP/SLAP/TEAR/...) direkam lalu ditulis ulang sebagai tl.fromTo("#id", {...}, {...}, detik) literal
   -> Studio bisa membaca, memindah (retime) dan menggeser posisi (drag) tiap aset.
Sumber = .vox/compositions_prebake (hasil beats.py). Pakai (dari folder proyek, SETELAH beats.py): python3 $S/bake/bake.py . [sNN-th.html ...]"""
import json, os, re, subprocess, sys, glob, shutil
P = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else os.getcwd()
HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT, TMP = f'{P}/.vox/compositions_prebake', f'{P}/compositions', f'{P}/.vox/bake_tmp'
os.makedirs(TMP, exist_ok=True)
# puppeteer-core + gsap dari paket hyperframes di cache npx (yang terbaru)
cands = sorted(glob.glob(os.path.expanduser('~/.npm/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js')), key=os.path.getmtime)
GSAP = cands[-1]; NPX = GSAP.split('/hyperframes/dist/')[0]; PUP = f'{NPX}/puppeteer-core'
MARK = '// hf-baked'
CHROME = subprocess.run(['npx', 'hyperframes', 'browser', 'path'], cwd=P, capture_output=True, text=True).stdout.strip().split('\n')[-1]
idx = open(f'{P}/index.html').read()
DUR = {m.group(1): float(m.group(2)) for m in re.finditer(r'data-composition-id="([^"]+)" data-composition-src="[^"]+" data-start="[\d.]+" data-duration="([\d.]+)"', idx)}
TAG = re.compile(r'<([a-zA-Z][\w-]*)((?:\s[^<>]*?)?)(/?)>')
SKIP = {'script', 'style', 'template', 'br'}

def stamp(body, cid):
    """beri id ke SEMUA elemen tanpa id (sementara); kembalikan body + daftar id buatan beats"""
    authored, k, out, pos = [], 0, [], 0
    for m in TAG.finditer(body):
        tag, attrs = m.group(1), m.group(2)
        mid = re.search(r'\sid="([^"]+)"', attrs)
        out.append(body[pos:m.start()]); pos = m.end()
        if mid: authored.append(mid.group(1)); out.append(m.group(0)); continue
        if tag.lower() in SKIP: out.append(m.group(0)); continue
        k += 1
        out.append(f'<{tag} id="{cid}-x{k}"{attrs}{m.group(3)}>')
    out.append(body[pos:])
    return ''.join(out), authored

def js(v): return json.dumps(v, ensure_ascii=False)
def num(x): return ('%.4f' % x).rstrip('0').rstrip('.') if isinstance(x, (int, float)) else js(x)

def bake(f):
    cid = os.path.basename(f)[:-5]
    html = open(f).read()
    pre, tpl, post = re.match(r'([\s\S]*<template>)([\s\S]*)(</template>[\s\S]*)', html).groups()
    script = re.search(r'<script>([\s\S]*?)</script>', tpl).group(1)
    body_s, authored = stamp(tpl.replace(f'<script>{script}</script>', '\0SCRIPT\0'), cid)
    tmp = f'{TMP}/{cid}.html'
    open(tmp, 'w').write(pre + body_s.replace('\0SCRIPT\0', f'<script>{script}</script>') + post)
    json.dump(authored, open(f'{TMP}/{cid}.ids.json', 'w'))
    r = subprocess.run(['node', f'{HERE}/record.mjs', CHROME, GSAP, PUP, tmp, cid, str(DUR[cid]), f'{TMP}/{cid}.ids.json', f'{TMP}/{cid}.rec.json'], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[:500])
    R = json.load(open(f'{TMP}/{cid}.rec.json'))
    if R['bad']: raise SystemExit(f'{cid}: tidak bisa dibake: {R["bad"]}')
    used = {i for t in R['rec'] for i in t['ids']}
    # buang id stempel yang tidak dipakai tween
    body = re.sub(rf' id="({re.escape(cid)}-x\d+)"', lambda m: m.group(0) if m.group(1) in used else '', body_s)
    # aset -> klip sendiri
    D = DUR[cid]; lanes = []
    for a in sorted(R['assets'], key=lambda a: (a['win'][0] if a['win'][0] is not None else 1e9)):
        if a['win'][0] is None: continue
        s = max(0.0, round(a['win'][0] - 1 / 30, 2)); e = min(D, round(a['win'][1] + 2 / 30, 2))
        if e - s < .05: continue
        lane = next((i for i, end in enumerate(lanes) if end <= s), None)
        if lane is None: lanes.append(0); lane = len(lanes) - 1
        lanes[lane] = e
        body, n = re.subn(rf'(<[a-zA-Z][\w-]* id="{re.escape(a["id"])}")', rf'\1 data-start="{s:.2f}" data-duration="{e - s:.2f}" data-track-index="{20 + lane}"', body, count=1)
        assert n == 1, a
    # skrip setup (tanpa timeline) + skrip animasi literal
    setup = script.replace('gsap.timeline(', '__noTL(')
    setup = re.sub(rf'\s*window\.__timelines\["{re.escape(cid)}"\]=TL;', '', setup)
    setup = re.sub(r'\btl\b', '_rq', re.sub(r'\bTL\b', '_RQ', setup))
    setup = setup.replace('(function(){', "(function(){\n // setup tampilan (tepi sobek, dsb). Animasi ada di skrip berikutnya.\n const __noTL=()=>{const o={};['to','from','fromTo','set','add','call'].forEach(k=>o[k]=()=>o);return o};", 1)
    lines = []
    for t in R['rec']:
        for i in t['ids']:   # satu tween per elemen -> tiap aset bisa digeser sendiri
            args = [js('#' + i)] + [js(v) for v in t['vars']] + [num(t['pos'])]
            lines.append(f'  tl.{t["m"]}({", ".join(args)});')
    anim = (f'<script>\n{MARK} (jangan jalankan bake lagi di atas file ini; sumber: .vox/compositions_prebake)\n(function(){{\n  const tl = gsap.timeline({{ paused: true }});\n' + '\n'.join(lines) +
            f'\n  window.__timelines["{cid}"] = tl;\n}})();\n</script>')
    body = body.replace('\0SCRIPT\0', anim.replace('<script>\n', '<script>\n' + setup.strip() + '\n', 1))
    open(f'{OUT}/{cid}.html', 'w').write(pre + body + post)
    return cid, len(R['rec']), len(R['assets'])

# komposisi yang belum di-bake (baru dari beats.py) -> salin dulu ke prebake sebagai sumber
os.makedirs(SRC, exist_ok=True)
for f in glob.glob(f'{OUT}/*.html'):
    if MARK not in open(f).read(): shutil.copy(f, SRC)
names = [a for a in sys.argv[1:] if a.endswith('.html')] or sorted(os.path.basename(f) for f in glob.glob(f'{SRC}/*.html'))
for n in names: print(bake(f'{SRC}/{n}'))

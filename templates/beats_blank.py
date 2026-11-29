#!/usr/bin/env python3
"""beats.py — SATU file per video, isi dari NASKAH proyek ini + .vox/words.txt (jam kata master). Jalankan: python3 .vox/beats.py
Contoh lengkap yang lolos QA + audit: templates/beats_example_long.py (7 menit, split layout, UI, checklist, logo, musik)
dan templates/beats_example.py (B+Tree: diagram/board di B-roll). Keduanya HANYA teknik — jangan salin isinya.

Aturan cepat (detail: references/style.md, planning.md, api.md):
- SEG = TH(...) / BR(...) bergantian, menempel (t1 = t0 berikutnya), menutup 0..D. Waktu ABSOLUT master.
- Ganti TH<->BR hanya di jeda antar-kalimat (words.txt); robekan otomatis mulai 0.42 dtk sebelumnya.
- id elemen UNIK di seluruh video (prefiks per segmen: h1a, t3b, b2n3 ...).
- Elemen muncul TEPAT pada kata yang menyebutnya; tahan >= 0.5 dtk + 0.3 dtk/kata.
- TH: overlay HANYA di kolom aman di luar zona pemateri (.vox/zones.json dari scripts/zones.sh). Teks panjang -> 2 baris.
  Tidak boleh menutup wajah/badan, tidak boleh saling tindih (cek: scripts/bake/run_audit.sh).
- Simulasi/UI besar saat talent bicara -> SPLIT: SHIFT geser kamera -400, panel sp() + ui() di kanan (x >= X0).
- BR: konten x 180-1740, judul y >= 110 (label bab y 28-80), stiker tepi (mid) x < 190 / x > 1730.
- TANPA subtitle (preferensi pengguna). Framing dasar = footage asli 100%.
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/.claude/skills/vox-talkinghead-edit/scripts'))
from voxlib import *     # TH, BR, build, clip, st, ic, nd, edges, path, bx, bxw, SV
import voxlib
from voxextra import install, ui, sp, lower, add_shift, add_logo, add_bgm
from voxmotion import *  # GERAK: kt/plate/stk/stars/burst/nd2/slot/lines/digits + JS WORDS SLAPW ALIVE DROP SPIN GROW ROLL BUMP BURST
install()                # stiker tambahan + komponen UI/kartu/tabel + label bab bergeser kiri (ruang logo)
install_motion()         # stiker & helper gerak (references/motion.md) — teks kinetic, stiker hidup, magic move

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANNEL = ''             # nama channel — KOSONG secara default; isi hanya dari pengguna (kosong = tanpa bumper channel)
M = json.load(open(f'{P}/.vox/master.json'))
Z = json.load(open(f'{P}/.vox/zones.json')) if os.path.exists(f'{P}/.vox/zones.json') else {'face': [950, 420]}
VD = M['VD']
D = round(VD + 2.0, 2)   # tahan visual penutup ~2 dtk setelah suara habis
X0 = 1090                # kiri isi panel split (jendela lebar ±800)
def J(*a): return '\n'.join(a)

SEG, SHIFT = [], []
# ---------------------------------------------------------------- satu segmen TH boleh berisi beberapa clip berurutan:
# pola TH biasa (pelat kiri + stiker kanan) lalu pola SPLIT (simulasi aplikasi di panel kanan). Dua TH tidak boleh menempel.
SEG.append(TH(0, 16.0, [clip('h1', 0, 6.0, J(
    '<div id="h1a" class="dk s" style="left:110px;top:150px">Judul kecil</div>',
    '<div id="h1b" class="dk h" style="left:110px;top:250px;font-size:72px;line-height:1.1">Kata<br><span id="h1m" class="mk">kunci</span></div>',
    f'<div id="h1k" class="kw b" style="left:110px;top:470px;font-size:52px">{ic("brain",52)} Istilah</div>',
    st('h1s', 'q', 1480, 160, 180)), 10),
    clip('s1', 6.0, 16.0, J(
    sp('s1sp'),
    ui('s1w', X0, 112, 800, 520, 'Aplikasi', 'g',
       '<div id="s1q" class="mono" style="position:absolute;left:30px;top:30px">Tulis pertanyaan di sini…</div>'),
    '<div id="s1t" class="tag y" style="left:1130px;top:700px">keterangan singkat</div>'), 11)], r"""
 SLAP('#h1a',.2); SLAP('#h1b',1.0,-1); MARK('#h1m',1.6); POP('#h1k',2.4,-2); POP('#h1s',1.2,8); FLOAT('#h1s',1.9,5.2);
 PEEL(['#h1a','#h1b','#h1k','#h1s'],5.5);
 SLIDE('#s1sp',6.05,1000,.6); IN('#s1w',6.5,{y:40},{y:0},.5); TYPE('#s1q',7.2,1.4,26); TEAR('#s1t',9.0,-1.5);
"""))
SHIFT += [(6.0, -400, .7), (15.4, 0, .6)]      # kamera geser kiri selama split (logo & label bab otomatis disembunyikan)
# ---------------------------------------------------------------- pola BR (kartu bab / diagram)
SEG.append(BR(16.0, D, clip('b2', 16.0, D, J(
    '<div id="b2n" class="dk s ct" style="top:250px;font-size:46px">BAGIAN 1</div>',
    '<div id="b2t" class="kw b ct" style="top:370px;font-size:110px;padding:14px 56px 22px">Judul Bab</div>',
    st('b2i0', 'bulb', 170, 540, 170), st('b2i1', 'cards', 1590, 240, 170)), 3), r"""
 SLAP('#b2n',16.2,-1); SLAP('#b2t',16.6,-1.5); POP('#b2i0',17.0,-8); POP('#b2i1',17.2,7);
""", mid=[('b2m1', 'chat', 60, 170, 104, -6, 16.4, D)]))

# ---------------------------------------------------------------- framing: 100% asli; close-up HANYA bila naskah minta
REG = [(0, 1.0)]         # [(detik, skala)] mis. (12.3, 1.15) close-up, (20.1, 1.0) kembali wide
def reg(t): return [s for a, s in REG if a <= t + .01][-1]
ths = [round(s.t0, 2) for s in SEG if s.kind == 'th']
inbr = lambda t: any(s.t0 - .05 <= t <= s.t1 + .05 for s in SEG if s.kind == 'br')
PUNCH = [(t, reg(t), 0) for t in sorted(set(ths + [a for a, _ in REG])) if t in ths]                 # settle setelah robekan
PUNCH += [(round(a - .45, 2), s, 1.1) for a, s in REG if a > 0 and not inbr(a) and round(a, 2) not in ths]   # zoom halus, bukan loncat
for t, s in []:          # "zoom cepat" yang naskah minta: [(detik, 1.25)]
    PUNCH.append((t, s, .3))
PUNCH.sort()

# ---------------------------------------------------------------- SFX (nama file assets/sfx tanpa .mp3). Robekan otomatis.
SFX = []
def add(n, *ts):
    for k, t in enumerate(ts): SFX.append((n[k % len(n)] if isinstance(n, list) else n, t))
paper, felt, mc = ['paper-spread', 'paper-spread-2'], ['felt-pen', 'felt-pen-2'], ['mouse-click', 'mouse-click-2']
add(paper, .2, 1.0); add(felt, 1.6); add('pop', 1.2, 2.4)
add('whoosh-short', 6.05); add('typing', 7.2); add(paper, 9.0)
add('bass-drop', 16.2); add('pop', 17.0, 17.2)
TG = {k: v + 3.5 for k, v in voxlib.TGT.items()}; TG.update({"typing": -26, "notification": -25, "error": -22, "sparkle": -24})
TG.update(use_file_transition(P, SEG))   # transisi FILE pengguna (scripts/transition.sh); tanpa file -> robekan gambar voxlib

# ---------------------------------------------------------------- label bab: satu per bab/scene naskah (None = mati)
CHAPTERS = None   # {'labels': ['① ...', '② ...'], 'start': 16.0, 'active': [(16.0, 0), (60.0, 1)]}

build(P, SEG, D, VD, sfx=SFX, punch=PUNCH, chapters=CHAPTERS, face=f"{Z['face'][0]}px {Z['face'][1]}px", sfx_targets=TG, base=1.0)
if os.path.exists(f'{P}/assets/logo.png') or os.path.exists(f'{P}/assets/logo.jpg'):
    add_logo(P, D, 'assets/logo.png' if os.path.exists(f'{P}/assets/logo.png') else 'assets/logo.jpg')
BGM = None        # f"{P}/assets/bgm/<id>.wav" dari scripts/bgm.mjs
if BGM: add_bgm(P, BGM, D, end_t=None)      # end_t = awal end screen (musik naik sedikit)
add_shift(P, SHIFT)
add_file_transition(P, SEG)   # no-op tanpa .vox/transition.json
print('build selesai')

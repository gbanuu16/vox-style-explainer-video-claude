"""voxmotion — lapisan GERAK di atas voxlib + voxextra (dipakai semua proyek; isi layar tetap dari naskah proyek).

Lahir dari revisi pengguna "animasinya terlalu slop dan kaku" (2026-11-28). Pakai di beats.py:
    from voxextra import install, ...
    from voxmotion import *
    install(); install_motion()          # install_motion SETELAH install()

Python:
  kt(id, teks)            teks kinetic per kata: spasi = kata, '/' = baris baru, *kata* = stabilo (id+'m'),
                          _kata_ = putih (.w), {ic:kunci:lebar} = ikon. Kata ber-id id+'w0..'. Banyak kata satu stabilo:
                          *Nama&nbsp;Channel&nbsp;Kamu* (pakai &nbsp;, bukan spasi).
  plate(id, teks, x, y, cls='dk s', fs, lh)   pelat berisi kt(); x=None -> tengah (ct)
  stk(L, id, key, x, y, w, t_in, t_out, rot, how, amp, sw)  stiker + entri (POP/DROP/SPIN/GROW) + ALIVE otomatis;
                          JS-nya di-append ke list L -> gabungkan ke js segmen: J(js, *L)
  stars(prefix, [(x,y)...], w) + burst(prefix, n, t)   letupan bintang sesaat (BURST)
  nd2(id,x,y,v,d)         node dengan cincin ber-id (#id+'r') — RING('#idr',t)
  slot(id,x,y,d)          lingkaran putus-putus (posisi kosong)
  lines(id, {k:(a,b)})    garis lurus ber-id id+k (DRAW)
  digits(name, n)         counter angka berlapis 0..n -> ROLL('#name{k-1}','#name{k}',t)
JS (tersedia di semua segmen setelah install_motion()):
  WORDS(id,t)  SLAPW(id,t,rot)  ALIVE(el,t0,t1,rot,amp,sway)  DROP(el,t,rot)  SPIN(el,t,rot)  GROW(el,t)
  ROLL(a,b,t)  BUMP(el,t,s)  BURST([ids],t)
Transisi dari FILE pengguna (mis. kertas sobek ber-alpha .mov):
  scripts/transition.sh <proyek> <file.mov>  -> assets/transition.webm + assets/sfx/transition.mp3 + .vox/transition.json
  use_file_transition(P, SEG)   SEBELUM build(): ciutkan robekan gambar voxlib + ganti SFX robekan otomatis
  add_file_transition(P, SEG)   SESUDAH build()/add_logo/add_bgm/add_shift: sisipkan <video> transisi di tiap ganti TH<->BR
"""
import json, os, re
import voxlib
from voxlib import st, ic

K = 'stroke="#111" stroke-width="3"'
STICKERS = {
 'person': ('0 0 60 96', f'<circle cx="30" cy="20" r="15" fill="#F4D3B0" {K}/><path d="M8 92V62Q8 40 30 40Q52 40 52 62V92Z" fill="#7B4FD6" {K}/>'),
 'personb': ('0 0 60 96', f'<circle cx="30" cy="20" r="15" fill="#F4D3B0" {K}/><path d="M8 92V62Q8 40 30 40Q52 40 52 62V92Z" fill="#2B7FE0" {K}/>'),
 'persong': ('0 0 60 96', f'<circle cx="30" cy="20" r="15" fill="#F4D3B0" {K}/><path d="M8 92V62Q8 40 30 40Q52 40 52 62V92Z" fill="#2FA84F" {K}/>'),
 'personk': ('0 0 60 96', f'<circle cx="30" cy="20" r="15" fill="#F4D3B0" {K}/><path d="M8 92V62Q8 40 30 40Q52 40 52 62V92Z" fill="#E4372B" {K}/><path d="M30 54V78M18 66H42" stroke="#fff" stroke-width="6"/>'),
 'amb': ('0 0 110 70', f'<rect x="4" y="14" width="70" height="40" rx="6" fill="#fff" {K}/><path d="M74 26H92L104 40V54H74Z" fill="#fff" {K}/><path d="M34 22V46M22 34H46" stroke="#E4372B" stroke-width="8"/><rect x="30" y="5" width="14" height="9" fill="#2B7FE0" stroke="#111" stroke-width="2"/><circle cx="24" cy="56" r="9" fill="#1c1b17" {K}/><circle cx="86" cy="56" r="9" fill="#1c1b17" {K}/>'),
 'hosp': ('0 0 90 90', f'<rect x="10" y="22" width="70" height="64" fill="#F4F0E4" {K}/><rect x="28" y="4" width="34" height="34" rx="4" fill="#E4372B" {K}/><path d="M45 10V32M34 21H56" stroke="#fff" stroke-width="7"/><rect x="20" y="48" width="14" height="14" fill="#9fd0ff" stroke="#111" stroke-width="2"/><rect x="56" y="48" width="14" height="14" fill="#9fd0ff" stroke="#111" stroke-width="2"/><rect x="37" y="62" width="16" height="24" fill="#1c1b17" stroke="#111" stroke-width="2"/>'),
 'crown': ('0 0 100 70', '<path d="M8 60L4 16L30 36L50 6L70 36L96 16L92 60Z" fill="#F4C70F" stroke="#111" stroke-width="4" stroke-linejoin="round"/><rect x="8" y="56" width="84" height="10" fill="#F08A24" stroke="#111" stroke-width="3"/><circle cx="50" cy="36" r="6" fill="#E4372B" stroke="#111" stroke-width="2"/>'),
 'printer': ('0 0 100 90', f'<rect x="24" y="4" width="52" height="30" fill="#fff" {K}/><rect x="6" y="30" width="88" height="38" rx="8" fill="#6E6A62" {K}/><rect x="24" y="54" width="52" height="32" fill="#fff" {K}/><path d="M32 64H68M32 74H60" {K}/><circle cx="80" cy="42" r="4" fill="#3ED96B"/>'),
 'map': ('0 0 100 80', f'<path d="M4 12L34 4L66 14L96 6V68L66 76L34 66L4 74Z" fill="#F4F0E4" {K} stroke-linejoin="round"/><path d="M34 4V66M66 14V76" stroke="#111" stroke-width="2"/><path d="M16 56Q30 30 50 40T84 20" fill="none" stroke="#E4372B" stroke-width="5" stroke-dasharray="6 5"/><circle cx="84" cy="20" r="7" fill="#2FA84F" {K}/>'),
 'gear': ('0 0 90 90', '<circle cx="45" cy="45" r="36" fill="none" stroke="#111" stroke-width="15" stroke-dasharray="11 11.6"/><circle cx="45" cy="45" r="30" fill="#2B7FE0" stroke="#111" stroke-width="4"/><circle cx="45" cy="45" r="11" fill="#F4F0E4" stroke="#111" stroke-width="4"/>'),
 'up': ('0 0 60 70', '<path d="M30 4L56 34H40V66H20V34H4Z" fill="#F4C70F" stroke="#111" stroke-width="4" stroke-linejoin="round"/>'),
 'dn': ('0 0 60 70', '<path d="M30 66L56 36H40V4H20V36H4Z" fill="#F4C70F" stroke="#111" stroke-width="4" stroke-linejoin="round"/>'),
 'hand': ('0 0 70 80', f'<path d="M14 44V22Q14 16 20 16Q26 16 26 22V38V12Q26 6 32 6Q38 6 38 12V36V14Q38 8 44 8Q50 8 50 14V38V24Q50 18 56 18Q62 18 62 24V52Q62 76 38 76Q22 76 14 62L4 44Q2 38 8 36Q12 36 14 44Z" fill="#F4D3B0" {K} stroke-linejoin="round"/>'),
 'eyes': ('0 0 100 56', f'<ellipse cx="27" cy="28" rx="22" ry="25" fill="#fff" {K}/><ellipse cx="73" cy="28" rx="22" ry="25" fill="#fff" {K}/><circle cx="34" cy="32" r="9" fill="#111"/><circle cx="80" cy="32" r="9" fill="#111"/>'),
 'fifo': ('0 0 120 60', f'<rect x="4" y="16" width="26" height="28" rx="4" fill="#7B4FD6" {K}/><rect x="34" y="16" width="26" height="28" rx="4" fill="#7B4FD6" {K}/><rect x="64" y="16" width="26" height="28" rx="4" fill="#7B4FD6" {K}/><path d="M96 30H116M108 22L116 30L108 38" fill="none" stroke="#F4C70F" stroke-width="5" stroke-linecap="round"/>'),
 'star': ('0 0 60 60', '<path d="M30 3L37 22L57 23L41 36L47 56L30 44L13 56L19 36L3 23L23 22Z" fill="#F4C70F" stroke="#111" stroke-width="3.5" stroke-linejoin="round"/>'),
 'heart': ('0 0 70 62', '<path d="M35 58C10 40 4 28 4 18Q4 4 18 4Q30 4 35 16Q40 4 52 4Q66 4 66 18C66 28 60 40 35 58Z" fill="#E4372B" stroke="#111" stroke-width="3.5"/>'),
}

CSS = r"""
.kwd{display:inline-block;transform-origin:50% 80%}
.slot{position:absolute;border-radius:50%;border:6px dashed rgba(241,237,224,.5)}
.cell{position:absolute;border:4px dashed rgba(241,237,224,.45);border-radius:10px}
.tile{position:absolute}
.idx{position:absolute;font:700 28px 'JetBrains Mono',monospace;letter-spacing:0;color:#BDB9AD;text-align:center}
.dg{display:inline-block;position:relative;width:.75em;height:1.3em;vertical-align:top}
.dg b{position:absolute;left:0;top:0;opacity:0;font-weight:700;color:#F4C70F}
.dg b:first-child{opacity:1}
.ringb{position:absolute;border:8px solid #fff;border-radius:16px;box-shadow:0 0 0 3px #111,inset 0 0 0 3px #111;opacity:0}
.hlbox{position:absolute;border:9px solid #F4C70F;border-radius:22px;box-shadow:0 0 0 4px #111,inset 0 0 0 3px #111;opacity:0}
.pill{display:inline-flex;align-items:center;gap:10px;background:#1c1b17;color:#4DA3FF;font:700 34px 'JetBrains Mono',monospace;letter-spacing:0;padding:4px 18px;border-radius:12px;border:3px solid #111}
.pill i{width:24px;height:24px;border-radius:50%;background:#2B7FE0;border:4px solid #fff;box-shadow:0 0 0 3px #111}
.pill.g{color:#3ED96B}.pill.g i{background:#2FA84F}.pill.y{color:#F4C70F}.pill.y i{background:#F4C70F}.pill.r{color:#FF5A4D}.pill.r i{background:#E4372B}
.rung{position:absolute;height:20px;background:#7B4FD6;border:3px solid #111;border-radius:6px;box-shadow:inset 3px 3px 0 rgba(255,255,255,.18)}
.board{position:absolute;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.35)) drop-shadow(10px 18px 22px rgba(0,0,0,.25))}
.board::before{content:"";position:absolute;inset:0;background:var(--tex) 0 0/440px,#1f1e1a;clip-path:var(--c1)}
.board::after{content:"";position:absolute;inset:-10px;z-index:-1;background:var(--tex) 0 0/440px,#F1EDE0;clip-path:var(--c2)}
.tbl.tblx{font-size:38px;table-layout:fixed}.tbl.tblx th{font-size:38px;padding:16px 22px;white-space:nowrap}.tbl.tblx td{padding:16px 22px;height:100px}
.tbl.tblx td:last-child{white-space:nowrap}.tbl.tblx .pill{font-size:38px}
"""

JS = r"""
 const WORDS=(id,t,st=.055)=>$$('#'+id+' .kwd').forEach((e,i)=>IN(e,t+i*st,{y:34,rotation:7,scale:.55},{y:0,rotation:0,scale:1},.55,'back.out(2.2)'));
 const SLAPW=(id,t,rot=-1.5)=>{SLAP('#'+id,t,rot);WORDS(id,t+.1)};
 const ALIVE=(el,t0,t1,rot=0,amp=7,sw=3)=>{const d=t1-t0;if(d<1.4)return;const per=2.4+((t0*13)%7)/10;const n=Math.max(0,Math.floor(d/per)-1);
  tl.fromTo(el,{y:0},{y:-amp,duration:per/2,ease:'sine.inOut',yoyo:true,repeat:2*n+1},t0);
  const p2=per*.62,m=Math.max(0,Math.floor(d/p2)-1);if(sw)tl.fromTo(el,{rotation:rot},{rotation:rot+sw,duration:p2,ease:'sine.inOut',yoyo:true,repeat:m},t0+.05)};
 const DROP=(el,t,rot=0)=>IN(el,t,{y:-150,scale:.9,rotation:rot-12},{y:0,scale:1,rotation:rot,duration:.8,ease:'bounce.out'});
 const SPIN=(el,t,rot=0)=>IN(el,t,{scale:.2,rotation:rot-220},{scale:1,rotation:rot,duration:.8,ease:'back.out(1.6)'});
 const GROW=(el,t)=>IN(el,t,{scaleY:0,scaleX:.5,transformOrigin:'50% 100%'},{scaleY:1,scaleX:1,duration:.75,ease:'back.out(1.8)'});
 const ROLL=(a,b,t)=>{tl.to(a,{y:-26,opacity:0,duration:.2,ease:'power2.in'},t);tl.fromTo(b,{y:30,opacity:0},{y:0,opacity:1,duration:.32,ease:'back.out(2.4)'},t+.08)};
 const BUMP=(el,t,s=1.15)=>tl.fromTo(el,{scale:1},{scale:s,duration:.16,ease:'power2.out',yoyo:true,repeat:1},t);
 const BURST=(ids,t)=>ids.forEach((e,i)=>{IN(e,t+i*.05,{scale:0,rotation:-90},{scale:1,rotation:20*i,duration:.45,ease:'back.out(3)'});tl.to(e,{scale:0,opacity:0,y:-30,duration:.35,ease:'power2.in'},t+1.0+i*.05)});
"""

def install_motion(extra_stickers=None):
    """Panggil SETELAH voxextra.install(): stiker tambahan + CSS + helper JS gerak."""
    voxlib.SV.update(STICKERS)
    if extra_stickers: voxlib.SV.update(extra_stickers)
    if CSS not in voxlib.CSS0: voxlib.CSS0 += CSS
    if JS not in voxlib.JS_HEAD: voxlib.JS_HEAD += JS

def J(*a): return '\n'.join(a)

def kt(id_, text):
    out, i = [], 0
    for li, line in enumerate(text.split('/')):
        if li: out.append('<br>')
        ws = []
        for w in line.split():
            m = re.match(r'^\{ic:(\w+):(\d+)\}$', w)
            if m: inner = ic(m.group(1), int(m.group(2)))
            elif (m := re.match(r'^\*(.+?)\*(.*)$', w)): inner = f'<span id="{id_}m" class="mk">{m.group(1)}</span>{m.group(2)}'
            elif (m := re.match(r'^_(.+?)_(.*)$', w)): inner = f'<span class="w">{m.group(1)}</span>{m.group(2)}'
            else: inner = w
            ws.append(f'<span id="{id_}w{i}" class="kwd">{inner}</span>'); i += 1
        out.append(' '.join(ws))
    return ''.join(out)

def plate(id_, text, x=None, y=0, cls='dk s', fs=None, lh=None):
    s = (f'left:{x}px;' if x is not None else '') + f'top:{y}px' + (f';font-size:{fs}px' if fs else '') + (f';line-height:{lh}' if lh else '')
    return f'<div id="{id_}" class="{cls}{"" if x is not None else " ct"}" style="{s}">{kt(id_, text)}</div>'

def stk(L, id_, key, x, y, w, t, out, rot=0, how='POP', amp=7, sw=3):
    """Stiker + entri + gerak hidup sampai t_out (keluar tetap lewat PEEL segmen / PEEL manual)."""
    L.append(f"{how}('#{id_}',{t},{rot});" if how != 'GROW' else f"GROW('#{id_}',{t});")
    if out - t > 2.4: L.append(f"ALIVE('#{id_}',{round(t + .85, 2)},{round(out - .1, 2)},{rot},{amp},{sw});")
    return st(id_, key, x, y, w)

def stars(p, pts, w=46): return [st(f'{p}{i}', 'star', x, y, w) for i, (x, y) in enumerate(pts)]
def burst(p, n, t): return "BURST([" + ','.join(f"'#{p}{i}'" for i in range(n)) + f"],{t});"

def nd2(id_, x, y, v, d=100, fs=None):
    fs = fs or int(d * .52)
    return f'<div id="{id_}" class="nd" style="left:{x-d/2:.0f}px;top:{y-d/2:.0f}px;width:{d}px;height:{d}px;font-size:{fs}px"><u id="{id_}r" class="rg"></u><b>{v}</b></div>'
def slot(id_, x, y, d=100):
    return f'<div id="{id_}" class="slot" style="left:{x-d/2:.0f}px;top:{y-d/2:.0f}px;width:{d}px;height:{d}px"></div>'
def lines(id_, pairs, color="#8A877F", w=7):
    p = ''.join(f'<path id="{id_}{k}" pathLength="1" stroke="{color}" stroke-width="{w}" d="M{a[0]} {a[1]}L{b[0]} {b[1]}"/>' for k, (a, b) in pairs.items())
    return f'<svg class="dr" viewBox="0 0 1920 1080">{p}</svg>'
def digits(name, n):
    return f'<span id="{name}w" class="dg">' + ''.join(f'<b id="{name}{k}">{k}</b>' for k in range(n + 1)) + '</span>'

# ---------------------------------------------------------------- transisi dari file pengguna
def _tcfg(P):
    f = f'{P}/.vox/transition.json'
    return json.load(open(f)) if os.path.exists(f) else None

def switches(SEG): return [round(s.t0, 2) for s in sorted(SEG, key=lambda s: s.t0)[1:]]

def use_file_transition(P, SEG, sfx_target=-15):
    """Sebelum build(): robekan gambar voxlib diciutkan (tersembunyi di balik kertas file) dan SFX robekan
    otomatis diganti suara file transisi. Mengembalikan dict target SFX tambahan untuk build(sfx_targets=...)."""
    c = _tcfg(P)
    if not c: return {}
    voxlib.TEAR_LEAD, voxlib.TEAR_DUR = .07, .14
    SW = switches(SEG); mid = c['mid']; mix0 = voxlib.mix_sfx
    def mix(P_, cues, D_, targets=None):
        sw = set(SW)
        keep = [(n, t) for n, t in cues if not ((n == 'tear' and round(t + .47, 2) in sw) or (n == 'whoosh-short' and round(t + .44, 2) in sw))]
        if c.get('audio'): keep += [('transition', round(t - mid, 2)) for t in SW]
        return mix0(P_, keep, D_, targets)
    voxlib.mix_sfx = mix
    return {'transition': sfx_target}

def add_file_transition(P, SEG):
    """Sesudah build()/add_logo/add_bgm/add_shift: <video> transisi alpha, titik kertas penuh tepat di tiap ganti segmen."""
    c = _tcfg(P)
    if not c: return 0
    f = f'{P}/index.html'; s = open(f).read()
    s = re.sub(r'      <video id="trn\d+"[^\n]*\n', '', s)
    SW = switches(SEG)
    vids = ''.join(f'      <video id="trn{k}" class="clip" src="assets/transition.webm" data-start="{max(0, t - c["mid"]):.2f}" data-duration="{c["dur"]}" data-track-index="{6 + k % 2}" '
                   'muted playsinline style="position:absolute;left:0;top:0;width:1920px;height:1080px;z-index:9;pointer-events:none"></video>\n'
                   for k, t in enumerate(SW))
    s = s.replace('    </div>\n    <script>', vids + '    </div>\n    <script>', 1)
    open(f, 'w').write(s)
    return len(SW)

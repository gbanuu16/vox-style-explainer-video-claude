"""voxextra — lapisan di atas voxlib (dipakai semua proyek): komponen UI fiktif (jendela app, balon chat, panel split,
checklist, kartu merah bernomor, tabel, lower-third, thumbnail, logo bulat, angka besar), helper JS (TYPE ketik, UP, SLIDE,
STAMP), layout split (kamera geser kiri + panel kertas kanan; logo & label bab disembunyikan), watermark logo,
musik latar lo-fi yang di-duck, dan subtitle (MATI secara default — pengguna tidak mau subtitle).
Pakai di beats.py:  from voxextra import *  ;  install()  sebelum membuat elemen."""
import re, json
import voxlib

EXTRA_CSS = r"""
.ui{position:absolute;background:#fff;border:5px solid #111;border-radius:22px;box-shadow:8px 10px 0 rgba(17,17,17,.55);overflow:hidden;font:600 32px/1.3 'Hira',Poppins,sans-serif;letter-spacing:-1px;color:#111}
.ui .bar{height:64px;background:#F1EDE0;border-bottom:4px solid #111;display:flex;align-items:center;gap:10px;padding:0 22px;font:700 28px 'JetBrains Mono',monospace;letter-spacing:0;white-space:nowrap}
.ui .bar i{width:18px;height:18px;border-radius:50%;border:3px solid #111;background:#E4372B;flex:none}
.ui .bar i+i{background:#F4C70F}.ui .bar i+i+i{background:#3ED96B;margin-right:12px}
.ui.g .bar{background:#2FA84F;color:#fff}.ui.o .bar{background:#F08A24;color:#111}.ui.b .bar{background:#2B7FE0;color:#fff}.ui.k .bar{background:#1c1b17;color:#F4F0E4}
.ui .bd{position:absolute;left:0;right:0;top:64px;bottom:0}
.bub{position:absolute;padding:14px 24px;border:4px solid #111;border-radius:24px;font:600 30px/1.32 'Hira',Poppins,sans-serif;letter-spacing:-1px;color:#111;box-shadow:4px 5px 0 rgba(17,17,17,.35)}
.bub.u{background:#D6F2DC;border-bottom-right-radius:6px}.bub.a{background:#fff;border-bottom-left-radius:6px}
.bub.w{background:#fff;border-bottom-left-radius:6px}
.bub small{display:block;font:700 24px 'JetBrains Mono',monospace;letter-spacing:0;color:#6E6A62;margin-bottom:4px}
.mono{font:600 25px/1.5 'JetBrains Mono',monospace;letter-spacing:0;white-space:pre;color:#111}
.mono .h{color:#2FA84F;font-weight:800}.mono .d{color:#6E6A62}
.sp{position:absolute;left:1055px;top:-20px;width:905px;height:1120px;clip-path:var(--cs);filter:drop-shadow(-14px 0 18px rgba(0,0,0,.35))}
.sp>div{position:absolute;inset:0;clip-path:var(--cs);background:var(--tex) 0 0/440px,linear-gradient(rgba(17,17,17,.07) 2px,transparent 2px) 0 0/40px 40px,linear-gradient(90deg,rgba(17,17,17,.07) 2px,transparent 2px) 0 0/40px 40px,#EFEDE7}
.sp>u{position:absolute;left:0;top:0;bottom:0;width:26px;background:var(--tex) 0 0/440px,#F4C70F;clip-path:var(--cs)}
.kw{position:absolute;font:800 64px 'Hira',Poppins,sans-serif;letter-spacing:-2px;color:#fff;padding:8px 34px 12px;border:5px solid #111;border-radius:18px;box-shadow:6px 8px 0 rgba(17,17,17,.55);white-space:nowrap;display:flex;align-items:center;gap:16px;text-shadow:2px 3px 0 rgba(0,0,0,.25)}
.kw.b{background:#2B7FE0}.kw.g{background:#2FA84F}.kw.o{background:#F08A24;color:#111;text-shadow:none}.kw.y{background:#F4C70F;color:#111;text-shadow:none}.kw.r{background:#E4372B}.kw.w{background:#fff;color:#111;text-shadow:none}
.kw .ic{margin-left:0}
.ck{position:absolute;display:flex;align-items:center;gap:18px;background:#fff;border:4px solid #111;border-radius:14px;padding:6px 26px 6px 10px;font:600 36px 'Hira',Poppins,sans-serif;letter-spacing:-1px;box-shadow:5px 6px 0 rgba(17,17,17,.5);white-space:nowrap}
.ck .ic{margin-left:0}
.rc{position:absolute;display:flex;align-items:center;gap:24px;background:#fff;border:5px solid #111;border-radius:18px;padding:14px 34px 14px 0;box-shadow:6px 8px 0 rgba(17,17,17,.55);font:600 38px/1.2 'Hira',Poppins,sans-serif;letter-spacing:-1px;white-space:nowrap;overflow:hidden}
.rc b.n{display:grid;place-items:center;align-self:stretch;width:110px;margin:-14px 0;background:#E4372B;color:#fff;font:800 76px 'JetBrains Mono',monospace;letter-spacing:0;border-right:5px solid #111}
.rc .ic{margin-left:0}
.tbl{position:absolute;border-collapse:collapse;background:#fff;font:600 23px 'Hira',Poppins,sans-serif;letter-spacing:-.5px;box-shadow:6px 8px 0 rgba(17,17,17,.5);outline:5px solid #111}
.tbl th{background:#F08A24;color:#111;font-weight:800;padding:8px 10px;border:3px solid #111;text-align:left}
.tbl td{padding:8px 10px;border:3px solid #111;white-space:nowrap}
.tbl td:last-child{white-space:normal;min-width:150px}
.tbl td.m{font:700 22px 'JetBrains Mono',monospace;letter-spacing:0}
.lt{position:absolute;left:96px;top:846px;display:flex;align-items:center;gap:0;filter:drop-shadow(4px 6px 4px rgba(0,0,0,.35))}
.lt b{font:800 34px 'JetBrains Mono',monospace;letter-spacing:0;background:#F4C70F;color:#111;padding:10px 20px;border:4px solid #111;border-radius:12px 0 0 12px}
.lt span{font:600 36px 'Hira',Poppins,sans-serif;letter-spacing:-1px;background:#1c1b17;color:#F4F0E4;padding:10px 26px 12px;border:4px solid #111;border-left:0;border-radius:0 12px 12px 0}
.thumb{position:absolute;border:4px solid #111;border-radius:12px;overflow:hidden;background:#F4F0E4;box-shadow:4px 5px 0 rgba(17,17,17,.4)}
.thumb .pl{position:absolute;left:50%;top:50%;width:0;height:0;margin:-16px 0 0 -10px;border-left:28px solid #fff;border-top:16px solid transparent;border-bottom:16px solid transparent;filter:drop-shadow(0 0 2px #111)}
.lgo{position:absolute;border-radius:50%;border:6px solid #fff;box-shadow:0 0 0 4px #111,8px 10px 0 rgba(17,17,17,.45);object-fit:cover}
.big{position:absolute;font:800 260px/1 'Hira',Poppins,sans-serif;color:#F4C70F;-webkit-text-stroke:8px #111;paint-order:stroke;text-shadow:10px 12px 0 rgba(17,17,17,.5)}
"""

EXTRA_JS = r"""
 const TYPE=(el,t,d,n=30)=>{tl.fromTo(el,{opacity:1,clipPath:'inset(-10px 100% -10px -10px)'},{clipPath:'inset(-10px -10px -10px -10px)',duration:d,ease:'steps('+n+')'},t)};
 const UP=(el,t,d=.45)=>IN(el,t,{y:26,scale:.96},{y:0,scale:1},d,'back.out(1.8)');
 const SLIDE=(el,t,dx=900,d=.6)=>IN(el,t,{x:dx},{x:0},d,'expo.out');
 const STAMP=(el,t,rot=-12)=>IN(el,t,{scale:2.6,rotation:rot-10},{scale:1,rotation:rot,duration:.35,ease:'power4.in'},.35);
"""

def install(new_stickers=None):
    from stickers_more import NEW
    voxlib.SV.update(NEW)
    if new_stickers: voxlib.SV.update(new_stickers)
    voxlib.CH_CSS = voxlib.CH_CSS.replace('right:40px;top:28px', 'right:128px;top:30px')
    if EXTRA_CSS not in voxlib.CSS0:
        voxlib.CSS0 += EXTRA_CSS
    if EXTRA_JS not in voxlib.JS_HEAD:
        # split panel jagged left edge
        voxlib.JS_HEAD += EXTRA_JS + r"""
 $$('.sp').forEach(e=>{const P=[];for(let i=0;i<=40;i++){P.push([(2+rnd()*3.2+(rnd()>.9?2:0)).toFixed(2)+'%',(i*2.5).toFixed(1)+'%'])}
  e.style.setProperty('--cs','polygon('+['100% 0','100% 100%'].concat(P.reverse().map(p=>p.join(' '))).join(',')+')')});
"""

# ---------------------------------------------------------------- Python helpers
def ui(id_, x, y, w, h, title, cls='', body=''):
    return (f'<div id="{id_}" class="ui {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="bar"><i></i><i></i><i></i>{title}</div><div class="bd">{body}</div></div>')

def lower(id_, num, text):
    return f'<div id="{id_}" class="lt"><b>{num}</b><span>{text}</span></div>'

def sp(id_):
    return f'<div id="{id_}" class="sp"><div></div><u></u></div>'

# ---------------------------------------------------------------- camera shift (pemateri geser ke kiri saat simulasi)
def add_shift(P, shifts):
    """shifts: [(t, x_px, dur)] — x geser #th-cam (0 = tengah). Disisipkan ke index.html setelah build()."""
    f = f'{P}/index.html'; s = open(f).read()
    lines = ''.join(f'      tl.to("#th-cam", {{ x: {x}, duration: {d}, ease: "expo.inOut" }}, {t});\n' if d else
                    f'      tl.set("#th-cam", {{ x: {x} }}, {t});\n' for t, x, d in shifts)
    # selama layar terbagi: subtitle pindah ke bawah pemateri (kiri), logo & label bab disembunyikan agar tidak menimpa panel
    on = None
    for t, x, d in shifts:
        if x and on is None: on = (t, d)
        elif not x and on is not None:
            t0, d0 = on; on = None
            hide = [x for x in ('#wm-logo', '#chapters') if f'id="{x[1:]}"' in s]   # hanya yang ada (logo/label bab opsional)
            if hide: lines += f'      tl.to({json.dumps(hide)}, {{ opacity: 0, duration: 0.3 }}, {t0});\n'
            if 'id="subs-host"' in s:
                lines += (f'      tl.set("#subs-host", {{ "--sl": "30px", "--sr": "890px", "--mw": "1000px", "--ws": "normal" }}, {round(t0 + d0 * .5, 2)});\n'
                          f'      tl.set("#subs-host", {{ "--sl": "0px", "--sr": "0px", "--mw": "1560px", "--ws": "nowrap" }}, {round(t + d * .5, 2)});\n')
            if '#wm-logo' in hide: lines += f'      tl.to("#wm-logo", {{ opacity: 0.82, duration: 0.3 }}, {round(t + d, 2)});\n'
            if '#chapters' in hide: lines += f'      tl.to("#chapters", {{ opacity: 1, duration: 0.3 }}, {round(t + d, 2)});\n'
    s = s.replace('      window.__timelines["main"] = tl;', lines + '      window.__timelines["main"] = tl;')
    open(f, 'w').write(s)

# ---------------------------------------------------------------- burned-in subtitles (satu komposisi ringan)
KW = []   # [(regex, kelas warna kb/kg/ko)] kata kunci berwarna di subtitle (hanya bila pengguna MINTA subtitle)

def subtitles(P, lines, D, kw=None):
    """HANYA bila pengguna meminta subtitle (default: tidak). lines: [(t0, t1, text)];
    kw: [(regex, kelas)] kata kunci berwarna, kelas kb (biru) / kg (hijau) / ko (oranye)."""
    kw = KW if kw is None else kw
    def color(t):
        t = t.replace('&', '&amp;').replace('<', '&lt;')
        for i, (rx, cls) in enumerate(kw):
            t = re.sub(rx, lambda m, i=i: f'\x00{i}\x00{m.group(0)}\x00', t, flags=re.I)
        return re.sub('\x00(\\d+)\x00(.*?)\x00', lambda m: f'<b class="{kw[int(m.group(1))][1]}">{m.group(2)}</b>', t)
    css = (voxlib.CSS0 + r"""
#subs .ln{position:absolute;left:var(--sl,0px);right:var(--sr,0px);bottom:38px;margin:0 auto;width:fit-content;max-width:var(--mw,1560px);padding:6px 26px 10px;background:rgba(17,17,17,.80);color:#fff;border-radius:12px;font:600 40px/1.3 'Hira',Poppins,sans-serif;letter-spacing:-1px;text-align:center;opacity:0;white-space:var(--ws,nowrap)}
#subs .ln b{font-weight:800}#subs .kb{color:#73B8FF}#subs .kg{color:#5FE283}#subs .ko{color:#FFAA55}
""")
    body = '<div id="subs">' + ''.join(f'<div id="sb{i}" class="ln">{color(x)}</div>' for i, (a, b, x) in enumerate(lines)) + '</div>'
    js = voxlib.JS_HEAD.replace('__CID__', 'subs').replace('__SEED__', '5').replace('__T0__', '0')
    js += ''.join(f" tl.set('#sb{i}',{{opacity:1}},{a:.2f}); tl.set('#sb{i}',{{opacity:0}},{b:.2f});\n" for i, (a, b, x) in enumerate(lines))
    open(f'{P}/compositions/subs.html', 'w').write(voxlib._comp('subs', css, body, js))
    f = f'{P}/index.html'; s = open(f).read()
    host = (f'      <div id="subs-host" data-composition-id="subs" data-composition-src="compositions/subs.html" data-start="0" '
            f'data-duration="{D}" data-track-index="4" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:6"></div>\n')
    s = s.replace('    </div>\n    <script>', host + '    </div>\n    <script>', 1)
    open(f, 'w').write(s)

NOCAP = {'AI'}   # kata berhuruf besar yang BUKAN awal kalimat (nama/akronim) — tambah per proyek
def sub_lines(words, maxw=8, maxc=46, gap=.45):
    """Kelompokkan kata master jadi baris subtitle (<= maxw kata / maxc huruf, pecah di tanda baca/jeda)."""
    out, cur = [], []
    def flush():
        if cur:
            out.append([cur[0]['s'], cur[-1]['e'], ' '.join(w['w'] for w in cur)])
    for i, w in enumerate(words):
        if cur and (w['s'] - cur[-1]['e'] > gap or len(cur) >= maxw or len(' '.join(x['w'] for x in cur)) + len(w['w']) > maxc):
            flush(); cur = []
        cur.append(w)
        if cur and len(cur) >= 2 and i + 1 < len(words) and words[i + 1]['w'][:1].isupper() and words[i + 1]['w'] not in NOCAP:
            flush(); cur = []; continue
        if w['w'][-1:] in '.?!,' and len(cur) >= 3:
            flush(); cur = []
    flush()
    for i in range(len(out)):   # tahan sampai baris berikut (maks +0.6 dtk), min 0.8 dtk
        nxt = out[i + 1][0] if i + 1 < len(out) else out[i][1] + .6
        out[i][1] = min(max(out[i][1] + .25, out[i][0] + .8), nxt - .02)
    return [tuple(x) for x in out]

# ---------------------------------------------------------------- watermark logo kanan atas
def add_logo(P, D, src='assets/logo.jpg'):
    f = f'{P}/index.html'; s = open(f).read()
    el = (f'      <img id="wm-logo" class="clip" src="{src}" data-start="0" data-duration="{D}" data-track-index="5" '
          'style="position:absolute;right:36px;top:22px;width:74px;height:74px;border-radius:50%;opacity:.82;z-index:7;'
          'box-shadow:0 0 0 3px rgba(255,255,255,.85),0 3px 8px rgba(0,0,0,.35)" />\n')
    s = s.replace('    </div>\n    <script>', el + '    </div>\n    <script>', 1)
    open(f, 'w').write(s)

# ---------------------------------------------------------------- musik latar lo-fi (loop crossfade, duck di bawah suara)
def add_bgm(P, src, D, end_t=None, bed=-25, xf=3.0):
    import subprocess
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    n = 1
    while n * dur - (n - 1) * xf < D + 1: n += 1
    inp = sum([['-i', src] for _ in range(n)], [])
    fc, last = [], '[0:a]'
    for i in range(1, n):
        fc.append(f'{last}[{i}:a]acrossfade=d={xf}:c1=tri:c2=tri[x{i}]'); last = f'[x{i}]'
    up = f",volume='if(gte(t,{end_t}),1.7,1)':eval=frame" if end_t else ''
    fc.append(f'{last}atrim=0:{D},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I={bed}:TP=-6:LRA=7,afade=t=in:d=1.5,afade=t=out:st={D - 2.5}:d=2.5{up}[m]')
    fcs = ';'.join(fc)
    V = f'{P}/.vox'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fcs, '-map', '[m]', '-ar', '48000', f'{V}/bgm-raw.wav'], check=True, timeout=600)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{V}/bgm-raw.wav', '-i', f'{V}/voice48.wav', '-filter_complex',
                    f'[1:a]apad=whole_dur={D}[vk];[0:a][vk]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=500,alimiter=limit=0.25:level=disabled[o]',
                    '-map', '[o]', '-ar', '48000', '-ac', '2', f'{P}/assets/bgm-mix.wav'], check=True, timeout=600)
    f = f'{P}/index.html'; s = open(f).read()
    el = f'      <audio id="bgm" src="assets/bgm-mix.wav" data-start="0" data-duration="{D}" data-track-index="8" data-volume="1"></audio>\n'
    s = s.replace('    </div>\n    <script>', el + '    </div>\n    <script>', 1)
    open(f, 'w').write(s)

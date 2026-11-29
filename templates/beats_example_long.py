#!/usr/bin/env python3
"""CONTOH LENGKAP (lolos QA + audit tata letak, 7 menit, 12 klip, 24 segmen) — video explainer "AI Itu Apa Sih?" (2026-11-27).
HANYA CONTOH TEKNIK: isi, teks, warna dan waktu milik video itu — jangan disalin ke video lain.
Memperlihatkan: framing 100% + close-up halus (REG), split layout (SHIFT + sp + ui), kartu bab, checklist, kartu merah,
tabel, TYPE, logo, musik lo-fi, label bab, SFX. Tanpa subtitle.
Semua waktu = detik master assets/th.mp4 (.vox/words.txt). Jalankan: python3 .vox/beats.py
Klip "Segmen N.2" = lanjutan Segmen N (satu bab). Warna konsep: AI biru, Chatbot hijau, AI Agent oranye.
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/.claude/skills/vox-talkinghead-edit/scripts'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voxlib import *          # TH, BR, build, clip, st, ic, path, SV
import voxlib
from voxextra import install, ui, sp, lower, add_shift, add_logo, add_bgm
install()          # + stiker tambahan (stickers_more) + CSS/JS komponen + label bab digeser kiri untuk logo
SV['spin'] = ('0 0 40 40', '<circle cx="20" cy="20" r="15" fill="none" stroke="#D9D6CE" stroke-width="6"/><path d="M20 5A15 15 0 0 1 35 20" stroke="#F08A24" stroke-width="6" fill="none" stroke-linecap="round"/>')

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANNEL = ''   # nama channel — KOSONG secara default; isi hanya bila pengguna memberikannya untuk proyek ini
VD = 425.40
D = 427.40

def ici(id_, k, w=44):
    vb, body = SV[k]
    return f'<svg id="{id_}" class="ic" style="width:{w}px" viewBox="{vb}">{body}</svg>'
def J(*a): return '\n'.join(a)

def chapter_card(p, num, title, color, sub, icons, fs=118):
    """Kartu bab besar (BR): nomor, judul berwarna konsep, sub-judul, 3 stiker."""
    h = [f'<div id="{p}n" class="dk s ct" style="top:250px;font-size:46px">BAGIAN {num}</div>',
         f'<div id="{p}t" class="kw {color} ct" style="top:370px;font-size:{fs}px;padding:14px 56px 22px">{title}</div>',
         f'<div id="{p}s" class="dk s ct" style="top:600px;font-size:46px">{sub}</div>']
    xs = [(170, 540, -8), (1590, 240, 7), (1570, 620, -5)]
    h += [st(f'{p}i{i}', k, x, y, 170) for i, (k, (x, y, r)) in enumerate(zip(icons, xs))]
    return h

SEG = []
SHIFT = []   # (t, x, dur) geser kamera saat simulasi

# ======================================================================= HOOK  0 - 38.70 (TH)
SEG.append(TH(0, 38.70, clip('h1', 0, 38.70, J(
    # kata kunci berwarna (kolom kiri)
    f'<div id="h1ai" class="kw b" style="left:110px;top:120px">{ic("brain",64)} AI</div>',
    f'<div id="h1cb" class="kw g" style="left:110px;top:295px">{ic("chat",64)} Chatbot</div>',
    f'<div id="h1ag" class="kw o" style="left:110px;top:470px">{ic("robot",64)} AI Agent</div>',
    # potongan cepat kanan: obrolan kantor, berita, grup keluarga
    f'<div id="h1of" class="bub w" style="left:1330px;top:170px;width:520px"><small>{ic("office",30)} Grup Kantor</small>Rapat jam 2 ya, sekalian bahas soal AI.</div>',
    f'<div id="h1nw" class="pw" style="left:1340px;top:150px;width:500px;height:300px"><div class="tag" style="left:24px;top:22px;font-size:24px">BERITA HARI INI</div>'
    f'<div style="position:absolute;left:28px;top:96px;font:800 62px/1.05 Hira,Poppins,sans-serif;letter-spacing:-2px">AI makin<br>canggih?</div>{st("h1nwi","news",340,120,130)}</div>',
    f'<div id="h1fm" class="bub w" style="left:1330px;top:170px;width:520px"><small>{ic("family",34)} Keluarga Besar</small>Katanya AI bisa gantiin kerjaan ya?</div>',
    f'<div id="h1fm2" class="bub u" style="left:1420px;top:380px;width:430px">Masa sih? Itu kan cuma chatbot.</div>',
    st('h1q', 'q', 575, 40, 150),
    '<div id="h1tq" class="tag y" style="left:1420px;top:170px">istilah baru terus?</div>',
    '<div id="h1b1" class="dk s" style="left:110px;top:150px">Di video ini:</div>',
    '<div id="h1b2" class="dk h" style="left:110px;top:250px;font-size:72px;line-height:1.15">pakai bahasa<br><span id="h1bm" class="mk">sehari-hari</span></div>',
    '<div id="h1b3" class="tag" style="left:124px;top:470px">tanpa istilah teknis</div>',
    path('h1x', 'M136 500C260 494 420 492 560 486'),
    st('h1ok', 'happy', 1480, 200, 170)), 10), r"""
 POP('#h1ai',3.32,-2); POP('#h1cb',15.78,1.5); POP('#h1ag',19.52,-1.5);
 POP('#h1of',4.70,-2); PEEL('#h1of',5.40);
 POP('#h1nw',5.45,2); PEEL('#h1nw',7.40);
 POP('#h1fm',7.55,-1.5); POP('#h1fm2',10.0,1.5); SHAKE('#h1fm',11.2,2,3); PEEL(['#h1fm','#h1fm2'],12.6);
 POP('#h1q',21.0,8); SHAKE('#h1q',21.8,-10,5); FLOAT('#h1q',22.6,25.3,8);
 tl.to(['#h1ai','#h1cb','#h1ag'],{rotation:'+=3',duration:.1,yoyo:true,repeat:5},23.5);
 TEAR('#h1tq',24.4,-2);
 PEEL(['#h1ai','#h1cb','#h1ag','#h1q','#h1tq'],25.55);
 SLAP('#h1b1',26.6,-1.5); SLAP('#h1b2',28.70,-1); MARK('#h1bm',29.85);
 TEAR('#h1b3',30.46,-1.5); DRAW('#h1x',31.98,.35); POP('#h1ok',30.6,6); FLOAT('#h1ok',31.3,36.0,8);
 PEEL(['#h1b1','#h1b2','#h1b3','#h1x','#h1ok'],35.45);
"""))

# ======================================================================= INTRO bumper 38.70 - 41.70 (BR)
SEG.append(BR(38.70, 41.70, clip('b0', 38.70, 41.70, J(
    '<img id="b0lg" class="lgo" src="assets/logo.jpg" style="left:830px;top:70px;width:260px;height:260px">',
    f'<div id="b0a" class="dk h ct" style="top:360px;font-size:150px;padding:20px 70px 30px"><span id="b0m" class="mk">{CHANNEL or "Nama Channel"}</span></div>',
    '<div id="b0b" class="dk s ct" style="top:610px;font-size:48px">kali ini kita bahas <span class="w">3 hal</span></div>',
    st('b0i1', 'brain', 300, 720, 160), st('b0i2', 'chat', 880, 780, 160), st('b0i3', 'robot', 1450, 720, 160))), r"""
 cam(38.75,1.04,960,460,2.6,'sine.inOut'); POP('#b0lg',38.72,-4);
 IN('#b0a',38.75,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'}); MARK('#b0m',39.2);
 POP('#b0i1',39.1,-8); POP('#b0i2',39.25,4); POP('#b0i3',39.4,8); TEAR('#b0b',40.75,-1);
""", mid=[('b0m1', 'brain', 50, 160, 120, -6, 38.8, 41.65), ('b0m2', 'robot', 1750, 170, 130, 6, 38.9, 41.65)]))

# ======================================================================= INTRO list 41.70 - 65.30 (TH, wide)
R = 1340
SEG.append(TH(41.70, 65.30, clip('i1', 41.70, 65.30, J(
    '<div id="i1h" class="dk s" style="left:110px;top:150px">Kita bahas 3 hal:</div>',
    f'<div id="i1p1" class="pw kc" style="left:{R}px;top:150px;font-size:40px"><b class="mo y" style="color:#111">1</b>{ic("brain",56)} AI itu apa?</div>',
    f'<div id="i1p2" class="pw" style="left:{R}px;top:290px;width:540px;height:190px;padding:18px 28px;font-size:38px;letter-spacing:-1px;line-height:1.5">'
    f'<b class="mo" style="color:#111">2</b> {ic("brain",44)}<b style="color:#2B7FE0">AI</b> vs {ic("chat",44)}<b style="color:#1E8A3C">Chatbot</b><br>'
    f'<span style="margin-left:40px">vs {ic("robot",44)}<b style="color:#C9650C">AI Agent</b></span></div>',
    f'<div id="i1p3" class="pw kc" style="left:{R}px;top:565px;font-size:36px;gap:12px"><b class="mo" style="color:#111">3</b>{ic("check",46)} Bisa vs {ic("cross",46)} Belum bisa</div>',
    path('i1o', 'M1350 548C1300 600 1330 690 1560 694C1830 696 1905 640 1872 586C1840 532 1640 534 1450 552'),
    '<div id="i1w" class="tag y" style="left:1360px;top:735px;font-size:30px">biar nggak ketipu ekspektasi</div>',
    '<div id="i1y" class="dk h" style="left:110px;top:250px;font-size:84px;line-height:1.1">Yuk,<br><span id="i1ym" class="mk">langsung!</span></div>'), 11), r"""
 SLAP('#i1h',41.80,-1.5);
 POP('#i1p1',42.14,-2); POP('#i1p2',45.46,1.5); POP('#i1p3',51.56,-1.5);
 DRAW('#i1o',59.04,.5); TEAR('#i1w',60.04,-1.5); SHAKE('#i1p3',59.3,2,3);
 PEEL('#i1h',63.1); SLAP('#i1y',63.36,-1); MARK('#i1ym',63.9);
"""))

# ======================================================================= SEGMEN 1 — bab + ilustrasi anak (BR) 65.30 - 80.40
cx = [700, 1030, 1360]
def card(id_, x, k, cap, rot):
    return (f'<div id="{id_}" class="pw" style="left:{x}px;top:330px;width:280px;height:360px">'
            f'{st(id_+"s", k, 50, 40, 180)}<div class="cap" style="top:270px;font-size:36px">{cap}</div></div>')
SEG.append(BR(65.30, 80.40, clip('s1', 65.30, 80.40, J(*chapter_card('s1c', '1', 'AI Itu Apa Sih?', 'b', 'mulai dari yang paling dasar', ['brain', 'cards', 'bulb']),
    '<div id="s1h" class="dk h ct" style="top:120px;font-size:64px">Ngajarin anak kecil kenal <span id="s1hm" class="mk">kucing</span></div>',
    st('s1kid', 'kid', 230, 380, 320),
    '<div id="s1r" class="sk" style="left:760px;top:420px;font-size:54px"><span class="k">rumus</span> <span class="y">kucing</span> = ???</div>',
    path('s1rx', 'M740 400L1300 540M1300 400L740 540'),
    card('s1k1', cx[0], 'cat', 'Ini kucing', -3), card('s1k2', cx[1], 'cat', 'Ini juga kucing', 2), card('s1k3', cx[2], 'dog', 'Yang itu anjing', -2),
    '<div id="s1tg" class="tag y ct" style="top:770px">cukup tunjukin contoh</div>')), r"""
 cam(65.4,1.03,960,480,2.4,'sine.inOut');
 SLAP('#s1cn',65.40,-1.5); IN('#s1ct',65.55,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'});
 TEAR('#s1cs',66.4,-1); POP('#s1ci0',65.7,-8); POP('#s1ci1',65.85,7); POP('#s1ci2',66.0,-5);
 PEEL(['#s1cn','#s1ct','#s1cs','#s1ci0','#s1ci1','#s1ci2'],67.75);
 SLAP('#s1h',68.05,-1); MARK('#s1hm',71.6); POP('#s1kid',69.9,-4); FLOAT('#s1kid',70.6,80.2,8);
 TEAR('#s1r',72.9,-1.5); DRAW('#s1rx',73.42,.4); PEEL(['#s1r','#s1rx'],74.5);
 POP('#s1k1',76.26,-3); POP('#s1k2',77.66,2); POP('#s1k3',79.20,-2); TEAR('#s1tg',75.1,-1);
 tl.fromTo('#s1kid',{x:0},{x:20,duration:.25,yoyo:true,repeat:3,ease:'sine.inOut'},76.3);
""", mid=[('s1m1', 'cat', 50, 820, 120, -6, 68.2, 80.35), ('s1m2', 'cards', 1750, 820, 120, 6, 68.4, 80.35)]))

# ----------------------------------------------------------------------- TH 80.40 - 84.30  nebak sendiri
SEG.append(TH(80.40, 84.30, clip('t2', 80.40, 84.30, J(
    '<div id="t2a" class="dk s" style="left:110px;top:150px">Lama-lama…</div>',
    '<div id="t2b" class="dk h" style="left:110px;top:250px;font-size:80px;line-height:1.15">bisa <span id="t2m" class="mk">nebak</span><br>sendiri</div>',
    st('t2k', 'kid', 1480, 180, 220), st('t2q', 'q', 1745, 110, 100)), 12), r"""
 SLAP('#t2a',80.60,-1.5); SLAP('#t2b',83.10,-1); MARK('#t2m',83.4); POP('#t2k',81.86,6); POP('#t2q',82.4,10);
"""))

# ----------------------------------------------------------------------- BR 84.30 - 88.90  kucing baru → "Kucing!"
SEG.append(BR(84.30, 88.90, clip('b3', 84.30, 88.90, J(
    st('b3kid', 'kid', 330, 420, 330),
    '<div id="b3c" class="pw" style="left:1080px;top:300px;width:380px;height:460px"><div class="tag" style="left:24px;top:22px;font-size:26px">belum pernah lihat</div>'
    + st('b3cs', 'cat', 70, 100, 240).replace('fill="#F4C70F"', 'fill="#B9B4A8"', 1) + '</div>',
    st('b3q', 'q', 1420, 240, 110),
    '<div id="b3bl" class="bub w" style="left:560px;top:250px;font-size:64px;padding:16px 40px">Kucing!</div>',
    st('b3ok', 'check', 1400, 690, 110))), r"""
 cam(84.4,1.04,900,520,1.6);
 POP('#b3kid',84.35,-3); POP('#b3c',85.98,2); POP('#b3q',86.4,10); SHAKE('#b3q',86.9,-8,5);
 POP('#b3bl',87.96,-3); OUT('#b3q',87.9); POP('#b3ok',88.15,8);
 tl.fromTo('#b3kid',{rotation:0},{rotation:6,duration:.2,yoyo:true,repeat:1},87.96);
""", mid=[('b3m1', 'cat', 1750, 160, 120, 6, 84.6, 88.85), ('b3m2', 'dog', 50, 160, 120, -6, 84.8, 88.85)]))

# ----------------------------------------------------------------------- TH 88.90 - 145.30  definisi AI, program vs AI, 3 contoh (split)
X0 = 1090   # kiri isi panel split (lebar jendela 800)
def email_row(id_, y, frm, subj, hl=False):
    bg = '#FFF3C4' if hl else '#fff'
    return (f'<div id="{id_}" style="position:absolute;left:170px;top:{y}px;width:610px;height:86px;background:{bg};border-bottom:3px solid #D9D6CE;'
            f'display:flex;align-items:center;gap:14px;padding:0 16px;font:600 25px Hira,Poppins,sans-serif;letter-spacing:-.5px;white-space:nowrap">'
            f'{ic("mail",44)}<b style="width:150px;overflow:hidden;white-space:nowrap">{frm}</b><span>{subj}</span></div>')
thumbs = ''.join(f'<div id="t3v{i}" class="thumb" style="left:{30 + (i % 2) * 200}px;top:{150 + (i // 2) * 170}px;width:180px;height:150px;background:{c}"><i class="pl"></i></div>'
                 for i, c in enumerate(['#9DC6F5', '#F7C99A', '#A9E2B4', '#F4C70F', '#E8A3B6', '#C9B8F2']))
catph = ''.join(f'<div id="t3g{i}" class="thumb" style="left:{26 + (i % 3) * 136}px;top:{150 + (i // 3) * 140}px;width:124px;height:124px;background:{c}">'
                f'{st(f"t3gc{i}", "cat", 16, 18, 92)}</div>' for i, c in enumerate(['#F7C99A', '#9DC6F5', '#A9E2B4', '#E8A3B6', '#F4F0E4', '#C9B8F2', '#F7C99A', '#A9E2B4', '#9DC6F5']))
SEG.append(TH(88.90, 145.30, [clip('t3', 88.90, 121.20, J(
    '<div id="t3a" class="dk s" style="left:110px;top:150px">AI itu kurang lebih gitu.</div>',
    f'<div id="t3d1" class="kw b" style="left:110px;top:150px;font-size:52px">{ic("brain",56)} AI = belajar dari</div>',
    '<div id="t3d2" class="kw b" style="left:110px;top:262px;font-size:64px">banyak contoh</div>',
    '<div id="t3d3" class="dk s" style="left:110px;top:410px;font-size:38px">lalu bisa…</div>',
    '<div id="t3c1" class="tag" style="left:124px;top:500px">milih</div>',
    '<div id="t3c2" class="tag" style="left:290px;top:500px">nebak</div>',
    '<div id="t3c3" class="tag" style="left:124px;top:575px">bikin sendiri</div>',
    st('t3cs', 'cards', 1500, 200, 190),
    '<div id="t3q1" class="dk s" style="left:110px;top:150px">Bedanya sama<br>program biasa?</div>',
    f'<div id="t3P" class="pw" style="left:{R}px;top:130px;width:540px;height:330px"><div class="tag" style="left:24px;top:22px">Program biasa</div>'
    + st('t3Pr', 'recipe', 40, 100, 150) +
    ''.join(f'<div id="t3Pl{i}" class="mono" style="position:absolute;left:220px;top:{104 + i * 52}px;font-size:30px"><b style="color:#E4372B">{i + 1}.</b> langkah {i + 1}</div>' for i in range(3)) +
    '<div id="t3Pc" class="cap" style="top:262px;font-size:32px">ditulis manusia → <b id="t3Ph" class="hi">cuma ngikutin</b></div></div>',
    f'<div id="t3A" class="pw" style="left:{R}px;top:500px;width:540px;height:330px"><div class="tag" style="left:24px;top:22px;background:#2B7FE0;color:#fff">AI</div>'
    + st('t3Ac', 'cards', 40, 100, 150) +
    '<svg class="dr" style="width:540px;height:330px" viewBox="0 0 580 330"><path id="t3Aa" pathLength="1" stroke="#111" stroke-width="7" d="M220 170H330M308 150L332 170L308 190"/></svg>'
    + st('t3Ab', 'bulb', 380, 80, 130) +
    '<div id="t3Ac2" class="cap" style="top:262px;font-size:32px">dikasih contoh → <b id="t3Ah" class="hi">cari pola sendiri</b></div></div>'), 11),
    clip('t4', 121.20, 145.30, J(
    '<div id="t4a" class="dk s" style="left:110px;top:150px">Kalian udah pakai AI<br><span class="w">dari dulu</span></div>',
    '<div id="t4b" class="tag y" style="left:124px;top:310px">cuma nggak sadar</div>',
    sp('t4sp'),
    # sim 1: email spam
    ui('t4m', X0, 110, 780, 520, 'Kotak Masuk', 'k',
       '<div style="position:absolute;left:0;top:0;bottom:0;width:160px;background:#F1EDE0;border-right:3px solid #111"></div>'
       '<div class="tag" style="left:20px;top:26px;font-size:26px">Masuk</div>'
       '<div id="t4sf" class="tag" style="left:20px;top:110px;font-size:26px;background:#FFD9D4">Spam <b id="t4sn">0</b></div>'
       + email_row('t4e1', 20, 'Tim Kantor', 'Jadwal rapat besok') + email_row('t4e2', 106, 'Ibu', 'Jangan lupa makan ya')
       + email_row('t4e3', 192, 'Hadiah!!', 'Selamat Anda menang undian!', True)),
    f'<div id="t4ma" class="kw b" style="left:{X0 + 220}px;top:700px;font-size:56px">{ic("brain",56)} itu AI</div>',
    # sim 2: rekomendasi video
    f'<div id="t4p" class="ui k" style="left:{X0 + 165}px;top:96px;width:470px;height:780px;border-radius:44px;border-width:8px"><div style="position:absolute;inset:0;background:#fff">'
    f'<div style="position:absolute;left:30px;top:40px;font:800 34px Hira,Poppins,sans-serif;letter-spacing:-1px">Rekomendasi<br>buat kamu</div>{thumbs}</div></div>',
    f'<div id="t4pa" class="kw b" style="left:{X0 + 230}px;top:890px;font-size:44px">{ic("brain",44)} AI juga</div>',
    # sim 3: galeri HP
    f'<div id="t4g" class="ui k" style="left:{X0 + 165}px;top:96px;width:470px;height:780px;border-radius:44px;border-width:8px"><div style="position:absolute;inset:0;background:#fff">'
    '<div style="position:absolute;left:30px;top:36px;font:800 34px Hira,Poppins,sans-serif">Galeri</div>'
    '<div style="position:absolute;left:24px;top:90px;width:410px;height:50px;border:4px solid #111;border-radius:25px;background:#F4F0E4"></div>'
    '<div id="t4gt" class="mono" style="position:absolute;left:70px;top:94px;font-size:30px;width:fit-content">kucing</div>'
    f'{st("t4gm","mag",380,94,40)}{catph}</div></div>',
    f'<div id="t4ga" class="kw b" style="left:{X0 + 210}px;top:890px;font-size:44px">{ic("brain",44)} Yap, AI!</div>'), 12)], r"""
 SLAP('#t3a',89.6,-1.5); PEEL('#t3a',92.0);
 POP('#t3d1',92.34,-1.5); POP('#t3d2',95.50,-1); POP('#t3cs',95.6,6); FLOAT('#t3cs',96.3,103.4,8);
 TEAR('#t3d3',97.0,-1.5); POP('#t3c1',98.34,-3); POP('#t3c2',99.68,2); POP('#t3c3',101.08,-2);
 PEEL(['#t3d1','#t3d2','#t3d3','#t3c1','#t3c2','#t3c3','#t3cs'],102.05);
 SLAP('#t3q1',102.25,-1.5); PEEL('#t3q1',104.1);
 IN('#t3P',104.36,{x:160,rotation:5},{x:0,rotation:1.2},.7,'back.out(1.4)'); POP('#t3Pr',106.2,-6);
 [108.68,109.04,109.46].forEach((t,i)=>IN('#t3Pl'+i,t,{x:-20},{x:0},.35));
 IN('#t3Pc',110.9,{y:16},{y:0},.4); HI('#t3Ph',111.46);
 IN('#t3A',112.92,{x:160,rotation:5},{x:0,rotation:-1.2},.7,'back.out(1.4)'); POP('#t3Ac',116.48,-6);
 DRAW('#t3Aa',118.6,.35); POP('#t3Ab',119.70,6); IN('#t3Ac2',114.4,{y:16},{y:0},.4); HI('#t3Ah',119.9);
 PEEL(['#t3P','#t3A'],120.85);
 SLAP('#t4a',122.36,-1.5); TEAR('#t4b',125.4,-2); PEEL(['#t4a','#t4b'],126.2);
 tl.to($('.shade'),{opacity:0,duration:.4},126.2);
 SLIDE('#t4sp',126.25,1000,.6);
 IN('#t4m',126.9,{y:40},{y:0},.5);
 tl.to('#t4e3',{x:-260,y:-100,scale:.25,opacity:0,rotation:-10,duration:.55,ease:'power2.in'},129.32);
 tl.set('#t4sn',{textContent:'1'},129.85); SHAKE('#t4sf',129.85,4,3);
 POP('#t4ma',129.96,-2);
 PEEL(['#t4m','#t4ma'],130.7);
 IN('#t4p',130.86,{y:60},{y:0},.5); [0,1,2,3,4,5].forEach(i=>POP('#t3v'+i,132.32+i*.12,0)); POP('#t4pa',135.55,-2);
 PEEL(['#t4p','#t4pa'],136.4);
 IN('#t4g',136.5,{y:60},{y:0},.5); TYPE('#t4gt',138.72,.5,6);
 [0,1,2,3,4,5,6,7,8].forEach(i=>POP('#t3g'+i,141.54+i*.09,0)); POP('#t4ga',142.94,-2);
 PEEL(['#t4g','#t4ga'],144.45); PEEL('#t4sp',144.75);
"""))
SHIFT += [(126.3, -400, .7), (144.3, 0, .6)]

# ======================================================================= BR 145.30 - 152.85  bukan robot film
SEG.append(BR(145.30, 152.85, clip('b4', 145.30, 152.85, J(
    '<div id="b4h" class="dk h ct" style="top:120px;font-size:72px">AI <span class="w">≠</span> robot di film</div>',
    st('b4r', 'filmbot', 760, 270, 400),
    path('b4x', 'M700 300L1230 760M1230 300L700 760', 'red', 16),
    f'<div id="b4d" class="kw b ct" style="top:800px;font-size:54px">{ic("brain",56)} AI = kemampuan komputer belajar dari contoh</div>')), r"""
 cam(145.4,1.04,960,520,1.8);
 SLAP('#b4h',145.70,-1); POP('#b4r',146.6,-3); DRAW('#b4x',147.3,.45);
 tl.to('#b4r',{opacity:.35,scale:.92,duration:.4},148.4); tl.to(['#b4x'],{opacity:.5,duration:.4},148.4);
 POP('#b4d',149.34,-1);
""", mid=[('b4m1', 'brain', 50, 160, 120, -6, 145.5, 152.8), ('b4m2', 'cross', 1752, 160, 110, 6, 147.4, 152.8)]))

# ----------------------------------------------------------------------- TH 152.85 - 159.00  bentuknya macam-macam → chatbot
SEG.append(TH(152.85, 159.00, clip('t5', 152.85, 159.00, J(
    '<div id="t5a" class="dk s" style="left:110px;top:150px">Bentuknya macam-macam.</div>',
    '<div id="t5b" class="tag" style="left:124px;top:256px">yang lagi rame sekarang:</div>',
    st('t5i1', 'brain', 1450, 170, 140), st('t5i2', 'chat', 1610, 300, 140), st('t5i3', 'robot', 1450, 440, 140)), 12), r"""
 SLAP('#t5a',153.30,-1.5); POP('#t5i1',153.5,-6); POP('#t5i2',153.7,5); POP('#t5i3',153.9,-4);
 TEAR('#t5b',156.24,-1.5); tl.to(['#t5i1','#t5i3'],{opacity:.3,duration:.3},157.6); tl.to('#t5i2',{scale:1.3,duration:.3,ease:'back.out(2)'},157.6);
"""))

# ======================================================================= SEGMEN 2 — bab Chatbot (BR) 159.00 - 164.90
SEG.append(BR(159.00, 164.90, clip('s2', 159.00, 164.90, J(*chapter_card('s2c', '2', 'Chatbot', 'g', 'AI yang bisa diajak <span class="w">ngobrol</span>', ['chat', 'books', 'bulb']),
    '<div id="s2d" class="tag y ct" style="top:740px">pakai bahasa sehari-hari</div>')), r"""
 cam(159.1,1.04,960,470,5.5,'sine.inOut');
 SLAP('#s2cn',159.10,-1.5); IN('#s2ct',159.25,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'});
 TEAR('#s2cs',161.9,-1); POP('#s2ci0',159.4,-8); POP('#s2ci1',159.55,7); POP('#s2ci2',159.7,-5); TEAR('#s2d',162.72,-1.5);
""", mid=[('s2m1', 'chat', 50, 820, 120, -6, 159.3, 164.85), ('s2m2', 'chat', 1752, 820, 120, 6, 159.5, 164.85)]))

# ----------------------------------------------------------------------- TH 164.90 - 173.55  tanya-jawab + contoh nama
SEG.append(TH(164.90, 173.55, clip('t6', 164.90, 173.55, J(
    '<div id="t6u" class="bub u" style="left:1430px;top:170px;width:420px">Halo, bisa bantu aku?</div>',
    '<div id="t6b" class="bub a" style="left:1360px;top:330px;width:460px;border-color:#2FA84F;border-width:5px"><small>Chatbot</small>Bisa dong! Mau dibantu apa?</div>',
    '<div id="t6a" class="dk s" style="left:110px;top:150px">Kalian ketik, <span class="w">dia jawab.</span></div>',
    '<div id="t6c" class="dk s" style="left:110px;top:150px">Contohnya:</div>',
    '<div id="t6n1" class="tag" style="left:124px;top:262px">ChatGPT</div>',
    '<div id="t6n2" class="tag" style="left:350px;top:262px">Gemini</div>',
    '<div id="t6n3" class="tag" style="left:540px;top:262px">Claude</div>',
    '<div id="t6n4" class="tag y" style="left:124px;top:352px;font-size:28px">…dan masih banyak lagi</div>'), 12), r"""
 SLAP('#t6a',165.30,-1.5); POP('#t6u',165.36,2); POP('#t6b',166.44,-2); PEEL(['#t6u','#t6b','#t6a'],168.2);
 SLAP('#t6c',168.30,-1.5); POP('#t6n1',170.26,-2); POP('#t6n2',171.28,2); POP('#t6n3',172.10,-1); TEAR('#t6n4',172.6,-1);
"""))

# ======================================================================= BR 173.55 - 178.50  teman baca jutaan buku
bk = []
for i, (x, n) in enumerate([(330, 5), (1420, 6)]):
    for j in range(n):
        bk.append(st(f'b5k{i}{j}', 'books', x + (j % 2) * 18, 820 - j * 118, 170))
SEG.append(BR(173.55, 178.50, clip('b5', 173.55, 178.50, J(
    '<div id="b5h" class="dk h ct" style="top:118px;font-size:64px">Teman yang udah baca <span id="b5m" class="mk">jutaan buku</span></div>',
    st('b5f', 'kid', 790, 380, 340), st('b5bu', 'bulb', 1150, 300, 110), *bk)), r"""
 cam(173.6,1.03,960,560,4.6,'sine.inOut');
 SLAP('#b5h',174.60,-1); POP('#b5f',175.8,-3); MARK('#b5m',177.18);
 [0,1,2,3,4].forEach(j=>POP('#b5k0'+j,176.6+j*.14,j%2?3:-3)); [0,1,2,3,4,5].forEach(j=>POP('#b5k1'+j,176.7+j*.14,j%2?-3:3));
 POP('#b5bu',177.9,8);
""", mid=[('b5m1', 'books', 50, 160, 120, -6, 173.7, 178.45), ('b5m2', 'chat', 1752, 160, 120, 6, 173.9, 178.45)]))

# ----------------------------------------------------------------------- TH 178.50 - 217.05  bisa apa + simulasi chatbot (split)
reply = [
    ('Ini 3 ide menu buat 4 orang, nggak pedas, budget sekitar 100 ribu:', 0, ''),
    ('1. Ayam goreng bawang + sayur sop', 1, 'h'),
    ('   Belanja: ½ kg ayam, bawang putih, wortel, kentang, kol, seledri', 0, 'b'),
    ('2. Tumis tahu tempe kecap + telur dadar', 1, 'h'),
    ('   Belanja: 4 tahu, 1 papan tempe, kecap manis, 6 butir telur, daun bawang', 0, 'b'),
    ('3. Sup ikan bening + perkedel kentang', 1, 'h'),
    ('   Belanja: ½ kg ikan, tomat, jahe, 1 kg kentang, telur', 0, 'b'),
    ('Jangan lupa beras dan minyak goreng kalau di rumah habis, ya!', 0, '')]
ry, rl = 0, []
for i, (tx, gap, k) in enumerate(reply):
    style = 'font-weight:800;' if k == 'h' else ('color:#3a3832;padding-left:30px;' if k == 'b' else '')
    inner = f'<b id="t7hb{i}" class="hib">{tx.strip()}</b>' if k == 'b' else tx
    rl.append(f'<div id="t7r{i}" style="margin-top:{14 if gap else 4}px;font:600 23px/1.3 Hira,Poppins,sans-serif;letter-spacing:-.4px;{style}">{inner}</div>')
CHAT = ui('t7w', X0, 112, 800, 840, 'Aplikasi Chatbot', 'g',
    '<div id="t7u" class="bub u" style="left:110px;top:26px;width:660px;padding:12px 20px">'
    + ''.join(f'<div id="t7ul{i}" class="mono" style="width:fit-content;font-size:22px">{l}</div>' for i, l in enumerate(
        ['Aku mau masak buat 4 orang, budget 100 ribu,', 'nggak bisa makan pedas.', 'Kasih 3 ide menu plus daftar belanjanya.'])) + '</div>'
    + f'<div id="t7a" class="bub a" style="left:16px;top:200px;width:765px;border-color:#2FA84F;border-width:5px"><small>Chatbot</small>{"".join(rl)}</div>'
    + '<div id="t7dots" class="bub a" style="left:16px;top:200px;font-size:40px;padding:4px 26px;border-color:#2FA84F">•••</div>')
SEG.append(TH(178.50, 217.05, [clip('t7', 178.50, 185.70, J(
    '<div id="t7h" class="dk s" style="left:110px;top:150px">Tanya apa aja, dia bisa:</div>',
    '<div id="t7c1" class="tag" style="left:124px;top:262px">jelasin</div>',
    '<div id="t7c2" class="tag" style="left:330px;top:262px">jawab</div>',
    '<div id="t7c3" class="tag" style="left:124px;top:352px">bantu nulis</div>',
    f'<div id="t7c4" class="tag y" style="left:420px;top:352px">kasih ide</div>',
    st('t7bl', 'bulb', 1480, 200, 150)), 11),
    clip('t8', 185.70, 217.05, J(
    sp('t8sp'), CHAT,
    '<style>.hib{font-weight:600;background:linear-gradient(transparent 8%,#F4C70F 8% 92%,transparent 92%) no-repeat 0 0/0% 100%}</style>',
    f'<div id="t8k" class="tag y" style="left:{X0 + 40}px;top:972px">cuma resep + daftar belanja</div>',
    f'<div id="t8s1" class="pw" style="left:{X0 + 370}px;top:110px;width:200px;height:200px">{st("t8s1i","pan",25,40,150)}<div class="cap" style="top:150px;font-size:28px">masak</div></div>',
    f'<div id="t8s2" class="pw" style="left:{X0 + 595}px;top:130px;width:200px;height:200px">{st("t8s2i","coin",40,30,120)}<div class="cap" style="top:150px;font-size:28px">nawar</div></div>',
    f'<div id="t8s3" class="pw" style="left:{X0 + 470}px;top:360px;width:220px;height:200px">{st("t8s3i","cart",40,20,140)}<div class="cap" style="top:150px;font-size:28px">ke pasar</div></div>',
    f'<div id="t8me" class="kw w" style="left:{X0 + 350}px;top:610px;font-size:40px">Kamu yang kerjain</div>',
    f'<div id="t8eq" class="kw g" style="left:{X0 + 10}px;top:780px;font-size:46px">{ic("chat",46)} Chatbot = ngasih jawaban</div>'), 12)], r"""
 SLAP('#t7h',179.02,-1.5); POP('#t7c1',180.70,-3); POP('#t7c2',181.98,2); POP('#t7c3',183.02,-2); POP('#t7c4',185.18,3); POP('#t7bl',185.18,6);
 tl.to($('.shade'),{opacity:0,duration:.4},185.6);
 SLIDE('#t8sp',185.65,1000,.6); IN('#t7w',186.2,{y:40},{y:0},.5);
 IN('#t7u',187.6,{scale:.9,y:10},{scale:1,y:0},.3); tl.set(['#t7ul0','#t7ul1','#t7ul2'],{opacity:0},185.7);
 TYPE('#t7ul0',187.86,2.9,44); TYPE('#t7ul1',191.38,.9,23); TYPE('#t7ul2',192.96,2.9,40);
 POP('#t7dots',196.3,0); tl.to('#t7dots',{opacity:.35,duration:.25,yoyo:true,repeat:3},196.6); tl.to('#t7dots',{opacity:0,duration:.1},197.6);
 IN('#t7a',197.62,{y:20,scale:.97},{y:0,scale:1},.35);
 [197.7,198.1,198.55,198.95,199.4,199.8,200.25,200.7].forEach((t,i)=>IN('#t7r'+i,t,{x:-14},{x:0},.3));
 tl.set('#t7w',{transformOrigin:'50% 60%'},185.7);
 tl.to('#t7w',{scale:1.05,duration:.8,ease:'power2.inOut'},201.38);
 [2,4,6].forEach((i,k)=>HI('#t7hb'+i,201.6+k*.25));
 tl.to('#t7w',{scale:1,y:0,duration:.6,ease:'power2.inOut'},204.2);
 POP('#t8k',206.40,-2);
 tl.set('#t7w',{transformOrigin:'0% 0%'},207.9);
 tl.to('#t7w',{scale:.4,x:10,y:20,duration:.6,ease:'power3.inOut'},208.2); PEEL('#t8k',208.1);
 POP('#t8s1',209.06,-3); POP('#t8s2',210.12,3); POP('#t8s3',211.66,-2); POP('#t8me',212.08,-1.5);
 PEEL(['#t8s1','#t8s2','#t8s3'],213.0); tl.to('#t8me',{y:-400,duration:.5,ease:'power2.inOut'},213.0);
 POP('#t8eq',213.06,-1.5);
"""))
SHIFT += [(185.7, -400, .7)]

# ======================================================================= SEGMEN 3 — bab AI Agent (BR) 217.05 - 220.85
SEG.append(BR(217.05, 220.85, clip('s3', 217.05, 220.85, J(*chapter_card('s3c', '3', 'AI Agent', 'o', 'AI yang <span class="w">ngerjain</span> langkah-langkahnya', ['robot', 'cart', 'pan']),
    f'<div id="s3d" class="pw kc ct" style="top:740px;font-size:40px">{ic("chat",48)} Chatbot → kasih resep</div>')), r"""
 cam(217.1,1.04,960,470,3.6,'sine.inOut');
 SLAP('#s3cn',217.10,-1.5); IN('#s3ct',217.25,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'});
 TEAR('#s3cs',217.7,-1); POP('#s3ci0',217.4,-8); POP('#s3ci1',217.55,7); POP('#s3ci2',217.7,-5); POP('#s3d',219.28,-1.5);
""", mid=[('s3m1', 'robot', 50, 820, 120, -6, 217.3, 220.8), ('s3m2', 'recipe', 1752, 820, 110, 6, 217.5, 220.8)]))
SHIFT += [(216.15, 0, .45)]

# ----------------------------------------------------------------------- TH 220.85 - 224.45  asisten yang disuruh
SEG.append(TH(220.85, 224.45, clip('t9', 220.85, 224.45, J(
    f'<div id="t9a" class="pw kc" style="left:110px;top:150px;font-size:40px">{ic("chat",48)} Chatbot → kasih resep</div>',
    f'<div id="t9b" class="kw o" style="left:110px;top:290px;font-size:60px">{ic("robot",60)} AI Agent</div>',
    '<div id="t9c" class="tag y" style="left:124px;top:420px">= asisten yang kalian suruh</div>',
    st('t9r', 'robot', 1470, 170, 210)), 12), r"""
 POP('#t9a',220.9,-1.5); POP('#t9b',221.04,-1.5); TEAR('#t9c',222.64,-1.5); POP('#t9r',221.3,6); FLOAT('#t9r',222,224,8);
"""))

# ======================================================================= BR 224.45 - 233.70  alur asisten (oranye)
FX = [300, 640, 980, 1320, 1640]
flow = [('cart', 'ke pasar', 224.70), ('mag', 'bandingin harga', 226.16), ('basket', 'beli bahan', 227.80), ('pan', 'masak', 229.72), ('spoon', 'kamu tinggal cek', 231.38)]
h = ['<div id="b6h" class="dk h ct" style="top:118px;font-size:62px"><span class="mo" style="color:#F08A24">AI Agent</span> ngerjain semuanya</div>',
     '<svg class="dr" viewBox="0 0 1920 1080">' + ''.join(f'<path id="b6e{i}" class="dsh" pathLength="1" stroke="#F08A24" stroke-width="10" d="M{FX[i] + 110} 500L{FX[i + 1] - 110} 500"/>' for i in range(4)) + '</svg>']
for i, (k, lab, t) in enumerate(flow):
    last = i == 4
    h.append(f'<div id="b6n{i}" class="pw" style="left:{FX[i] - 105}px;top:395px;width:210px;height:210px">{st(f"b6n{i}s", k, 35, 30, 140)}</div>')
    h.append(f'<div id="b6l{i}" class="tag{" y" if last else ""}" style="left:{FX[i] - (150 if last else 105)}px;top:640px;font-size:28px">{lab}</div>')
h += [st('b6ok', 'happy', 1700, 300, 110), st('b6r', 'robot', 230, 760, 150)]
SEG.append(BR(224.45, 233.70, clip('b6', 224.45, 233.70, J(*h)), r"""
 cam(224.5,1.02,960,500,9,'sine.inOut');
 SLAP('#b6h',224.55,-1); POP('#b6r',224.8,-6);
 [224.70,226.16,227.80,229.72,231.38].forEach((t,i)=>{POP('#b6n'+i,t,i%2?2:-2);TEAR('#b6l'+i,t+.2,-1.5);if(i)DASH('#b6e'+(i-1),t-.35)});
 tl.to(['#b6e0','#b6e1','#b6e2','#b6e3'],{strokeDashoffset:-1.2,duration:6,ease:'none'},227.6);
 tl.fromTo('#b6r',{x:0},{x:1380,duration:7,ease:'none'},225.2);
 POP('#b6ok',232.6,8);
""", mid=[('b6m1', 'robot', 50, 160, 120, -6, 224.6, 233.65), ('b6m2', 'cart', 1752, 820, 120, 6, 224.9, 233.65)]))

# ----------------------------------------------------------------------- TH 233.70 - 280.72  definisi agent + simulasi agent (split) + peringatan
steps = [('Mencari tempat wisata keluarga di Bandung', 252.50, 254.40), ('Membuka website Tempat Wisata A', 256.38, 256.95),
         ('Membuka website Tempat Wisata B', 256.95, 257.50), ('Membuka website Tempat Wisata C', 257.54, 258.10),
         ('Mencatat harga tiket dan jam buka', 258.70, 260.30), ('Menyusun tabel perbandingan', 260.88, 263.40)]
srows = ''.join(f'<div id="a1s{i}" style="position:absolute;left:30px;top:{232 + i * 58}px;display:flex;align-items:center;gap:16px;font:600 28px Hira,Poppins,sans-serif;letter-spacing:-.5px;white-space:nowrap">'
                f'<span style="position:relative;width:40px;height:40px">{ici(f"a1sp{i}", "spin", 40).replace("class=\"ic\"", "class=\"ic\" style=\"position:absolute;left:0;top:0;width:40px;margin:0\"")}'
                f'{ici(f"a1ck{i}", "check", 40).replace("class=\"ic\"", "class=\"ic\" style=\"position:absolute;left:0;top:0;width:40px;margin:0\"")}</span>{tx}</div>'
                for i, (tx, a, b) in enumerate(steps))
brows = ''.join(f'<div id="a1b{i}" class="ui" style="left:{300 + i * 40}px;top:{560 + i * 30}px;width:420px;height:200px;border-width:4px;box-shadow:5px 6px 0 rgba(17,17,17,.4)">'
                f'<div class="bar" style="height:44px;font-size:20px"><i></i><i></i><i></i>Tempat Wisata {c}</div>'
                f'<div class="bd" style="top:44px"><div style="position:absolute;left:18px;top:18px;width:120px;height:110px;background:#F4F0E4;border:3px solid #111"></div>'
                f'<div style="position:absolute;left:160px;top:24px;font:700 22px JetBrains Mono,monospace">Tiket: Rp{p}</div>'
                f'<div style="position:absolute;left:160px;top:64px;font:700 22px JetBrains Mono,monospace">Buka: {j}</div></div></div>'
                for i, (c, p, j) in enumerate([('A', '25.000', '08.00'), ('B', '35.000', '09.00'), ('C', '45.000', '08.00')]))
table = ('<table id="a1t" class="tbl" style="left:24px;top:240px;width:750px"><tr><th>Tempat</th><th>Tiket</th><th>Jam Buka</th><th>Ramah Anak</th></tr>'
         + ''.join(f'<tr id="a1tr{i}"><td>{a}</td><td class="m">{b}</td><td class="m">{c}</td><td>{d}</td></tr>' for i, (a, b, c, d) in enumerate([
             ('Tempat Wisata A', 'Rp25.000', '08.00-17.00', ic('check', 34)), ('Tempat Wisata B', 'Rp35.000', '09.00-18.00', ic('check', 34)),
             ('Tempat Wisata C', 'Rp45.000', '08.00-16.00', ic('warn', 34) + ' Banyak tangga')])) + '</table>'
         + '<div id="a1il" class="tag" style="left:30px;top:560px;font-size:28px">Ilustrasi, bukan data asli</div>')
AGENT = ui('a1w', X0, 96, 800, 860, 'AI Agent', 'o',
    '<div class="tag" style="left:30px;top:24px;font-size:24px">Tugas</div>'
    '<div style="position:absolute;left:24px;top:70px;width:750px;height:140px;border:4px solid #111;border-radius:14px;background:#FFF4E6"></div>'
    + ''.join(f'<div id="a1q{i}" class="mono" style="position:absolute;left:42px;top:{78 + i * 40}px;font-size:24px;width:fit-content">{l}</div>'
              for i, l in enumerate(['Cariin 3 tempat wisata keluarga di Bandung,', 'tiket di bawah 50 ribu.', 'Bandingin dalam tabel.']))
    + srows + brows + table)
SEG.append(TH(233.70, 280.72, [clip('a0', 233.70, 241.30, J(
    f'<div id="a0a" class="kw o" style="left:110px;top:150px;font-size:56px">{ic("robot",56)} AI Agent =</div>',
    '<div id="a0b" class="tag" style="left:124px;top:270px">bukan cuma jawab</div>',
    '<div id="a0c" class="dk h" style="left:110px;top:350px;font-size:56px;line-height:1.2;color:#F08A24">ngerjain <span id="a0m" class="mk">sendiri</span>,<br>langkah demi langkah</div>',
    st('a0r', 'robot', 1480, 180, 200), st('a0s', 'stack', 1520, 420, 140)), 11),
    clip('a1', 241.30, 267.60, J(sp('a1sp'), AGENT), 12),
    clip('a2', 267.30, 280.72, J(
    f'<div id="a2a" class="dk s" style="left:110px;top:150px;color:#F4C70F">{ic("warn",50)} Tetap cek ulang<br>ke sumber asli</div>',
    '<div id="a2b" class="tag" style="left:124px;top:304px">harga &amp; jam buka</div>',
    st('a2w', 'warn', 1480, 170, 190),
    '<div id="a2c" class="dk s" style="left:110px;top:150px">Urusan bayar-bayar?</div>',
    '<div id="a2d" class="dk h" style="left:110px;top:250px;font-size:50px;line-height:1.2">Jangan kasih AI izin<br><span id="a2m" class="mk">bayar sembarangan</span></div>',
    st('a2co', 'coin', 1470, 170, 150), st('a2x', 'cross', 1590, 260, 110), st('a2l', 'lock', 1500, 420, 130),
    f'<div id="a2e" class="kw y" style="left:110px;top:200px;font-size:50px">Kamu tetap <span>bosnya!</span></div>'), 13)], r"""
 POP('#a0a',234.24,-1.5); TEAR('#a0b',236.36,-2); SLAP('#a0c',238.20,-1); MARK('#a0m',239.5); POP('#a0r',234.6,6); POP('#a0s',239.0,-4);
 tl.to($('.shade'),{opacity:0,duration:.4},241.2);
 SLIDE('#a1sp',241.25,1000,.6); IN('#a1w',241.8,{y:40},{y:0},.5);
 tl.set(['#a1q0','#a1q1','#a1q2'],{opacity:0},241.3); TYPE('#a1q0',243.68,2.4,43); TYPE('#a1q1',246.54,2.4,23); TYPE('#a1q2',249.30,1.8,22);
 """ + ''.join(f"IN('#a1s{i}',{a},{{x:-20}},{{x:0}},.3); tl.fromTo('#a1sp{i}',{{rotation:0}},{{rotation:720,duration:{b - a:.2f},ease:'none',transformOrigin:'50% 50%'}},{a}); tl.set('#a1sp{i}',{{opacity:0}},{b}); POP('#a1ck{i}',{b},0);\n "
                for i, (tx, a, b) in enumerate(steps)) + r"""
 tl.set(['#a1ck0','#a1ck1','#a1ck2','#a1ck3','#a1ck4','#a1ck5'],{opacity:0},241.3);
 [256.38,256.95,257.54].forEach((t,i)=>{POP('#a1b'+i,t,i-1);OUT('#a1b'+i,t+.75,{scale:.8})});
 PEEL(['#a1s0','#a1s1','#a1s2','#a1s3','#a1s4','#a1s5'],263.45);
 IN('#a1t',263.66,{y:30},{y:0},.4); tl.set(['#a1tr0','#a1tr1','#a1tr2'],{opacity:0},241.3);
 [264.0,264.35,264.7].forEach((t,i)=>tl.to('#a1tr'+i,{opacity:1,duration:.15},t)); TEAR('#a1il',265.2,-1.5);
 PEEL('#a1w',267.25); tl.to('#a1sp',{opacity:0,x:200,duration:.4,ease:'power2.in'},267.75);
 tl.to($('.shade'),{opacity:.9,duration:.4},267.6);
 SLAP('#a2a',267.75,-1.5); TEAR('#a2b',268.62,-1.5); POP('#a2w',267.6,8); SHAKE('#a2w',268.3,-8,5);
 PEEL(['#a2a','#a2b','#a2w'],273.1);
 SLAP('#a2c',273.30,-1.5); SLAP('#a2d',275.10,-1); MARK('#a2m',276.6); POP('#a2co',274.2,-6); POP('#a2x',275.1,8); POP('#a2l',277.4,-4);
 PEEL(['#a2c','#a2d','#a2co','#a2x','#a2l'],278.75);
 IN('#a2e',279.5,{scale:.3,rotation:-8},{scale:1,rotation:-1.5,duration:.5,ease:'back.out(2)'});
"""))
SHIFT += [(241.3, -400, .7), (267.3, 0, .6)]

# ======================================================================= SEGMEN 4 — bab bisa/belum (BR) 280.72 - 284.50
SEG.append(BR(280.72, 284.50, clip('s4', 280.72, 284.50, J(*chapter_card('s4c', '4', 'Udah Bisa vs Belum Bisa', 'w', 'bagian <span class="w">paling penting</span>', ['check', 'cross', 'warn'], fs=90))), r"""
 cam(280.8,1.04,960,470,3.6,'sine.inOut');
 SLAP('#s4cn',280.80,-1.5); IN('#s4ct',280.95,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'});
 TEAR('#s4cs',282.72,-1); POP('#s4ci0',281.1,-8); POP('#s4ci1',281.25,7); POP('#s4ci2',281.4,-5);
""", mid=[('s4m1', 'check', 50, 820, 110, -6, 281.0, 284.45), ('s4m2', 'cross', 1752, 820, 110, 6, 281.2, 284.45)]))

# ----------------------------------------------------------------------- TH 284.50 - 347.90  bukan sulap, checklist, kartu merah 1-3
cl = [('Nulis &amp; ngerapihin tulisan', 292.50), ('Ngerangkum bacaan panjang', 294.12), ('Nerjemahin bahasa', 295.90),
      ('Kasih ide', 297.44), ('Ngejelasin hal susah jadi gampang', 298.42), ('Bikin gambar', 301.76)]
def rcard(id_, n, txt, top=150):
    return f'<div id="{id_}" class="rc" style="left:100px;top:{top}px"><b class="n">{n}</b>{ic("cross",46)} {txt}</div>'
SEG.append(TH(284.50, 347.90, [clip('c1', 284.50, 308.40, J(
    '<div id="c1a" class="dk h" style="left:110px;top:150px;font-size:76px">AI itu hebat,</div>',
    '<div id="c1b" class="dk h" style="left:110px;top:290px;font-size:76px;line-height:1.1">tapi<br><span id="c1m" class="mk">bukan sulap</span></div>',
    st('c1bt', 'bolt', 1500, 180, 110),
    f'<div id="c1h" class="kw g" style="left:60px;top:134px;font-size:44px">{ic("check",44)} Yang udah bisa</div>',
    *[f'<div id="c1r{i}" class="ck" style="left:60px;top:{248 + i * 58}px;font-size:28px;padding:4px 22px 4px 10px">{ic("check",42)} {t}</div>' for i, (t, _) in enumerate(cl)],
    st('c1cl', 'clock', 1500, 220, 170),
    '<div id="c1hw" class="tag y" style="left:1440px;top:440px">hemat waktu!</div>'), 11),
    clip('c2', 308.40, 347.90, J(
    f'<div id="c2h" class="kw r" style="left:100px;top:150px;font-size:60px">{ic("cross",56)} Yang belum bisa</div>',
    rcard('c2c1', '1', 'Bisa salah, tapi pede'),
    ui('c2w', 1330, 150, 550, 360, 'Aplikasi Chatbot', 'g',
       '<div id="c2b" class="bub a" style="left:24px;top:40px;width:490px;font-size:32px;border-color:#2FA84F;border-width:5px"><small>Chatbot</small>Monas dibangun tahun 1890.</div>'
       '<svg id="c2st" class="cut" style="left:140px;top:150px;width:300px;filter:none" viewBox="0 0 70 40">' + SV['stamp'][1] + '</svg>'),
    '<div id="c2f" class="pw" style="left:1345px;top:560px;width:530px;padding:18px 26px;font-size:34px;line-height:1.3;letter-spacing:-1px">'
    '<b style="color:#2FA84F">Faktanya:</b> Monas mulai dibangun tahun 1961.</div>',
    '<div id="c2k" class="tag y" style="left:114px;top:300px">hal penting? cek ulang!</div>',
    rcard('c2c2', '2', 'Info terbaru<br>belum tentu tahu'),
    st('c2cal', 'calendar', 1480, 170, 210),
    '<div id="c2k2" class="tag" style="left:114px;top:300px;font-size:30px">internet dibatasi = ketinggalan</div>',
    rcard('c2c3', '3', 'Nggak benar-benar<br>ngerti'),
    st('c2lt', 'letters', 1610, 600, 200), st('c2mk', 'mask', 1400, 150, 240),
    '<div id="c2k3" class="tag" style="left:114px;top:300px">jago nyusun kata</div>',
    '<div id="c2k4" class="tag y" style="left:114px;top:380px">tapi nggak punya perasaan</div>'), 12)], r"""
 SLAP('#c1a',284.80,-1.5); SLAP('#c1b',285.86,-1); MARK('#c1m',286.62); POP('#c1bt',286.4,10); SHAKE('#c1bt',287.0,-10,3);
 PEEL(['#c1a','#c1b','#c1bt'],287.35);
 POP('#c1h',289.34,-1.5);
 """ + ''.join(f"IN('#c1r{i}',{t},{{x:-60,rotation:-3}},{{x:0,rotation:{(-1) ** i * .8}}},.45,'back.out(2)');" for i, (_, t) in enumerate(cl)) + r"""
 POP('#c1cl',303.28,6); tl.to('#c1cl',{rotation:'+=20',duration:.15,yoyo:true,repeat:5},304.1); TEAR('#c1hw',306.18,-2);
 POP('#c2h',308.60,-1.5); PEEL('#c2h',311.6);
 IN('#c2c1',311.80,{x:-120,rotation:-6},{x:0,rotation:-1},.5,'back.out(1.8)');
 IN('#c2w',314.74,{x:120,rotation:4},{x:0,rotation:1},.5,'back.out(1.6)'); POP('#c2b',316.2,-1);
 STAMP('#c2st',318.98,-12); SHAKE('#c2w',319.33,1.5,3);
 IN('#c2f',320.02,{y:30,rotation:-3},{y:0,rotation:-1},.5,'back.out(1.6)');
 TEAR('#c2k',325.12,-2);
 PEEL(['#c2c1','#c2w','#c2f','#c2k'],326.75);
 IN('#c2c2',326.92,{x:-120,rotation:-6},{x:0,rotation:1},.5,'back.out(1.8)');
 POP('#c2cal',329.78,-4); SHAKE('#c2cal',330.4,4,5); TEAR('#c2k2',331.46,-2);
 PEEL(['#c2c2','#c2cal','#c2k2'],335.3);
 IN('#c2c3',335.46,{x:-120,rotation:-6},{x:0,rotation:-1},.5,'back.out(1.8)');
 POP('#c2lt',338.14,3); POP('#c2mk',338.3,-3); TEAR('#c2k3',340.56,-2);
 tl.to('#c2mk',{x:150,y:140,rotation:24,duration:.6,ease:'power2.inOut'},342.66); TEAR('#c2k4',342.66,-1.5);
"""))

# ======================================================================= BR 347.90 - 357.20  kartu 4 keputusan penting
SEG.append(BR(347.90, 357.20, clip('b7', 347.90, 357.20, J(
    f'<div id="b7c" class="rc ct" style="top:150px;font-size:52px"><b class="n">4</b>{ic("cross",56)} Keputusan penting tetap di <span id="b7m" class="hib" style="padding:0 10px">tangan kamu</span></div>',
    '<style>.hib{background:linear-gradient(transparent 8%,#F4C70F 8% 92%,transparent 92%) no-repeat 0 0/0% 100%}</style>',
    *[f'<div id="b7i{i}" class="pw" style="left:{x}px;top:380px;width:300px;height:330px">{st(f"b7i{i}s", k, 60, 40, 180)}<div class="cap" style="top:250px;font-size:38px">{lab}</div></div>'
      for i, (k, lab, x) in enumerate([('steth', 'Kesehatan', 420), ('coin', 'Keuangan', 810), ('gavel', 'Hukum', 1200)])],
    '<div id="b7t" class="tag y ct" style="top:790px">AI cuma bantu kasih gambaran</div>')), r"""
 cam(348.0,1.03,960,480,9,'sine.inOut');
 IN('#b7c',348.30,{scale:.4,rotation:-6},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'}); HI('#b7m',351.0);
 POP('#b7i0',352.42,-3); POP('#b7i1',353.24,2); POP('#b7i2',353.98,-2); TEAR('#b7t',355.72,-1.5);
""", mid=[('b7m1', 'steth', 50, 160, 110, -6, 348.1, 357.15), ('b7m2', 'gavel', 1752, 820, 120, 6, 348.3, 357.15)]))

# ----------------------------------------------------------------------- TH 357.20 - 373.92  tanya ahlinya + bonus data pribadi
SEG.append(TH(357.20, 373.92, clip('d1', 357.20, 373.92, J(
    '<div id="d1a" class="dk s" style="left:110px;top:150px">Jangan jadikan<br>satu-satunya pegangan</div>',
    f'<div id="d1b" class="kw w" style="left:110px;top:320px;font-size:64px">{ic("steth",60)} Tanya ahlinya</div>',
    f'<div id="d1c" class="kw y" style="left:110px;top:140px;font-size:48px">{ic("lock",48)} Bonus</div>',
    '<div id="d1d" class="dk h" style="left:110px;top:250px;font-size:60px;line-height:1.15">Hati-hati<br><span id="d1m" class="mk">data pribadi</span></div>',
    '<div id="d1e" class="tag" style="left:124px;top:440px">jangan masukin ke AI:</div>',
    *[f'<div id="d1r{i}" class="ck" style="left:110px;top:{520 + i * 80}px;font-size:34px">{ic("cross",40)} {t}</div>' for i, t in enumerate(['Nomor KTP', 'Password', 'Data rahasia kantor'])],
    st('d1l', 'lock', 1490, 170, 190)), 12), r"""
 SLAP('#d1a',358.20,-1.5); POP('#d1b',360.88,-1.5); PEEL(['#d1a','#d1b'],362.9);
 POP('#d1c',363.10,-2); SLAP('#d1d',364.42,-1); MARK('#d1m',364.9); POP('#d1l',365.2,6); SHAKE('#d1l',366.4,-8,5);
 TEAR('#d1e',367.26,-1.5);
 [370.76,371.66,373.16].forEach((t,i)=>IN('#d1r'+i,t,{x:-60,rotation:-3},{x:0,rotation:i%2?.8:-.8},.45,'back.out(2)'));
"""))

# ======================================================================= RANGKUMAN — kartu (BR) 373.92 - 376.75
SEG.append(BR(373.92, 376.75, clip('s5', 373.92, 376.75, J(
    '<div id="s5t" class="kw y ct" style="top:380px;font-size:130px;padding:14px 60px 22px">Rangkuman</div>',
    st('s5i0', 'brain', 470, 640, 150), st('s5i1', 'chat', 885, 660, 150), st('s5i2', 'robot', 1300, 640, 150))), r"""
 cam(373.95,1.04,960,500,2.8,'sine.inOut');
 IN('#s5t',374.0,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'});
 POP('#s5i0',374.3,-6); POP('#s5i1',374.45,4); POP('#s5i2',374.6,6);
""", mid=[('s5m1', 'brain', 50, 160, 120, -6, 374.1, 376.7), ('s5m2', 'robot', 1752, 160, 120, 6, 374.2, 376.7)]))

# ----------------------------------------------------------------------- TH 376.75 - 417.70  rangkuman + penutup/CTA
def sc(id_, top, color, icon, name, txt):
    return (f'<div id="{id_}" class="pw" style="left:90px;top:{top}px;width:500px;height:178px">'
            f'<div class="kw {color}" style="left:22px;top:18px;font-size:40px;padding:4px 22px 8px;border-width:4px">{ic(icon,40)} {name}</div>'
            f'<div style="position:absolute;left:30px;top:98px;width:440px;font:600 28px/1.25 Hira,Poppins,sans-serif;letter-spacing:-1px;white-space:normal">→ {txt}</div></div>')
SEG.append(TH(376.75, 417.70, [clip('e1', 376.75, 399.50, J(
    sc('e1a', 108, 'b', 'brain', 'AI', 'belajar dari banyak contoh'),
    sc('e1b', 300, 'g', 'chat', 'Chatbot', 'diajak ngobrol, ngasih jawaban'),
    sc('e1c', 492, 'o', 'robot', 'AI Agent', 'ngerjain langkah-langkahnya sendiri'),
    '<div id="e1d" class="dk s" style="left:90px;top:694px;font-size:40px;line-height:1.3">AI = <span class="w">alat bantu</span>.<br>Kamu yang<br><span id="e1m" class="mk">pegang kendali</span>.</div>'), 11),
    clip('e2', 399.50, 417.70, J(
    lower('e2lt', '★', 'Penutup'),
    st('e2i0', 'brain', 1430, 170, 130), st('e2i1', 'chat', 1580, 170, 130), st('e2i2', 'robot', 1730, 170, 130),
    '<div id="e2a" class="dk s" style="left:110px;top:150px">Mana yang paling<br>sering kamu pakai?</div>',
    '<div id="e2b" class="tag y" style="left:124px;top:304px">atau belum pernah coba?</div>',
    '<div id="e2c" class="dk h" style="left:110px;top:150px;font-size:60px">Tulis di <span id="e2m" class="mk">komentar</span>!</div>',
    st('e2cm', 'comment', 1460, 330, 170), st('e2dn', 'down', 1660, 470, 100),
    f'<div id="e2lk" class="kw w" style="left:110px;top:300px;font-size:56px">{ic("thumb",56)} Like</div>',
    '<div id="e2sb" class="kw" style="left:110px;top:440px;font-size:56px;background:#1c1b17;color:#F4C70F">Subscribe</div>',
    f'<div id="e2sd" class="kw y" style="left:110px;top:440px;font-size:56px">{ic("check",50)} Subscribed</div>',
    st('e2bl', 'bell', 610, 420, 100), st('e2tp', 'tap', 300, 340, 120),
    f'<div id="e2ch" class="tag" style="left:124px;top:580px">{CHANNEL or "Nama Channel"}</div>'), 12)], r"""
 tl.set('#e1a',{opacity:0},376.75);
 IN('#e1a',377.0,{x:-120,rotation:-5},{x:0,rotation:-1},.5,'back.out(1.6)');
 IN('#e1b',382.0,{x:-120,rotation:-5},{x:0,rotation:1},.5,'back.out(1.6)');
 IN('#e1c',388.14,{x:-120,rotation:-5},{x:0,rotation:-.6},.5,'back.out(1.6)');
 SLAP('#e1d',394.82,-1); MARK('#e1m',397.72);
 PEEL(['#e1a','#e1b','#e1c','#e1d'],399.3);
 TEAR('#e2lt',399.6,0); PEEL('#e2lt',403.4);
 POP('#e2i0',402.58,-6); POP('#e2i1',403.32,4); POP('#e2i2',404.34,6); SLAP('#e2a',405.14,-1.5); TEAR('#e2b',407.0,-2);
 PEEL(['#e2a','#e2b','#e2i0','#e2i1','#e2i2'],409.6);
 SLAP('#e2c',409.80,-1); MARK('#e2m',410.84); POP('#e2cm',410.2,-6); POP('#e2dn',410.5,0);
 tl.fromTo('#e2dn',{y:0},{y:30,duration:.3,yoyo:true,repeat:5,ease:'sine.inOut'},411.0);
 tl.to(['#e2cm','#e2dn'],{opacity:0,duration:.25},413.2);
 POP('#e2lk',413.94,-2); IN('#e2tp',414.0,{x:80,y:60},{x:0,y:0},.25,'power2.out');
 tl.to('#e2lk',{scale:.9,duration:.08,yoyo:true,repeat:1},414.25); tl.to('#e2lk',{backgroundColor:'#2B7FE0',color:'#fff',duration:.1},414.3);
 POP('#e2sb',414.58,1.5); tl.to('#e2tp',{y:140,duration:.25,ease:'power2.inOut'},414.75);
 tl.to('#e2sb',{scale:.9,duration:.08,yoyo:true,repeat:1},415.05); tl.to('#e2sb',{opacity:0,duration:.05},415.3);
 tl.fromTo('#e2sd',{opacity:0,scale:1},{opacity:1,scale:1,duration:.05},415.2); POP('#e2bl',415.3,-10); SHAKE('#e2bl',416.0,-12,5);
 tl.to('#e2tp',{opacity:0,duration:.2},415.6); TEAR('#e2ch',415.64,-1.5);
"""))

# ======================================================================= END SCREEN (BR) 417.70 - D
SEG.append(BR(417.70, D, clip('z1', 417.70, D, J(
    '<div id="z1h" class="dk s" style="left:200px;top:180px">Video berikutnya</div>',
    '<div id="z1v" class="pw" style="left:200px;top:290px;width:800px;height:450px"><div style="position:absolute;inset:26px;border:5px dashed #8B8880;border-radius:14px"></div>'
    f'<div style="position:absolute;left:60px;top:90px;width:680px;font:800 54px/1.15 Hira,Poppins,sans-serif;letter-spacing:-2px">Cara Ngobrol sama <span style="color:#2FA84F">Chatbot</span> Biar Jawabannya Nggak Ngaco</div>{st("z1vc","chat",600,300,110)}</div>',
    '<div id="z1s" style="position:absolute;left:1220px;top:300px;width:420px;height:420px;border-radius:50%;background:#F4F0E4;border:6px dashed #8B8880"></div>',
    '<img id="z1lg" class="lgo" src="assets/logo.jpg" style="left:1330px;top:410px;width:200px;height:200px">',
    '<div id="z1sb" class="kw" style="left:1330px;top:745px;font-size:52px;background:#1c1b17;color:#F4C70F">Subscribe</div>',
    st('z1bl', 'bell', 1660, 735, 90),
    '<div id="z1j" class="dk h ct" style="top:810px;font-size:76px">Sampai <span id="z1m" class="mk">jumpa!</span></div>')), r"""
 cam(417.8,1.02,960,520,9,'sine.inOut');
 SLAP('#z1h',417.85,-1.5); IN('#z1v',418.1,{y:60,rotation:-4},{y:0,rotation:-1},.6,'back.out(1.6)');
 POP('#z1s',418.4,0); POP('#z1lg',418.5,0); POP('#z1sb',418.7,-2); POP('#z1bl',419.0,8); SHAKE('#z1bl',419.8,-10,5);
 SLAP('#z1j',423.20,-1); MARK('#z1m',423.92);
""", mid=[('z1m1', 'brain', 50, 820, 120, -6, 418.0, D), ('z1m2', 'robot', 1752, 160, 120, 6, 418.2, D)]))

# ======================================================================= PUNCH (framing per bagian + jump cut + kata kunci)
M = json.load(open(f'{P}/.vox/master.json'))
REG = [(0, 1.15), (35.6, 1.0), (121.2, 1.15), (126.2, 1.0), (284.4, 1.15), (287.5, 1.0), (308.4, 1.12), (347.9, 1.0)]
def reg(t): return [s for a, s in REG if a <= t + .01][-1]
br = [(s.t0, s.t1) for s in SEG if s.kind == 'br']
inbr = lambda t: any(a - .05 <= t <= b + .05 for a, b in br)
ths = [round(s.t0, 2) for s in SEG if s.kind == 'th']
hard = sorted(set(ths + [a for a, _ in REG]))
PUNCH = [(t, reg(t), 0) for t in hard if t in ths]          # masuk dari robekan: settle otomatis
PUNCH += [(round(t - .45, 2), reg(t), 1.1) for t in hard if not inbr(t) and t not in ths]   # close-up <-> wide: zoom halus, bukan loncat
for t, s, back in [(32.48, 1.3, 0), (279.70, 1.25, 0)]:   # "zoom cepat" yang diminta naskah
    PUNCH.append((t, s, .3))
    if back: PUNCH.append((t + back, reg(t), .8))
PUNCH.sort()

# ======================================================================= SFX
SFX = []
def add(n, *ts):
    for i, t in enumerate(ts): SFX.append((n[i % len(n)] if isinstance(n, list) else n, t))
paper, felt, mc = ['paper-spread', 'paper-spread-2'], ['felt-pen', 'felt-pen-2'], ['mouse-click', 'mouse-click-2']
# hook
add('pop', 3.32, 15.78, 19.52); add('whoosh-short', 4.62, 5.40, 7.48); add('pop', 10.0); add('pop', 21.0); add('slowdown', 21.6)
add(paper, 26.6, 28.7); add(felt, 29.85, 31.98); add('pop', 30.6); add('whoosh-short', 32.38)
# intro
add('bass-drop', 38.75); add(felt, 39.2); add('pop', 39.1, 39.4); add(paper, 41.8)
add('pop', 42.14, 45.46, 51.56); add('click-soft', 49.5); add(felt, 59.04); add(paper, 60.04, 63.36); add(felt, 63.9)
# segmen 1
add('bass-drop', 65.5); add(paper, 68.05); add(felt, 71.6); add('pop', 69.9); add(paper, 72.9); add('buzz', 73.42); add(felt, 73.42)
add('pop', 76.26, 77.66, 79.20); add('click-soft', 75.1)
add(paper, 80.6, 83.1); add(felt, 83.4); add('pop', 81.86)
add('pop', 85.98); add('ding-kecil', 87.96)
add(paper, 89.6); add('pop', 92.34, 95.5); add('click-soft', 98.34, 99.68, 101.08); add(paper, 102.25)
add('whoosh-short', 104.3); add(mc, 108.68, 109.04, 109.46); add(felt, 111.46); add('whoosh-short', 112.86); add('pop', 116.48); add(felt, 118.6)
add('ding-kecil', 119.70); add(paper, 122.36); add('click-soft', 125.4)
add('whoosh-short', 126.2); add('whoosh-short', 129.32); add('notification', 129.85); add('pop', 129.96); add(mc, 132.32, 132.56, 132.8, 133.0)
add('pop', 136.2); add('typing', 138.65); add('pop', 141.54, 141.9, 142.25); add('ding-kecil', 142.94)
add(paper, 145.7); add('pop', 146.6); add(felt, 147.3); add('buzz', 147.4); add('pop', 149.34)
add(paper, 153.3); add('pop', 153.5, 157.6); add('click-soft', 156.24)
# segmen 2
add('bass-drop', 159.25); add('click-soft', 162.72); add(paper, 165.3); add('pop', 165.36, 166.44); add(paper, 168.3)
add('click-soft', 170.26, 171.28, 172.10)
add(paper, 174.6); add(mc, 176.6, 176.9, 177.2, 177.5); add(felt, 177.18); add('ding-kecil', 177.9)
add(paper, 179.02); add('click-soft', 180.70, 181.98, 183.02); add('pop', 185.18)
add('whoosh-short', 185.6); add('typing', 187.9, 189.4, 193.0, 194.4); add('click-soft', 196.3)
add('pop', 197.62, 198.1, 198.95, 199.8, 200.7); add('whoosh-short', 201.3); add(felt, 201.6); add('pop', 206.4)
add('whoosh-short', 208.2); add('pop', 209.06, 210.12, 211.66); add(paper, 212.08); add('ding-serius', 213.06)
# segmen 3
add('bass-drop', 217.25); add('pop', 219.28, 221.04); add('click-soft', 222.64)
add(paper, 224.55); add('pop', 224.70, 226.16, 227.80, 229.72, 231.38); add('ding-kecil', 232.6)
add('pop', 234.24); add('click-soft', 236.36); add(paper, 238.2); add(felt, 239.5)
add('whoosh-short', 241.2); add('typing', 243.7, 245.2, 246.7, 249.3)
for tx, a, b in steps: add('click-soft', b)
add('pop', 256.38, 256.95, 257.54); add('chime', 263.7); add(mc, 264.0, 264.35, 264.7)
add('slowdown', 267.25); add('error', 267.6); add(paper, 267.75); add(paper, 273.3, 275.1); add(felt, 276.6); add('pop', 274.2, 277.4)
add('whoosh-short', 279.4); add('ding-serius', 279.6)
# segmen 4
add('bass-drop', 280.95); add(paper, 284.8, 285.86); add(felt, 286.62); add('pop', 289.34)
add('ding-kecil', *[t for _, t in cl]); add('pop', 303.28); add('click-soft', 306.18)
add('buzz', 308.6); add('buzz', 311.8); add('whoosh-short', 314.7); add('pop', 316.2); add('crash', 318.98); add('ding-kecil', 320.02)
add('click-soft', 325.12); add('buzz', 326.92); add('pop', 329.78); add('click-soft', 331.46)
add('buzz', 335.46); add('pop', 338.14, 338.3); add('click-soft', 340.56); add('whoosh-short', 342.6)
add('buzz', 348.3); add(felt, 351.0); add('pop', 352.42, 353.24, 353.98); add('click-soft', 355.72)
add(paper, 358.2); add('pop', 360.88); add('pop', 363.1); add(paper, 364.42); add(felt, 364.9); add('pop', 365.2)
add('click-soft', 367.26); add('buzz', 370.76, 371.66, 373.16)
# rangkuman & penutup
add('bass-drop', 374.0); add('pop', 374.3, 374.6)
add('whoosh-short', 377.0, 382.0, 388.14); add('ding-kecil', 377.3, 382.3, 388.4); add(paper, 394.82); add(felt, 397.72)
add('click-soft', 399.6); add('pop', 402.58, 403.32, 404.34); add(paper, 405.14); add('click-soft', 407.0)
add(paper, 409.8); add(felt, 410.84); add('pop', 410.2)
add('pop', 413.94); add('mouse-click', 414.25); add('pop', 414.58); add('mouse-click-2', 415.05); add('ding-kecil', 415.3)
add(paper, 417.85); add('pop', 418.4, 418.7); add(paper, 423.2); add('chime', 423.92)

CHAPTERS = {'labels': ['① AI itu apa?', '② Chatbot', '③ AI Agent', '④ Bisa & belum', '⑤ Rangkuman'],
            'start': 65.3, 'active': [(65.3, 0), (159.0, 1), (217.05, 2), (280.72, 3), (373.92, 4)]}

TG = {k: v + 3.5 for k, v in voxlib.TGT.items()}; TG.update({"typing": -26, "notification": -25, "error": -22, "sparkle": -24})
build(P, SEG, D, VD, sfx=SFX, punch=PUNCH, chapters=CHAPTERS, face="950px 420px", sfx_targets=TG, base=1.0)
add_logo(P, D)
add_bgm(P, f"{P}/assets/bgm/704a9edb.wav", D, end_t=417.7)
add_shift(P, SHIFT)

print('build + logo + musik + geser kamera selesai')

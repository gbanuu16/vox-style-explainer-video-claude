#!/usr/bin/env python3
"""WORKED EXAMPLE (lolos QA + audit ketat + dirender, 2026-11-28): explainer struktur data 4 menit, 9 scene, 14 segmen.
HANYA TEKNIK — isi layar (angka, istilah, warna) selalu dari naskah proyek baru. Nama channel & logo KOSONG secara default.
Yang ditunjukkan di sini (lihat references/motion.md):
- teks kinetic per kata (plate/SLAPW), stiker yang selalu hidup (stk -> ALIVE), DROP/SPIN/GROW/BURST bintang
- ilustrasi bergerak di kolom aman samping pemateri (kartu EKG, kaca pembesar menyusuri array, grafik yang menggambar sendiri,
  conveyor antrean) — bukan stiker diam
- SPLIT panjang untuk demo algoritma langkah-demi-langkah sambil pemateri bicara: papan gelap di panel kanan, tree + array
  sinkron, "magic move" (angka terbang dari antrean ke slot lalu turun ke array), tukar posisi melengkung, counter ROLL,
  ring + garis putih untuk "dibandingkan", teks langkah, total ditahan >= 1.5 dtk
- B-roll yang tidak diam: antrean berjalan (conveyor), node meluncur, hitung 1->N bersama tangga, kamera bergerak terus
- transisi TH<->BR dari FILE pengguna (scripts/transition.sh + use_file_transition/add_file_transition)
Jalankan: python3 .vox/beats.py
"""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/.claude/skills/vox-talkinghead-edit/scripts'))
from voxlib import *
import voxlib
from voxextra import install, ui, sp, lower, add_shift, add_logo, add_bgm
from voxmotion import *
install(); install_motion()

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANNEL = ''             # nama channel — KOSONG; isi hanya dari pengguna untuk proyek ini
LOGO = next((f'assets/{f}' for f in ('logo.png', 'logo.jpg') if os.path.exists(f'{P}/assets/{f}')), None)   # init.sh <proyek> <logo>
M = json.load(open(f'{P}/.vox/master.json'))
Z = json.load(open(f'{P}/.vox/zones.json'))
VD = M['VD']
D = round(VD + 2.0, 2)

SEG, SHIFT = [], []
SFX = []
def add(n, *ts):
    for k, t in enumerate(ts): SFX.append((n[k % len(n)] if isinstance(n, list) else n, round(t, 2)))
paper, felt, mc = ['paper-spread', 'paper-spread-2'], ['felt-pen', 'felt-pen-2'], ['mouse-click', 'mouse-click-2']

# ================================================================== SCENE 1 — HOOK  TH 0–2.4
L = []
h = [plate('h1a', 'Masih ingat/video *Queue*?', 70, 160, 'dk h', 64, 1.15),
     stk(L, 'h1r', 'rewind', 1450, 190, 170, .35, 2.0, 7, 'SPIN'),
     stk(L, 'h1q', 'q', 1660, 410, 110, 1.05, 2.0, -8, 'DROP')]
SEG.append(TH(0, 2.4, clip('h1', 0, 2.4, J(*h), 10), J(" SLAPW('h1a',.12); MARK('#h1am',1.4);", *L)))
add(paper, .12); add('whoosh-short', .35); add('pop', 1.05); add(felt, 1.4)

# ================================================================== BR 2.4–7.3  kilas balik FIFO (antrean berjalan)
QX = [600 + i * 165 for i in range(4)]
L = []
h = ['<div id="b1bd" class="board" style="left:240px;top:250px;width:1440px;height:470px"></div>',
     plate('b1t', '{ic:rewind:50} Kilas balik: video Queue', None, 128),
     '<div id="b1k" class="tag y" style="left:290px;top:290px">keluar ←</div>',
     '<div id="b1i" class="tag" style="left:1430px;top:290px">← masuk</div>',
     edges('b1bl', [((420, 580), (1500, 580))], color="#8A877F", w=8, cls='dsh')]
ENT = {1: 0, 2: 1, 3: 2, 4: 3, 5: 3, 6: 3}
h += [f'<div id="b1q{i}" class="sl" style="position:absolute;left:{QX[ENT[i]]}px;top:420px;width:130px;height:130px;font-size:64px">{i}</div>' for i in range(1, 7)]
h += ['<div id="b1hl" class="ringb" style="left:584px;top:404px;width:162px;height:162px"></div>',
      '<div id="b1c" class="tag" style="left:560px;top:620px;font-size:30px">nomor = urutan datang</div>',
      plate('b1f', '*FIFO* _First_ _In,_ _First_ _Out_', None, 770, 'dk h', 80),
      stk(L, 'b1ar', 'fifo', 1520, 800, 170, 6.6, 7.3, 4, 'SPIN')]
js = r"""
 cam(2.45,1.04,960,470,4.6,'sine.inOut'); IN('#b1bd',2.45,{y:40},{y:0},.6); SLAPW('b1t',2.5);
 DASH('#b1bl-0',2.55); tl.to('#b1bl-0',{strokeDashoffset:-2.6,duration:4.7,ease:'none'},2.6);
 [1,2,3,4].forEach((i,k)=>IN('#b1q'+i,2.6+k*.12,{x:760,rotation:12},{x:0,rotation:0},.7,'expo.out'));
 POP('#b1i',2.85,2); TEAR('#b1c',3.0,-1); RING('#b1hl',3.1,1.0); BUMP('#b1q1',3.15);
 POP('#b1k',4.15,-2);
 tl.to('#b1q1',{x:-330,opacity:0,rotation:-14,duration:.5,ease:'power2.in'},4.3);
 tl.to(['#b1q2','#b1q3','#b1q4'],{x:-165,duration:.45,ease:'back.out(1.6)',stagger:.05},4.6);
 IN('#b1q5',4.9,{x:760,rotation:12},{x:0,rotation:0},.6,'expo.out');
 tl.to('#b1q2',{x:-495,opacity:0,rotation:-14,duration:.5,ease:'power2.in'},5.55);
 tl.to(['#b1q3','#b1q4'],{x:-330,duration:.45,ease:'back.out(1.6)',stagger:.05},5.85); tl.to('#b1q5',{x:-165,duration:.45,ease:'back.out(1.6)'},5.95);
 IN('#b1q6',6.1,{x:760,rotation:12},{x:0,rotation:0},.6,'expo.out');
 SLAPW('b1f',6.3,-1); MARK('#b1fm',6.6);
"""
SEG.append(BR(2.4, 7.3, clip('b1', 2.4, 7.3, J(*h)), J(js, *L),
   mid=[('b1m1', 'rewind', 50, 170, 110, -6, 2.5, 7.25), ('b1m2', 'play', 1760, 830, 110, 6, 2.7, 7.25), ('b1m3', 'fifo', 60, 820, 120, 4, 3.0, 7.25)]))
add(paper, 2.5); add('whoosh-short', 2.6); add(mc, 2.6, 2.72, 2.84, 2.96); add('click-soft', 3.1); add('pop', 4.15)
add('whoosh-short', 4.3, 4.9, 5.55, 6.1); add(paper, 6.3); add(felt, 6.6); add('pop', 6.6)

# ================================================================== TH 7.3–17.2  UGD + Priority Queue
PX = [172, 260, 348, 436]
L = []
ecg = ('<div id="h2ecg" class="pw" style="left:1440px;top:160px;width:420px;height:230px">'
       '<div class="tag" style="left:22px;top:18px;font-size:28px;background:#E4372B;color:#fff">darurat!</div>'
       '<svg class="dr" style="width:420px;height:230px" viewBox="0 0 420 230"><path id="h2ecgp" pathLength="1" stroke="#E4372B" stroke-width="7" d="M20 150H120L145 95L175 205L205 60L235 175L255 150H400"/></svg></div>')
h = [plate('h2a', '{ic:hosp:46} Tapi di *UGD*…', 70, 150),
     stk(L, 'h2h', 'hosp', 50, 340, 100, 8.42, 13.5, -4, 'DROP', 4, 0),
     *[stk(L, f'h2p{i}', ['person', 'personb', 'persong', 'personk'][i], x, 330, 78, round(8.6 + i * .1, 2), 10.85, 0, 'DROP', 5, 0) for i, x in enumerate(PX)],
     st('h2amb', 'amb', 420, 245, 110), ecg,
     stk(L, 'h2hr', 'heart', 1480, 430, 100, 9.4, 13.5, -6, 'POP', 5, 0),
     plate('h2b', 'Yang paling penting,/*duluan!*', 70, 520, 'dk s', 42, 1.25),
     '<div id="h2c" class="tag y" style="left:80px;top:670px;font-size:30px">walau baru datang</div>',
     stk(L, 'h2bo', 'bolt', 1660, 450, 100, 11.7, 13.5, 8, 'SPIN')]
h2x = [plate('h2d', '*Priority*/Queue', 70, 170, 'dk h', 84, 1.12),
       stk(L, 'h2cr', 'crown', 1470, 200, 180, 15.9, 17.2, 6, 'DROP'),
       *stars('h2s', [(1420, 420), (1700, 150), (1600, 560), (1790, 340)]),
       stk(L, 'h2b2', 'bolt', 1450, 440, 100, 15.95, 17.2, -8, 'SPIN')]
js = r"""
 SLAPW('h2a',7.85); MARK('#h2am',8.42);
 IN('#h2ecg',8.9,{x:120,rotation:5},{x:0,rotation:1.5},.6,'back.out(1.4)');
 tl.fromTo('#h2ecgp',{strokeDasharray:1,strokeDashoffset:1,opacity:1},{strokeDashoffset:-1,duration:1.3,ease:'none',repeat:3},9.2);
 tl.fromTo('#h2hr',{scale:1},{scale:1.18,duration:.22,yoyo:true,repeat:11,ease:'power2.out'},10.0);
 POP('#h2amb',9.75,4); tl.fromTo('#h2amb',{rotation:4},{rotation:-4,duration:.08,yoyo:true,repeat:7},10.2);
 tl.to(['#h2p3','#h2amb'],{x:-264,duration:.7,ease:'power3.inOut'},10.9);
 tl.to(['#h2p3','#h2amb'],{y:-28,duration:.35,ease:'power2.out',yoyo:true,repeat:1},10.9);
 tl.to(['#h2p0','#h2p1','#h2p2'],{x:88,duration:.5,ease:'back.out(1.6)',stagger:.06},11.05);
 BUMP('#h2p3',11.7,1.2);
 SLAPW('h2b',11.6,-1); MARK('#h2bm',12.0); TEAR('#h2c',12.3,-1);
 PEEL(['#h2a','#h2h','#h2p0','#h2p1','#h2p2','#h2p3','#h2amb','#h2ecg','#h2hr','#h2b','#h2c','#h2bo'],13.5);
 SLAPW('h2d',15.85,-1); MARK('#h2dm',16.1);
""" + burst('h2s', 4, 16.25)
SEG.append(TH(7.3, 17.2, [clip('h2', 7.3, 13.8, J(*h), 10), clip('h2x', 13.7, 17.2, J(*h2x), 11)], J(js, *L)))
add(paper, 7.85); add(felt, 8.42); add('pop', 8.42); add(mc, 8.6, 8.7, 8.8, 8.9); add('whoosh-short', 8.9); add('ping', 9.3)
add('notification', 9.75); add('whoosh-short', 10.9); add('pop', 11.7); add(paper, 11.6); add(felt, 12.0); add(paper, 12.3)
add('ding-kecil', 15.85); add(felt, 16.1); add('pop', 15.9); add('sparkle', 16.25)

# ================================================================== BR 17.2–27.75  judul + Bukan FIFO
L = []
h = [plate('b2a', 'struktur data biar antrean ini _cepat_…', None, 200, 'dk s', 42),
     '<div id="b2pq" class="tag y ct" style="top:330px;font-size:32px">Priority Queue = antrean yang keluarnya berdasarkan prioritas</div>',
     '<div id="b2b" class="dk h ct" style="top:330px;font-size:170px;padding:16px 70px 26px"><span id="b2bm" class="mk">Heap</span></div>',
     plate('b2c', '&amp; Priority Queue', None, 590, 'dk h', 84),
     st('b2t', 'tree', 300, 380, 200), stk(L, 'b2bo', 'bolt', 1450, 400, 170, 20.85, 22.95, 6, 'SPIN'),
     *stars('b2s', [(480, 300), (1420, 300), (430, 700), (1460, 700), (1250, 790)], 54),
     '<div id="b2L" class="pw" style="left:250px;top:300px;width:660px;height:400px">'
     '<div class="tag" style="left:30px;top:26px">Queue biasa</div>'
     + ''.join(f'<i id="b2L{i}" class="sl" style="position:absolute;left:{70+i*135}px;top:155px;width:110px;height:110px;font-size:56px">{v}</i>' for i, v in enumerate([1, 2, 3, 4]))
     + '<div class="cap" style="top:300px;font-size:36px">keluar sesuai urutan masuk</div></div>',
     path('b2x', 'M280 330C460 420 700 560 900 690', w=12),
     path('b2x2', 'M890 330C700 440 470 560 270 690', w=12),
     '<div id="b2R" class="pw" style="left:1010px;top:300px;width:660px;height:400px">'
     '<div class="tag y" style="left:30px;top:26px">Priority Queue</div>'
     + ''.join(f'<i id="b2R{i}" class="sl" style="position:absolute;left:{70+i*135}px;top:155px;width:110px;height:110px;font-size:56px">{v}</i>' for i, v in enumerate([3, 1, 4, 2]))
     + st('b2crn', 'crown', 225, 96, 70)
     + '<div class="cap" style="top:300px;font-size:36px">keluar sesuai <b id="b2Rh" class="hi">prioritas</b></div></div>',
     plate('b2d', 'Bukan *FIFO* {ic:cross:44}', 280, 770),
     plate('b2e', 'Tapi… berdasarkan Prioritas {ic:bolt:44}', 1010, 770, 'dk s', 40)]
js = r"""
 cam(17.25,1.03,960,400,3.4,'sine.inOut');
 TEAR('#b2pq',17.4,-1); SLAPW('b2a',17.7,-1); PEEL('#b2pq',20.8);
 cam(20.8,1.05,960,500,1.4,'sine.inOut');
 IN('#b2b',21.0,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'}); MARK('#b2bm',21.35);
 SLAPW('b2c',21.25,1); GROW('#b2t',21.1); tl.fromTo('#b2t',{rotation:-4},{rotation:4,duration:.9,yoyo:true,repeat:1,ease:'sine.inOut'},21.9);
 PEEL(['#b2a','#b2b','#b2c','#b2t','#b2bo'],22.95); cam(22.9,1.0,960,540,.6);
 IN('#b2L',23.3,{x:-160,rotation:-6},{x:0,rotation:-1.5},.7,'back.out(1.4)');
 [0,1,2,3].forEach(i=>IN('#b2L'+i,23.5+i*.08,{y:-60},{y:0},.5,'bounce.out'));
 tl.to('#b2L0',{x:-50,opacity:.25,duration:.4,ease:'power2.in'},24.0);
 DRAW('#b2x',24.44,.3); DRAW('#b2x2',24.62,.3); SLAPW('b2d',24.7,-2); SHAKE('#b2L',24.5,2,5);
 IN('#b2R',25.8,{x:160,rotation:6},{x:0,rotation:1.5},.7,'back.out(1.4)');
 [0,1,2,3].forEach(i=>IN('#b2R'+i,26.0+i*.08,{y:-60},{y:0},.5,'bounce.out'));
 tl.to('#b2R1',{y:-24,duration:.3,ease:'back.out(2)'},26.4); DROP('#b2crn',26.4,-6);
 SLAPW('b2e',26.2,-1); HI('#b2Rh',26.95);
""" + burst('b2s', 5, 21.1)
SEG.append(BR(17.2, 27.75, clip('b2', 17.2, 27.75, J(*h)), J(js, *L),
   mid=[('b2m1', 'crown', 50, 160, 110, -8, 17.4, 27.7), ('b2m2', 'tree', 1760, 560, 120, 6, 17.6, 27.7), ('b2m3', 'hosp', 60, 860, 100, 5, 23.3, 27.7)]))
add(paper, 17.4, 17.7); add('pop', 20.85); add('bass-drop', 21.0); add(felt, 21.35); add(paper, 21.25); add('sparkle', 21.1)
add('whoosh-short', 23.3); add(mc, 23.5, 23.58, 23.66, 23.74); add('whoosh-short', 24.0); add(felt, 24.44, 24.62); add('buzz', 24.5); add(paper, 24.7)
add('whoosh-short', 25.8); add(mc, 26.0, 26.08, 26.16, 26.24); add('pop', 26.4); add('ding-kecil', 26.2); add(felt, 26.95)

# ================================================================== TH 27.75–47.7  angka / array O(n) / Heap
NXS = [110, 205, 300, 395, 490]
L = []
arr = ''.join(f'<i id="h3x{i}" class="sl" style="position:absolute;left:{i*92}px;top:0;width:80px;height:80px;font-size:42px">{v}</i>'
              f'<div class="idx" style="left:{i*92}px;top:88px;width:80px;color:#F4F0E4;text-shadow:1px 2px 2px rgba(0,0,0,.6)">{i}</div>' for i, v in enumerate([5, 2, 4, 1, 3]))
ha = [plate('h3a', 'Angka lebih kecil/= lebih *mendesak*', 70, 150, 'dk s', 46, 1.25),
      *[nd2(f'h3n{v}', NXS[i], 470, v, d=82) for i, v in enumerate([5, 2, 4, 1, 3])],
      st('h3cr', 'crown', 357, 340, 76),
      '<div id="h3t" class="tag y" style="left:80px;top:545px;font-size:30px">1 = paling prioritas</div>',
      stk(L, 'h3cl', 'clock', 1470, 200, 150, 29.2, 30.95, 6, 'POP')]
hb = [plate('h3c', 'Kalau pakai _array_ _biasa_…', 70, 150, 'dk s', 42),
      f'<div id="h3arr" style="position:absolute;left:70px;top:290px;width:450px;height:130px">{arr}'
      '<div id="h3hl" class="ringb" style="left:-10px;top:-10px;width:100px;height:100px"></div></div>',
      st('h3mg', 'mag', 80, 432, 84),
      '<div id="h3d" class="tag" style="left:80px;top:520px;font-size:30px">cek satu-satu…</div>',
      '<div id="h3o" class="ch yl" style="left:80px;top:595px"><i></i>O(n) <small>cek semua</small></div>',
      stk(L, 'h3sd', 'sad', 1650, 430, 110, 38.0, 40.35, 8, 'DROP'),
      stk(L, 'h3sl', 'clock', 1470, 200, 150, 37.0, 40.35, -5, 'POP')]
hc = [plate('h3e', 'Butuh struktur data/yang lebih *pintar* {ic:bulb:44}', 70, 150, 'dk s', 42, 1.25),
      '<div id="h3f" class="dk h" style="left:70px;top:330px;font-size:120px;padding:14px 50px 22px">Heap</div>',
      '<div id="h3g" class="tag y" style="left:80px;top:530px;font-size:28px">pohon binary + 2 aturan</div>',
      st('h3tr', 'tree', 1450, 150, 210), *stars('h3s', [(1700, 160), (1720, 330), (1680, 620)]),
      f'<div id="h3r1" class="ck" style="left:1440px;top:430px;font-size:32px">{ic("box3",40)} ① Aturan bentuk</div>',
      f'<div id="h3r2" class="ck" style="left:1440px;top:520px;font-size:32px">{ic("scale",40)} ② Aturan nilai</div>']
js = r"""
 SLAPW('h3a',28.9); MARK('#h3am',30.74);
 ['#h3n5','#h3n2','#h3n4','#h3n1','#h3n3'].forEach((e,i)=>DROP(e,29.0+i*.1,0));
 tl.to('#h3n1',{y:-22,duration:.25,ease:'power2.out',yoyo:true,repeat:1},29.75); RING('#h3n1r',29.7,1.2);
 DROP('#h3cr',29.95,-6); TEAR('#h3t',30.3,-1);
 PEEL(['#h3a','#h3n5','#h3n2','#h3n4','#h3n1','#h3n3','#h3cr','#h3t','#h3cl'],30.95);
 SLAPW('h3c',33.6); [0,1,2,3,4].forEach(i=>IN('#h3x'+i,33.9+i*.08,{y:-70,rotation:-10},{y:0,rotation:0},.55,'bounce.out'));
 IN('#h3arr',33.9,{x:0},{x:0},.1);
 POP('#h3mg',35.1,-10); RING('#h3hl',35.3,0);
 [35.74,36.14,36.54,36.9].forEach((t,i)=>{tl.to('#h3hl',{x:92*(i+1),duration:.2,ease:'back.out(2)'},t);tl.to('#h3mg',{x:92*(i+1),duration:.24,ease:'power2.out'},t);BUMP('#h3x'+(i+1),t+.05,1.12)});
 BUMP('#h3x0',35.35,1.12); tl.to(['#h3hl'],{opacity:0,duration:.2},37.5);
 TEAR('#h3d',35.4,-1);
 POP('#h3o',37.7,-2); SHAKE('#h3o',38.3,-2,5);
 PEEL(['#h3c','#h3arr','#h3mg','#h3d','#h3o','#h3sd','#h3sl'],40.35);
 SLAPW('h3e',40.7,-1); MARK('#h3em',42.38);
 IN('#h3f',43.02,{scale:.3,rotation:-8},{scale:1,rotation:-1.5,duration:.6,ease:'back.out(1.8)'});
 GROW('#h3tr',43.1); ALIVE('#h3tr',44.0,47.1,0,6,3);
 TEAR('#h3g',45.0,-1.5);
 IN('#h3r1',45.4,{x:80,rotation:4},{x:0,rotation:1},.5,'back.out(2)'); IN('#h3r2',45.75,{x:80,rotation:4},{x:0,rotation:-1},.5,'back.out(2)');
""" + burst('h3s', 3, 43.3)
SEG.append(TH(27.75, 47.7, [clip('h3', 27.75, 31.15, J(*ha), 10), clip('h3b', 31.15, 40.6, J(*hb), 11), clip('h3c2', 40.6, 47.7, J(*hc), 12)], J(js, *L)))
add(paper, 28.9); add(mc, 29.0, 29.1, 29.2, 29.3, 29.4); add('click-soft', 29.7); add('pop', 29.95); add(felt, 30.74); add(paper, 30.3)
add(paper, 33.6); add(mc, 33.9, 33.98, 34.06, 34.14, 34.22); add('pop', 35.1); add('click-soft', 35.35, 35.74, 36.14, 36.54, 36.9)
add('slowdown', 38.0); add('ding-kecil', 37.7); add('buzz', 38.3)
add(paper, 40.7); add(felt, 42.38); add('bass-drop', 43.02); add('sparkle', 43.3); add(paper, 45.0); add('pop', 45.4, 45.75)

# ================================================================== BR 47.7–58.86  complete binary tree
T3 = [(960, 330), (660, 510), (1260, 510), (510, 690), (810, 690), (1110, 690), (1410, 690)]
E3 = {0: (T3[0], T3[1]), 1: (T3[0], T3[2]), 2: (T3[1], T3[3]), 3: (T3[1], T3[4]), 4: (T3[2], T3[5]), 5: (T3[2], T3[6])}
h = ['<div id="b3bd" class="board" style="left:200px;top:230px;width:1520px;height:800px"></div>',
     plate('b3a', '{ic:box3:50} ① Aturan *bentuk*', 220, 128), lines('b3e', E3, color="#8A877F")]
h += [slot(f'b3s{i}slt', x, y, 110) for i, (x, y) in enumerate(T3)]
h += [nd2(f'b3n{i}', x, y, '', d=110) for i, (x, y) in enumerate(T3[:5])]
h += [f'<div id="b3l{i}" class="tag" style="left:250px;top:{y-24}px;font-size:28px;padding:0 12px">Level {i+1}</div>' for i, y in enumerate([330, 510, 690])]
h += [st('b3c0', 'check', 1440, 290, 70), st('b3c1', 'check', 1440, 470, 70),
      path('b3ar', 'M450 785C600 812 760 812 870 786', w=7),
      '<div id="b3k" class="tag y" style="left:900px;top:765px;font-size:30px">diisi kiri → kanan</div>',
      '<div id="b3h" class="kw b ct" style="top:815px;font-size:58px">Complete Binary Tree</div>',
      '<div id="b3p" class="tag ct" style="top:960px;font-size:28px">penuh tiap level, baris bawah diisi dari kiri</div>',
      *stars('b3st', [(330, 860), (1540, 850), (1600, 950)], 44)]
js = r"""
 IN('#b3bd',47.75,{y:40},{y:0},.6); SLAPW('b3a',48.84); MARK('#b3am',49.2);
 cam(47.8,1.03,960,520,1.5,'sine.inOut');
 [0,1,2,3,4,5,6].forEach(i=>POP('#b3s'+i+'slt',47.95+i*.06,0)); [0,1,2,3,4,5].forEach(i=>DASH('#b3e'+i,48.2+i*.05));
 IN('#b3l0',50.3,{x:-60},{x:0,rotation:-2},.45,'back.out(2)'); DROP('#b3n0',50.42,0);
 IN('#b3l1',51.2,{x:-60},{x:0,rotation:-2},.45,'back.out(2)'); DROP('#b3n1',51.3,0); DROP('#b3n2',51.45,0);
 SPIN('#b3c0',51.7,6); SPIN('#b3c1',51.9,-6);
 cam(52.6,1.03,760,640,.9);
 IN('#b3l2',52.85,{x:-60},{x:0,rotation:-2},.45,'back.out(2)'); tl.fromTo('#b3l2',{scale:1},{scale:1.18,duration:.2,yoyo:true,repeat:3},53.4);
 DROP('#b3n3',54.6,0); DROP('#b3n4',55.14,0); DRAW('#b3ar',55.2,.5); TEAR('#b3k',55.55,-1);
 tl.fromTo(['#b3s5slt','#b3s6slt'],{scale:1},{scale:1.12,duration:.25,yoyo:true,repeat:3},55.9);
 cam(56.6,1.0,960,540,.8);
 IN('#b3h',57.36,{scale:.4,rotation:-6},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'}); TEAR('#b3p',57.9,-1);
 tl.fromTo(['#b3n0','#b3n1','#b3n2','#b3n3','#b3n4'],{scale:1},{scale:1.12,duration:.18,yoyo:true,repeat:1,stagger:.07},57.5);
""" + burst('b3st', 3, 57.4)
SEG.append(BR(47.7, 58.86, clip('b3', 47.7, 58.86, J(*h)), js,
   mid=[('b3m1', 'minitree', 50, 480, 120, -6, 47.9, 58.8), ('b3m2', 'ruler', 1770, 300, 70, 5, 48.5, 58.8), ('b3m3', 'check', 1750, 800, 100, 6, 57.4, 58.8)]))
add(paper, 48.84); add(felt, 49.2); add(mc, 47.95, 48.1, 48.25, 48.4); add('pop', 50.42); add(paper, 50.3, 51.2); add('pop', 51.3, 51.45)
add('ding-kecil', 51.8); add(paper, 52.85); add('click-soft', 53.4); add('pop', 54.6, 55.14); add(felt, 55.2); add(paper, 55.55)
add('ding-serius', 57.36); add('sparkle', 57.4); add('click-soft', 57.9)

# ================================================================== TH 58.86–159.35  aturan nilai + BST vs Heap + SPLIT Scene 4/5
def mini(p, vals, w):
    c = [(w / 2, 150), (w / 2 - 115, 300), (w / 2 + 115, 300)]
    return (f'<svg class="dr" style="width:{w}px;height:420px" viewBox="0 0 {w} 420">'
            + ''.join(f'<path id="{p}e{i}" pathLength="1" stroke="#6E6A62" stroke-width="7" d="M{c[0][0]:.0f} {c[0][1]}L{c[i][0]:.0f} {c[i][1]}"/>' for i in (1, 2))
            + '</svg>' + ''.join(nd2(f'{p}n{i}', x, y, v, d=96) for i, ((x, y), v) in enumerate(zip(c, vals))))

OX, OY = 1075, 96
S = [(430, 250), (230, 410), (630, 410), (130, 570), (330, 570)]
PAR = {1: 0, 2: 0, 3: 1, 4: 1}
CX = [126 + i * 120 for i in range(5)]
QPOS = {v: (368 + i * 92, 62) for i, v in enumerate([5, 2, 4, 1, 3])}
js4, ARROWS, STK, STEPS = [], [], [], []
def J4(s): js4.append(s)
ent, pos = {}, {}
def edge_id(c): return f's4e{c}'
def ring(v, t, hold): J4(f"RING('#s4n{v}r',{t},{hold}); BUMP('#s4n{v}',{t},1.08);")
def hil(c, t, hold):
    J4(f"tl.to('#{edge_id(c)}',{{stroke:'#ffffff',strokeWidth:13,duration:.2}},{t}); tl.to('#{edge_id(c)}',{{stroke:'#8A877F',strokeWidth:7,duration:.25}},{round(t+hold,2)});")
def mv(v, slot_, t, d=.7, bulge=0, arcy=0):
    dx, dy = S[slot_][0] - S[ent[v]][0], S[slot_][1] - S[ent[v]][1]
    px, py = S[pos[v]][0] - S[ent[v]][0], S[pos[v]][1] - S[ent[v]][1]
    h = d / 2
    J4(f"tl.to('#s4n{v}',{{x:{(px+dx)/2+bulge:.0f},duration:{h},ease:'sine.out'}},{t}); tl.to('#s4n{v}',{{x:{dx},duration:{h},ease:'sine.in'}},{round(t+h,2)});"
       f" tl.to('#s4n{v}',{{y:{dy},duration:{d},ease:'power2.inOut'}},{t});")
    tx = CX[slot_] - CX[ent[v]]
    J4(f"tl.to('#s4a{v}',{{x:{tx},duration:{d},ease:'power2.inOut'}},{t}); tl.to('#s4a{v}',{{y:{arcy},duration:{h},ease:'sine.out'}},{t}); tl.to('#s4a{v}',{{y:0,duration:{h},ease:'sine.in'}},{round(t+h,2)});")
    pos[v] = slot_
def counter(name, k, t): J4(f"ROLL('#{name}{k-1}','#{name}{k}',{t});"); add('click-soft', t)
def swap(a, b, t, up=True):
    k = len(ARROWS)
    sa, sb = pos[a], pos[b]
    ch, pa = (S[sa], S[sb]) if up else (S[sb], S[sa])
    p0, p1 = (ch, pa) if up else (pa, ch)
    mx, my = (p0[0] + p1[0]) / 2 + 130, (p0[1] + p1[1]) / 2
    ARROWS.append(f'<path id="s4w{k}" pathLength="1" stroke="#F4C70F" stroke-width="8" d="M{p0[0]+62} {p0[1]}Q{mx:.0f} {my:.0f} {p1[0]+62} {p1[1]}"/>')
    J4(f"DRAW('#s4w{k}',{round(t-.3,2)},.35); tl.to('#s4w{k}',{{opacity:0,duration:.3}},{round(t+1.0,2)});")
    STK.append(st(f's4u{k}', 'up' if up else 'dn', 760, 330 if up else 470, 60))
    J4(f"SPIN('#s4u{k}',{round(t-.25,2)},0); tl.fromTo('#s4u{k}',{{y:0}},{{y:{-16 if up else 16},duration:.2,yoyo:true,repeat:3}},{round(t+.4,2)}); OUT('#s4u{k}',{round(t+1.2,2)});")
    mv(a, sb, t, bulge=70, arcy=-46); mv(b, sa, t, bulge=-70, arcy=46)
    add('whoosh-short', t)
def step(k, txt, t, t_out, icon=None):
    i = f' {ic(icon,38)}' if icon else ''
    STEPS.append(f'<div id="s4t{k}" class="tag y" style="left:470px;top:540px;font-size:32px">{txt}{i}</div>')
    J4(f"IN('#s4t{k}',{t},{{x:40,rotation:6,scale:.7}},{{x:0,rotation:-1.5,scale:1}},.45,'back.out(2.4)'); PEEL('#s4t{k}',{t_out});"); add('click-soft', t)
def enter(v, s_, t):
    ent[v] = pos[v] = s_
    qx, qy = QPOS[v]; sx, sy = S[s_]
    J4(f"tl.to('#s4q{v}',{{opacity:0,scale:.5,duration:.15}},{t});")
    J4(f"tl.set('#s4n{v}',{{backgroundColor:'#F08A24'}},{t});"
       f" tl.fromTo('#s4n{v}',{{opacity:0,x:{qx-sx},scale:.7}},{{opacity:1,x:0,scale:1,duration:.75,ease:'power2.inOut'}},{t});"
       f" tl.fromTo('#s4n{v}',{{y:{qy-sy}}},{{y:{qy-sy-60},duration:.3,ease:'power2.out'}},{t});"
       f" tl.to('#s4n{v}',{{y:0,duration:.5,ease:'bounce.out'}},{round(t+.3,2)});")
    J4(f"tl.fromTo('#s4a{v}',{{opacity:0,x:{sx-(CX[s_]+54)},y:{sy-748},scale:.6}},{{opacity:1,x:0,y:0,scale:1,duration:.6,ease:'power3.out'}},{round(t+.75,2)});")
    if s_ in PAR: J4(f"DRAW('#{edge_id(s_)}',{round(t+.35,2)},.35);")
    add('whoosh-short', t); add('pop', t + .8)
def settle(v, t): J4(f"tl.to('#s4n{v}',{{backgroundColor:'#7B4FD6',duration:.35}},{t}); BUMP('#s4n{v}',{t},1.1);")

for k, (v, t) in enumerate([(5, 77.26), (2, 78.10), (4, 78.78), (1, 79.44), (3, 79.96)]):
    J4(f"IN('#s4q{v}',{t},{{y:-50,rotation:-12}},{{y:0,rotation:0}},.55,'bounce.out');"); add(mc, t)
enter(5, 0, 81.75); J4("SPIN('#s4rb',82.96,-3);"); add('ding-kecil', 82.96); settle(5, 82.7)
enter(2, 1, 84.78)
ring(2, 86.3, 1.6); ring(5, 86.3, 1.6); hil(1, 86.3, 1.6); counter('c4b', 1, 86.4)
step(0, '2 &lt; 5 → naik', 86.6, 90.9, 'up'); swap(2, 5, 88.76); counter('c4n', 1, 89.45); settle(2, 89.5)
enter(4, 2, 92.74)
ring(4, 94.3, 1.2); ring(2, 94.3, 1.2); hil(2, 94.3, 1.2); counter('c4b', 2, 94.4)
step(1, '4 &gt; 2 → diem', 94.6, 98.0, 'hand'); settle(4, 96.9)
enter(1, 3, 99.28)
ring(1, 101.4, 1.5); ring(5, 101.4, 1.5); hil(3, 101.4, 1.5); counter('c4b', 3, 101.5)
step(2, '1 &lt; 5 → naik', 101.7, 103.95, 'up'); swap(1, 5, 103.42); counter('c4n', 2, 104.1)
ring(1, 105.16, 2.0); ring(2, 105.16, 2.0); hil(1, 105.16, 2.0); counter('c4b', 4, 105.3)
step(3, '1 &lt; 2 → naik', 106.9, 109.7, 'up'); swap(1, 2, 108.8); counter('c4n', 3, 109.45); settle(1, 109.9)
STK += stars('s4st', [(330, 170), (560, 160), (380, 330), (620, 300)], 44)
J4(burst('s4st', 4, 109.95)); J4("BUMP('#s4rb',109.9,1.25);"); add('sparkle', 109.95)
enter(3, 4, 111.72)
ring(3, 113.3, 1.6); ring(2, 113.3, 1.6); hil(4, 113.3, 1.6); counter('c4b', 5, 113.4)
step(4, '3 &gt; 2 → diem', 113.8, 117.1, 'hand'); settle(3, 116.62)
J4("tl.fromTo(['#s4n1','#s4n2','#s4n4','#s4n5','#s4n3'],{yPercent:0},{yPercent:-20,duration:.2,yoyo:true,repeat:1,stagger:.08,ease:'power2.out'},117.3);")
J4("tl.fromTo(['#s4a1','#s4a2','#s4a4','#s4a5','#s4a3'],{yPercent:0},{yPercent:-18,duration:.18,yoyo:true,repeat:1,stagger:.07},117.75);")
add('chime', 117.3)
J4("SLAPW('s4tot',119.94,-1.5); BUMP('#c4',120.4,1.08); PEEL(['#s4tot','#c4'],123.0);")
add(paper, 119.94); add('ding-serius', 122.55)
# Scene 5
J4("POP('#c5',123.4,-1); IN('#s5am',124.66,{x:40,scale:.7},{x:0,scale:1},.45,'back.out(2.4)'); PEEL('#s5am',128.6);"); add('pop', 123.4); add(paper, 124.66)
ring(1, 128.08, .8)
J4("tl.to('#s4n1',{backgroundColor:'#A47BFF',scale:1.25,duration:.3,ease:'back.out(2)'},129.0); SPIN('#s5ok',129.2,8);")
J4("SLAPW('s5di',129.5,-1.5); tl.to(['#s4n1','#s5ok'],{x:'+=280',y:'-=190',opacity:0,rotation:200,duration:.7,ease:'power2.in'},130.2);")
J4("tl.to('#s4a1',{y:-110,opacity:0,rotation:-20,duration:.5,ease:'power2.in'},130.2); PEEL('#s5di',131.4);"); add('sparkle', 129.2); add('whoosh-short', 130.2)
J4("tl.fromTo('#s4s0',{scale:1},{scale:1.15,duration:.25,yoyo:true,repeat:3},130.9);"); add('click-soft', 130.9)
ring(3, 132.04, 1.6)
step(5, 'terakhir → root', 132.8, 136.3)
J4("tl.set('#s4n3',{backgroundColor:'#F08A24'},134.4);"); mv(3, 0, 134.6, .9, bulge=-90, arcy=-40)
J4(f"tl.to('#{edge_id(4)}',{{opacity:0,duration:.3}},134.7); tl.to(['#s4s4','#s4c4','#s4i4'],{{opacity:.15,duration:.4}},135.3);")
add('whoosh-short', 134.6)
ring(2, 138.3, 1.6); ring(4, 138.3, 1.6); hil(1, 138.3, 1.6); hil(2, 138.3, 1.6); counter('c5b', 1, 138.5)
step(6, 'anak terkecil: 2', 140.22, 141.55)
ring(3, 141.0, 1.6); ring(2, 141.0, 1.6); counter('c5b', 2, 141.2)
step(7, '3 &gt; 2 → turun', 141.8, 145.4, 'dn'); swap(3, 2, 143.4, up=False); counter('c5t', 1, 144.15)
ring(3, 148.0, 2.0); ring(5, 148.0, 2.0); hil(3, 148.0, 2.0); counter('c5b', 3, 148.7)
step(8, '3 &lt; 5 → stop', 150.4, 153.4, 'hand'); settle(3, 152.76)
STK += stars('s5st', [(330, 170), (560, 160), (700, 330), (100, 420)], 44)
J4("tl.fromTo(['#s4n2','#s4n3','#s4n4','#s4n5'],{yPercent:0},{yPercent:-20,duration:.2,yoyo:true,repeat:1,stagger:.08},153.5); SPIN('#s5ck',154.26,6);" + burst('s5st', 4, 153.6))
add('chime', 153.5); add('sparkle', 153.6); add('pop', 154.26)
J4("SLAPW('s5tot',156.32,-1.5); BUMP('#c5',156.8,1.08);")
add(paper, 156.32); add('ding-serius', 158.6)

diag = J(
    '<div id="s4bd" class="board" style="left:10px;top:0;width:840px;height:940px"></div>',
    '<div id="s4ql" class="tag" style="left:40px;top:34px;font-size:28px">antrean masuk:</div>',
    *[f'<div id="s4q{v}" class="sl" style="position:absolute;left:{330+i*92}px;top:24px;width:76px;height:76px;font-size:40px">{v}</div>' for i, v in enumerate([5, 2, 4, 1, 3])],
    f'<div id="s4sm" class="tag y" style="left:300px;top:118px;font-size:28px">angka yang sama! {ic("eyes",40)}</div>',
    lines('s4e', {c: (S[PAR[c]], S[c]) for c in PAR}),
    *[slot(f's4s{i}', x, y) for i, (x, y) in enumerate(S)],
    f'<svg class="dr" viewBox="0 0 1920 1080">{"".join(ARROWS)}</svg>',
    *[nd2(f's4n{v}', *S[s_], v) for v, s_ in [(5, 0), (2, 1), (4, 2), (1, 3), (3, 4)]],
    '<div id="s4rb" class="tag wb" style="left:496px;top:226px">ROOT</div>',
    *[f'<div id="s4c{i}" class="cell" style="left:{CX[i]}px;top:700px;width:108px;height:96px"></div>'
      f'<div id="s4i{i}" class="idx" style="left:{CX[i]}px;top:806px;width:108px">{i}</div>' for i in range(5)],
    *[f'<div id="s4a{v}" class="sl tile" style="left:{CX[i]+4}px;top:704px;width:100px;height:88px;font-size:48px">{v}</div>' for i, v in enumerate([5, 2, 4, 1, 3])],
    *STEPS, *STK,
    f'<div id="c4" class="sk" style="left:60px;top:852px;font-size:34px">bandingin: {digits("c4b",5)}  |  naik: {digits("c4n",3)}</div>',
    f'<div id="c5" class="sk" style="left:60px;top:852px;font-size:34px">bandingin: {digits("c5b",3)}  |  turun: {digits("c5t",1)}</div>',
    plate('s4tot', 'Total: _5_ bandingin/Total: _3_ naik', 445, 510, 'dk s', 36, 1.3),
    f'<div id="s5am" class="tag y" style="left:330px;top:118px;font-size:28px">ambil: paling prioritas {ic("crown",40)}</div>',
    st('s5ok', 'check', 470, 176, 60),
    plate('s5di', 'Diambil! 1 {ic:check:36}', 560, 140, 'dk s', 34),
    st('s5ck', 'check', 700, 200, 100),
    plate('s5tot', 'Total: _3_ bandingin/Total: _1_ turun', 445, 510, 'dk s', 36, 1.3))

L = []
h4 = [plate('h4a', '{ic:scale:44} ② Aturan nilai', 70, 150),
      '<div id="h4b" class="tag" style="left:80px;top:270px;font-size:28px">tiap node ≤ anak-anaknya</div>',
      f'<div id="h4c" class="pw" style="left:1480px;top:140px;width:400px;height:420px">{mini("h4m", [2, 5, 8], 400)}'
      '<div id="h4le" class="tag y" style="left:163px;top:200px;font-size:34px;padding:0 14px">≤</div>'
      '<div class="cap" style="top:345px;font-size:40px">induk <b id="h4ch" class="hi">≤</b> anak</div></div>',
      plate('h4d', '*Min-Heap*', 60, 380, 'dk h', 72),
      '<div id="h4e" class="tag y" style="left:80px;top:530px;font-size:28px">angka terkecil = root</div>']
h4x = [f'<div id="h4L" class="pw" style="left:60px;top:150px;width:440px;height:560px"><div class="tag" style="left:26px;top:22px">BST</div>{mini("h4b", [3, 1, 5], 440)}'
       '<div class="cap" style="top:390px;font-size:34px">Kiri &lt; Node &lt; Kanan</div><div class="cap" style="top:450px;font-size:28px">soal kiri-kanan</div></div>',
       path('h4Lx', 'M380 175L470 255', w=11), path('h4Lx2', 'M470 175L380 255', w=11),
       f'<div id="h4R" class="pw" style="left:1440px;top:150px;width:430px;height:560px"><div class="tag y" style="left:26px;top:22px">Heap</div>{mini("h4h", [2, 8, 5], 430)}'
       '<div class="cap" style="top:390px;font-size:34px"><b id="h4Rh" class="hi">Induk ≤ Anak</b></div><div class="cap" style="top:450px;font-size:28px">kiri/kanan bebas</div></div>',
       path('h4Rk', 'M1770 215L1795 245L1845 180', cls='red', w=11).replace('class="red"', 'class="red" style="stroke:#2FA84F"')]
js_h4 = r"""
 SLAPW('h4a',59.66); TEAR('#h4b',61.1,-1);
 IN('#h4c',60.4,{x:140,rotation:6},{x:0,rotation:1.5},.65,'back.out(1.4)');
 DROP('#h4mn0',60.7,0); DRAW('#h4me1',61.0,.25); DRAW('#h4me2',61.05,.25); DROP('#h4mn1',61.1,0); DROP('#h4mn2',61.25,0);
 POP('#h4le',62.6,0); tl.fromTo('#h4le',{scale:1},{scale:1.25,duration:.3,yoyo:true,repeat:5,ease:'sine.inOut'},63.2);
 HI('#h4ch',63.56); RING('#h4mn0r',62.6,1.4);
 tl.fromTo(['#h4mn1','#h4mn2'],{y:0},{y:10,duration:.25,yoyo:true,repeat:3},63.8);
 IN('#h4d',66.6,{scale:.3,rotation:-8},{scale:1,rotation:-1.5,duration:.6,ease:'back.out(1.8)'}); MARK('#h4dm',67.0);
 TEAR('#h4e',67.1,-1);
 PEEL(['#h4a','#h4b','#h4c','#h4d','#h4e'],68.55);
 IN('#h4L',68.75,{x:-160,rotation:-6},{x:0,rotation:-1.5},.7,'back.out(1.4)');
 DROP('#h4bn0',68.95,0); DRAW('#h4be1',69.15,.25); DRAW('#h4be2',69.2,.25); DROP('#h4bn1',69.3,0); DROP('#h4bn2',69.4,0);
 IN('#h4R',69.56,{x:160,rotation:6},{x:0,rotation:1.5},.7,'back.out(1.4)');
 DROP('#h4hn0',69.8,0); DRAW('#h4he1',70.0,.25); DRAW('#h4he2',70.05,.25); DROP('#h4hn1',70.1,0); DROP('#h4hn2',70.2,0);
 DRAW('#h4Lx',70.3,.22); DRAW('#h4Lx2',70.5,.22); SHAKE('#h4L',70.4,2,5);
 tl.to('#h4hn1',{x:230,duration:.6,ease:'power2.inOut'},71.0); tl.to('#h4hn2',{x:-230,duration:.6,ease:'power2.inOut'},71.0);
 tl.to('#h4hn1',{y:-50,duration:.3,yoyo:true,repeat:1,ease:'sine.out'},71.0); tl.to('#h4hn2',{y:50,duration:.3,yoyo:true,repeat:1,ease:'sine.out'},71.0);
 tl.to('#h4hn1',{x:0,duration:.6,ease:'power2.inOut'},72.0); tl.to('#h4hn2',{x:0,duration:.6,ease:'power2.inOut'},72.0);
 HI('#h4Rh',73.82); DRAW('#h4Rk',74.0,.35); BUMP('#h4R',74.0,1.04);
 PEEL(['#h4L','#h4Lx','#h4Lx2','#h4R','#h4Rk'],74.6);
 tl.to($('.shade'),{opacity:0,duration:.4},74.9);
 SLIDE('#s4sp',74.95,1000,.6); SLAPW('s4h',75.4);
 IN('#s4gsp',75.5,{x:140},{x:0},.6,'expo.out'); IN('#s4bd',75.5,{y:30},{y:0},.5);
 TEAR('#s4ql',75.9,-1); [0,1,2,3,4].forEach(i=>POP('#s4s'+i,76.3+i*.07,0));
 [0,1,2,3,4].forEach(i=>{IN('#s4c'+i,76.5+i*.06,{y:30,scale:.6},{y:0,scale:1},.45,'back.out(2)');IN('#s4i'+i,76.6+i*.06,{y:10},{y:0},.4)});
 POP('#c4',76.9,-1); IN('#s4sm',80.1,{x:40,scale:.7},{x:0,scale:1},.45,'back.out(2.4)'); PEEL('#s4sm',83.2); PEEL('#s4ql',112.4);
 PEEL('#s4h',122.9); SLAPW('s5h',123.2);
""" + '\n'.join(js4)
SEG.append(TH(58.86, 159.35, [clip('h4', 58.86, 68.75, J(*h4), 10), clip('h4x', 68.75, 74.85, J(*h4x), 11),
  clip('s4', 74.85, 159.35, J(sp('s4sp'), plate('s4h', '{ic:tree:44} ③ Membangun Heap', 1110, 22, 'dk s', 40),
       plate('s5h', '{ic:crown:44} ④ Ambil Data Prioritas', 1110, 22, 'dk s', 40),
       f'<div id="s4gsp" style="position:absolute;left:{OX}px;top:{OY}px;width:860px;height:950px">{diag}</div>'), 12)], js_h4))
add(paper, 59.66, 61.1); add('whoosh-short', 60.4); add(mc, 60.7, 61.1, 61.25); add('pop', 62.6); add(felt, 63.56)
add('ding-serius', 66.6); add(felt, 67.0); add(paper, 67.1)
add('whoosh-short', 68.75, 69.56); add(mc, 68.95, 69.3, 69.8, 70.1); add(felt, 70.3, 70.5); add('buzz', 70.4); add('whoosh-short', 71.0, 72.0)
add(felt, 73.82, 74.0); add('ding-kecil', 74.0)
add('whoosh-short', 74.95); add(paper, 75.4, 75.9); add(mc, 76.3, 76.44, 76.58); add('pop', 76.9); add(paper, 80.1)
add(paper, 123.2)
SHIFT += [(74.85, -400, .7), (159.5, 0, .2)]

# ================================================================== BR 159.35–173.15  BST miring vs Heap
SK = [(330, 390), (450, 510), (570, 630), (690, 750), (810, 870)]
HP = [(1350, 420), (1180, 590), (1520, 590), (1090, 760), (1270, 760)]
def ell(cx, cy, rx, ry, rot):
    return f'M{cx-rx} {cy}A{rx} {ry} 0 1 0 {cx+rx} {cy}A{rx} {ry} 0 1 0 {cx-rx} {cy}'
h = ['<div id="b6Lbd" class="board" style="left:200px;top:240px;width:740px;height:780px"></div>',
     '<div id="b6Rbd" class="board" style="left:980px;top:240px;width:740px;height:780px"></div>',
     plate('b6a', '{ic:rewind:50} Ingat video *BST*?', 220, 128),
     '<div id="b6tl" class="tag" style="left:230px;top:262px;font-size:28px">data masuk urut: 1,2,3,4,5</div>',
     lines('b6e', {i: (SK[i], SK[i + 1]) for i in range(4)})]
h += [nd2(f'b6n{i}', x, y, i + 1, d=96) for i, (x, y) in enumerate(SK)]
h += [f'<svg class="dr" viewBox="0 0 1920 1080"><path id="b6ring" class="red" pathLength="1" transform="rotate(45 570 630)" d="{ell(570, 630, 380, 95, 0)}"/></svg>',
      path('b6brL', 'M250 390V870M235 390H265M235 870H265', w=6).replace('class="red"', 'class="red" style="stroke:#E4372B"'),
      '<div id="b6v1" class="tag y" style="left:250px;top:940px">5 level — miring</div>',
      path('b6x', 'M620 935L680 995', w=10), path('b6x2', 'M680 935L620 995', w=10),
      '<div id="b6tr" class="tag y" style="left:1010px;top:270px;font-size:28px">Heap</div>',
      '<div id="b6sq" class="sk" style="left:1430px;top:262px;font-size:32px">1,2,3,4,5</div>',
      lines('b6h', {0: (HP[0], HP[1]), 1: (HP[0], HP[2]), 2: (HP[1], HP[3]), 3: (HP[1], HP[4])})]
h += [nd2(f'b6m{i}', x, y, i + 1, d=96) for i, (x, y) in enumerate(HP)]
h += [path('b6brR', 'M1660 420V760M1645 420H1675M1645 760H1675', w=6).replace('class="red"', 'class="red" style="stroke:#2FA84F"'),
      '<div id="b6v2" class="tag y" style="left:1010px;top:860px">3 level — rapi</div>',
      plate('b6t', 'Tetap *rapi*, walau data urut!', 1010, 940, 'dk s', 36),
      st('b6ok', 'check', 1610, 845, 90), *stars('b6st', [(1300, 330), (1560, 360), (1430, 520)], 44)]
qx = {i: 1430 + 30 + i * 44 for i in range(5)}
js = r"""
 cam(159.4,1.04,560,600,1.2,'sine.inOut');
 IN('#b6Lbd',159.4,{y:40},{y:0},.6); SLAPW('b6a',159.76); MARK('#b6am',160.9); TEAR('#b6tl',162.6,-1);
 [0,1,2,3,4].forEach(i=>{const t=162.9+i*.22; if(i){IN('#b6n'+i,t,{x:-120,y:-120,scale:.8},{x:0,y:0,scale:1},.35,'power2.in'); DRAW('#b6e'+(i-1),t-.05,.25)} else DROP('#b6n0',t,0)});
 tl.fromTo('#b6n4',{scale:1},{scale:1.15,duration:.15,yoyo:true,repeat:1},164.0);
 DRAW('#b6brL',164.2,.5); DRAW('#b6ring',164.3,.6); POP('#b6v1',164.44,-3); DRAW('#b6x',164.7,.2); DRAW('#b6x2',164.85,.2);
 SHAKE('#b6n0',164.8,3,5);
 cam(165.6,1.04,1350,600,1.0);
 IN('#b6Rbd',165.6,{y:40},{y:0},.6); TEAR('#b6tr',165.94,-1); TEAR('#b6sq',168.1,-1);
""" + ''.join(
    f" tl.fromTo('#b6m{i}',{{opacity:0,x:{qx[i]-HP[i][0]},y:{280-HP[i][1]},scale:.5}},{{opacity:1,x:0,scale:1,duration:.45,ease:'power2.inOut'}},{168.82+i*.42:.2f});"
    f" tl.fromTo('#b6m{i}',{{y:{280-HP[i][1]}}},{{y:0,duration:.55,ease:'bounce.out'}},{168.82+i*.42:.2f});"
    + (f" DRAW('#b6h{i-1}',{168.9+i*.42:.2f},.25);" if i else '') for i in range(5)) + r"""
 tl.to('#b6sq',{opacity:0,duration:.3},170.9);
 DRAW('#b6brR',171.3,.4); POP('#b6v2',171.5,-3); SLAPW('b6t',172.0,-1); MARK('#b6tm',172.4); SPIN('#b6ok',172.6,8);
""" + burst('b6st', 3, 172.6)
SEG.append(BR(159.35, 173.15, clip('b6', 159.35, 173.15, J(*h)), js,
   mid=[('b6m1x', 'tree', 50, 520, 110, -6, 159.5, 173.1), ('b6m2x', 'sad', 1760, 180, 100, 8, 163.5, 173.1)]))
add(paper, 159.76, 162.6); add(felt, 160.9); add(mc, 162.9, 163.12, 163.34, 163.56, 163.78); add(felt, 164.3); add('buzz', 164.7)
add('whoosh-short', 165.6); add('ding-kecil', 165.94); add(paper, 168.1); add('whoosh-short', 168.82, 169.24, 169.66, 170.08, 170.5)
add(paper, 172.0); add('sparkle', 172.6)

# ================================================================== TH 173.15–187.7  tetap rapi + O(log n)
L = []
CHW, CHH = 440, 370
chart = (f'<div id="h7ch" class="pw" style="left:1430px;top:150px;width:{CHW}px;height:{CHH}px">'
         f'<svg class="dr" style="width:{CHW}px;height:{CHH}px" viewBox="0 0 {CHW} {CHH}">'
         '<path id="h7ax" pathLength="1" stroke="#111" stroke-width="6" d="M50 30V320H420"/>'
         '<path id="h7ln" pathLength="1" stroke="#F4C70F" stroke-width="9" d="M55 315L400 45"/>'
         '<path id="h7lg" pathLength="1" stroke="#2B7FE0" stroke-width="9" d="M55 315C90 230 140 205 220 192S360 180 410 176"/></svg>'
         '<div id="h7l1" class="tag y" style="left:300px;top:20px;font-size:28px">O(n)</div>'
         '<div id="h7l2" class="tag" style="left:250px;top:200px;font-size:28px;background:#2B7FE0;color:#fff">O(log n)</div>'
         '<div class="tag" style="left:320px;top:316px;font-size:28px;padding:0 10px">data</div></div>')
h6 = [plate('h6a', 'Apapun urutan datanya…', 70, 150),
      *[f'<div id="h6o{i}" class="sk" style="left:{x}px;top:{y}px;font-size:34px;padding:8px 22px">{t}</div>' for i, (t, x, y) in enumerate([("1,2,3,4,5", 80, 270), ("5,2,4,1,3", 130, 350), ("3,1,4,5,2", 180, 430)])],
      f'<div id="h6b" class="kw g" style="left:70px;top:540px;font-size:48px">{ic("check",44)} Tetap rapi</div>',
      st('h6t', 'tree', 1460, 170, 190),
      stk(L, 'h6sh', 'shuffle', 1460, 450, 100, 174.6, 177.95, 8, 'SPIN'),
      stk(L, 'h6ok', 'check', 1660, 440, 100, 177.3, 177.95, 8, 'DROP')]
h7 = [plate('h7a', '{ic:tree:40} Tinggi selalu *pendek*', 70, 150),
      '<div id="h7b" class="tag" style="left:80px;top:270px;font-size:28px">insert &amp; extract-min</div>',
      '<div id="h7c" class="ch bl" style="left:70px;top:350px;font-size:68px"><i></i>O(log n)</div>',
      '<div id="h7d" class="tag y" style="left:80px;top:490px;font-size:28px">sama kayak…</div>',
      '<div id="h7e0" class="ch bl" style="left:70px;top:560px;font-size:34px"><i></i>BST</div>',
      '<div id="h7e1" class="ch bl" style="left:270px;top:575px;font-size:34px"><i></i>B+Tree</div>',
      '<div id="h7e2" class="ch bl" style="left:70px;top:650px;font-size:34px"><i></i>Heap</div>', chart]
js = r"""
 SLAPW('h6a',173.92);
 [0,1,2].forEach(i=>IN('#h6o'+i,174.46+i*.15,{x:-60,rotation:-10},{x:0,rotation:[-3,2,-2][i]},.45,'back.out(2)'));
 tl.to('#h6o0',{y:160,duration:.4,ease:'power2.inOut'},175.2); tl.to('#h6o2',{y:-160,duration:.4,ease:'power2.inOut'},175.2);
 tl.to('#h6o1',{x:-50,duration:.2,yoyo:true,repeat:1},175.25);
 GROW('#h6t',175.72); tl.fromTo('#h6t',{rotation:-3},{rotation:3,duration:.8,yoyo:true,repeat:1,ease:'sine.inOut'},176.4);
 IN('#h6b',176.14,{scale:.3,rotation:-8},{scale:1,rotation:-2,duration:.6,ease:'back.out(2)'});
 PEEL(['#h6a','#h6o0','#h6o1','#h6o2','#h6b','#h6t','#h6sh','#h6ok'],177.95);
 SLAPW('h7a',178.58); MARK('#h7am',179.34); TEAR('#h7b',180.44,-1);
 IN('#h7ch',180.9,{x:140,rotation:6},{x:0,rotation:1.5},.6,'back.out(1.4)'); DRAW('#h7ax',181.2,.4);
 DRAW('#h7ln',181.7,.9); POP('#h7l1',182.4,-3);
 IN('#h7c',183.6,{scale:.3,rotation:-8},{scale:1,rotation:-1.5,duration:.6,ease:'back.out(1.8)'});
 DRAW('#h7lg',183.6,1.0); POP('#h7l2',184.3,3);
 TEAR('#h7d',184.32,-1);
 DROP('#h7e2',184.4,-1); DROP('#h7e0',185.32,-2); DROP('#h7e1',186.2,2);
 tl.fromTo(['#h7e0','#h7e1','#h7e2'],{y:0},{y:-10,duration:.2,yoyo:true,repeat:1,stagger:.08},186.9);
"""
SEG.append(TH(173.15, 187.7, [clip('h6', 173.15, 178.1, J(*h6), 10), clip('h7', 178.1, 187.7, J(*h7), 11)], J(js, *L)))
add(paper, 173.92); add('click-soft', 174.46, 174.61, 174.76); add('pop', 174.6); add('whoosh-short', 175.2); add('pop', 175.72); add('ding-kecil', 176.14); add('pop', 177.3)
add(paper, 178.58); add(felt, 179.34); add('click-soft', 180.44); add('whoosh-short', 180.9); add(felt, 181.7)
add('ding-serius', 183.6); add(felt, 183.7); add(paper, 184.32); add(mc, 184.4, 185.32, 186.2)

# ================================================================== BR 187.7–195.75  skala ±20 level
h = ['<div id="b7bd" class="board" style="left:200px;top:230px;width:1520px;height:800px"></div>',
     plate('b7a', '{ic:tree:44} Setinggi apa pohon *Heap*?', 220, 128),
     '<div id="b7r1" class="pw kc" style="left:280px;top:310px;font-size:46px">5 data → <b class="mo" style="color:#7B4FD6">3 level</b></div>',
     '<div id="b7r2" class="pw kc" style="left:280px;top:460px;font-size:46px">1.000.000 data →</div>',
     '<div id="b7v" class="kw b" style="left:900px;top:456px;font-size:54px">± 20 level</div>',
     *[f'<div id="b7t{i}" class="thumb" style="left:{280+i*250}px;top:650px;width:220px;height:120px;background:{c}"><i class="pl"></i>'
       f'<b style="position:absolute;left:0;right:0;bottom:6px;text-align:center;font:700 28px JetBrains Mono,monospace;letter-spacing:0;color:#111">{t}</b></div>'
       for i, (t, c) in enumerate([("BST", "#BFD8F5"), ("Searching", "#F4E3A6"), ("Sorting", "#D9CBF5")])],
     plate('b7s', '± 20 — sama kayak video _BST,_ _Searching,_ _Sorting_ _Efisien_ {ic:eyes:44}', 280, 830, 'dk s', 38)]
h += [f'<div id="b7g{i}" class="rung" style="left:1460px;top:{950 - i * 29}px;width:{200 - i * 4}px"></div>' for i in range(20)]
h += ['<div id="b7n" class="big" style="left:1480px;top:150px;width:220px;height:170px;font-size:130px">'
      + ''.join(f'<span id="b7c{i}" style="position:absolute;left:0;top:0;opacity:0">{i}</span>' for i in range(1, 21)) + '</div>',
      *stars('b7st', [(1380, 330), (1700, 380), (1300, 560)], 46)]
js = r"""
 cam(187.75,1.03,960,520,3.0,'sine.inOut');
 IN('#b7bd',187.75,{y:40},{y:0},.6); SLAPW('b7a',187.85); MARK('#b7am',188.3);
 IN('#b7r1',188.42,{x:-120,rotation:-4},{x:0,rotation:-1.5},.5,'back.out(1.8)'); IN('#b7r2',189.0,{x:-120,rotation:-4},{x:0,rotation:1},.5,'back.out(1.8)');
 IN('#b7n',189.8,{scale:.5},{scale:1},.3,'back.out(2)');
 [...Array(20).keys()].forEach(i=>{const t=189.84+i*.075;IN('#b7g'+i,t,{x:80,scaleX:.3},{x:0,scaleX:1},.3,'back.out(2.4)');tl.set('#b7c'+(i+1),{opacity:1},t);if(i)tl.set('#b7c'+i,{opacity:0},t)});
 cam(190.4,1.03,1500,560,1.0);
 STAMP('#b7v',191.38,-3); BUMP('#b7n',191.4,1.2);
 cam(192.2,1.02,800,700,1.0);
 SLAPW('b7s',192.34,-1); [0,1,2].forEach(i=>DROP('#b7t'+i,193.1+i*.25,[-3,2,-2][i]));
""" + burst('b7st', 3, 191.45)
SEG.append(BR(187.7, 195.75, clip('b7', 187.7, 195.75, J(*h)), js,
   mid=[('b7m1', 'ruler', 60, 300, 70, -4, 187.8, 195.7), ('b7m2', 'minitree', 1760, 830, 130, 6, 188, 195.7)]))
add(paper, 187.85); add(felt, 188.3); add('pop', 188.42, 189.0); add(mc, *[189.84 + i * .15 for i in range(10)]); add('bass-drop', 191.38); add('sparkle', 191.45)
add(paper, 192.34); add('pop', 193.1, 193.35, 193.6)

# ================================================================== TH 195.75–208.25  Queue biasa
L = []
conv = ('<div id="h8cv" class="pw" style="left:1475px;top:160px;width:410px;height:250px">'
        '<div class="tag" style="left:22px;top:18px;font-size:28px">antrean</div>'
        + ''.join(f'<i id="h8b{i}" class="sl" style="position:absolute;left:{24+i*76}px;top:110px;width:68px;height:68px;font-size:36px">{v}</i>' for i, v in enumerate([5, 2, 4, 1, 3]))
        + st('h8gl', 'mag', 20, 150, 70) + '</div>')
h = [f'<div id="h8a" class="kw w" style="left:70px;top:150px;font-size:52px">{ic("box3",52)} Queue biasa</div>',
     '<div id="h8b" class="tag" style="left:80px;top:290px;font-size:30px">tambah data</div>',
     '<div id="h8c" class="ch gr" style="left:350px;top:276px;font-size:42px"><i></i>O(1)</div>',
     '<div id="h8d" class="tag" style="left:80px;top:410px;font-size:30px">cari paling prioritas</div>',
     '<div id="h8e" class="ch yl" style="left:80px;top:480px;font-size:42px"><i></i>O(n) <small>cek semua</small></div>',
     conv, '<div id="h8p1" class="tag" style="left:1680px;top:430px;font-size:28px;background:#2FA84F;color:#fff">+1 langkah</div>',
     stk(L, 'h8cl', 'clock', 1500, 470, 110, 206.2, 207.8, -6, 'DROP')]
js = r"""
 IN('#h8a',197.16,{x:-120,rotation:-5},{x:0,rotation:-1.5},.55,'back.out(2)');
 IN('#h8cv',197.4,{x:140,rotation:6},{x:0,rotation:1.5},.6,'back.out(1.4)');
 [0,1,2,3].forEach(i=>IN('#h8b'+i,197.6+i*.1,{x:260,rotation:12},{x:0,rotation:0},.5,'expo.out'));
 TEAR('#h8b',199.58,-1); IN('#h8b4',199.8,{x:260,rotation:12},{x:0,rotation:0},.5,'expo.out'); BUMP('#h8b4',200.4,1.2);
 POP('#h8p1',200.5,-3); OUT('#h8p1',202.6);
 POP('#h8c',201.08,-2); BUMP('#h8c',201.7,1.1);
 TEAR('#h8d',203.36,-1); POP('#h8gl',204.6,-8);
 [0,1,2,3,4].forEach(i=>{tl.to('#h8gl',{x:76*i+6,y:-40,duration:.22,ease:'power2.out'},204.98+i*.34);BUMP('#h8b'+i,205.05+i*.34,1.15)});
 IN('#h8e',206.62,{scale:.3,rotation:-8},{scale:1,rotation:2,duration:.55,ease:'back.out(2)'}); SHAKE('#h8e',207.2,-2,5);
"""
SEG.append(TH(195.75, 208.25, clip('h8', 195.75, 208.25, J(*h), 10), J(js, *L)))
add('pop', 197.16); add('whoosh-short', 197.4); add(mc, 197.6, 197.7, 197.8, 197.9); add('click-soft', 199.58); add('whoosh-short', 199.8)
add('pop', 200.5); add('ding-kecil', 201.08); add('click-soft', 203.36); add('pop', 204.6); add(mc, 204.98, 205.32, 205.66, 206.0, 206.34)
add('ding-kecil', 206.62); add('slowdown', 207.0)

# ================================================================== BR 208.25–221.38  tabel perbandingan
tbl = ('<table id="b8tb" class="tbl tblx" style="left:260px;top:190px;width:1400px;table-layout:fixed">'
       f'<tr><th style="width:470px"></th><th style="width:465px">Queue biasa / Array</th><th style="width:465px">Heap {ic("tree",40)}</th></tr>'
       '<tr><td>Tambah data</td><td><b id="b8p0" class="pill g"><i></i>O(1)</b></td><td><b id="b8p1" class="pill"><i></i>O(log n)</b></td></tr>'
       '<tr><td>Ambil paling prioritas</td><td><b id="b8p2" class="pill y"><i></i>O(n)</b> cek semua</td><td><b id="b8p3" class="pill"><i></i>O(log n)</b></td></tr>'
       '<tr><td>Urutan keluar</td><td>sesuai urutan masuk</td><td>sesuai prioritas</td></tr></table>')
h = [tbl, '<div id="b8hl" class="hlbox" style="left:1183px;top:178px;width:492px;height:410px"></div>',
     st('b8ok', 'check', 1690, 110, 84),
     plate('b8a', 'Heap biasanya dipakai buat:', 260, 650, 'dk s', 38),
     *[f'<div id="b8u{i}" class="pw kc" style="left:{260+i*480}px;top:780px;font-size:32px;gap:14px;white-space:normal;width:380px;line-height:1.15">{ic(k,70).replace("class=\"ic\"", f"id=\"b8i{i}\" class=\"ic\"")}<span>{t}</span></div>'
       for i, (k, t) in enumerate([("printer", "antrean cetak dokumen"), ("map", "cari rute tercepat (Dijkstra)"), ("gear", "jadwal tugas di sistem operasi")])]]
js = r"""
 IN('#b8tb',208.45,{y:60,rotation:-1.5,scale:.92},{y:0,rotation:0,scale:1},.7,'back.out(1.4)');
 [0,1,2,3].forEach(i=>BUMP('#b8p'+i,209.3+i*.18,1.18));
 cam(213.0,1.04,1420,380,.8); IN('#b8hl',213.22,{scale:1.08},{scale:1},.4,'back.out(2)');
 tl.fromTo('#b8hl',{boxShadow:'0 0 0 4px #111, 0 0 0 0 rgba(244,199,15,.0)'},{boxShadow:'0 0 0 4px #111, 0 0 0 18px rgba(244,199,15,.35)',duration:.5,yoyo:true,repeat:3},213.7);
 BUMP('#b8p1',213.5,1.2); BUMP('#b8p3',213.7,1.2);
 cam(214.9,1.0,960,540,.7);
 SLAPW('b8a',215.0,-1.5);
 [0,1,2].forEach(i=>IN('#b8u'+i,216.0+i*.6,{y:80,rotation:[-6,5,-4][i]},{y:0,rotation:[-2,1.5,-1][i]},.55,'back.out(1.8)'));
 tl.fromTo('#b8i2',{rotation:0},{rotation:360,duration:2.4,ease:'none',repeat:1},217.4);
 tl.fromTo('#b8i0',{y:0},{y:-8,duration:.3,yoyo:true,repeat:7},216.4);
 tl.fromTo('#b8i1',{rotation:-6},{rotation:6,duration:.5,yoyo:true,repeat:5},217.0);
 SPIN('#b8ok',219.76,8);
"""
SEG.append(BR(208.25, 221.38, clip('b8', 208.25, 221.38, J(*h)), js,
   mid=[('b8m1', 'scale', 50, 820, 120, -6, 208.5, 221.3), ('b8m2', 'tree', 1760, 820, 120, 6, 208.7, 221.3)]))
add('ding-kecil', 208.45); add(paper, 208.5); add(mc, 209.3, 209.48, 209.66, 209.84); add(felt, 213.22); add(paper, 215.0)
add('pop', 216.0, 216.6, 217.2); add('sparkle', 219.76)

# ================================================================== TH 221.38–236.62  outro (close-up)
L = []
h9 = [f'<div id="h9a" class="kw b" style="left:50px;top:150px;font-size:56px">{ic("tree",52)} Heap</div>',
      plate('h9b', 'yang penting,/*duluan!*', 50, 290, 'dk h', 50, 1.2),
      stk(L, 'h9bo', 'bolt', 1460, 200, 130, 223.4, 229.7, 8, 'SPIN'),
      stk(L, 'h9cr', 'crown', 1630, 400, 140, 228.98, 229.7, -6, 'DROP'),
      *stars('h9st', [(1440, 420), (1790, 250), (1560, 600)], 44)]
h9x = [*[f'<div id="h9s{i}" class="pw kc" style="left:50px;top:{150+i*86}px;font-size:34px;padding:10px 26px 14px">{t}</div>' for i, t in enumerate(["Array", "Hash Table", "BST", "B+Tree", "Heap"])],
       plate('h9c', 'yang mana *lagi*?', 50, 600, 'dk s', 40),
       stk(L, 'h9q', 'q', 1460, 190, 130, 233.3, 236.1, 8, 'DROP'),
       stk(L, 'h9cmt', 'comment', 1630, 200, 150, 235.24, 236.1, -6, 'POP'),
       stk(L, 'h9dn', 'down', 1480, 430, 100, 235.6, 236.1, 4, 'POP')]
js = r"""
 IN('#h9a',222.54,{x:-120,rotation:-6},{x:0,rotation:-2},.55,'back.out(2)'); BUMP('#h9a',223.4,1.08);
 SLAPW('h9b',228.52,-1); MARK('#h9bm',229.0);
 PEEL(['#h9a','#h9b','#h9bo','#h9cr'],229.7);
 [0,1,2,3,4].forEach(i=>IN('#h9s'+i,230.76+i*.38,{x:-80,rotation:-6},{x:0,rotation:[-1.5,1,-1,1.5,-.5][i]},.45,'back.out(2)'));
 tl.fromTo(['#h9s0','#h9s1','#h9s2','#h9s3','#h9s4'],{x:0},{x:14,duration:.18,yoyo:true,repeat:1,stagger:.12},233.0);
 SLAPW('h9c',233.62,-1.5); MARK('#h9cm',234.3);
 tl.fromTo('#h9dn',{y:0},{y:18,duration:.25,yoyo:true,repeat:1},235.9);
""" + burst('h9st', 3, 229.1)
SEG.append(TH(221.38, 236.62, [clip('h9', 221.38, 229.85, J(*h9), 10), clip('h9x', 229.85, 236.62, J(*h9x), 11)], J(js, *L)))
add('pop', 222.54); add('whoosh-short', 223.4); add(paper, 228.52); add(felt, 229.0); add('sparkle', 229.1)
add('click-soft', 230.76, 231.14, 231.52, 231.9, 232.28); add('pop', 233.3); add(paper, 233.62); add('notification', 235.24)

# ================================================================== BR 236.62–D  end card
# logo & nama channel HANYA dari pengguna untuk proyek ini (kosong = stiker bel + ajakan umum)
h = [f'<img id="belg" class="lgo" src="{LOGO}" style="left:840px;top:130px;width:240px;height:240px">' if LOGO else st('belg', 'bell', 860, 140, 200),
     plate('bea', ('Follow *' + CHANNEL.replace(' ', '&nbsp;') + '*') if CHANNEL else 'Jangan lupa *follow*', None, 430, 'dk h', 76),
     f'<div id="beb" class="kw r ct" style="top:620px;font-size:60px">{ic("bell",56)} Follow</div>',
     st('betp', 'tap', 1110, 650, 110),
     plate('bec', 'Sampai jumpa di video berikutnya!', None, 820, 'dk s', 48),
     st('bei1', 'tree', 200, 150, 150), st('bei2', 'crown', 1580, 160, 150),
     *stars('best', [(760, 140), (1110, 120), (700, 330), (1170, 330)], 50)]
js = r"""
 cam(236.7,1.04,960,480,6.0,'sine.inOut'); SPIN('#belg',236.75,-4);
 SLAPW('bea',237.0,-1); MARK('#beam',237.9);
 IN('#beb',237.64,{scale:.3,rotation:-8},{scale:1,rotation:-2,duration:.6,ease:'back.out(2)'}); DROP('#betp',238.1,8);
 tl.fromTo('#betp',{y:0},{y:16,duration:.25,yoyo:true,repeat:5},238.7); tl.fromTo('#beb',{scale:1},{scale:.94,duration:.25,yoyo:true,repeat:5},238.7);
 GROW('#bei1',237.2); DROP('#bei2',237.35,7); ALIVE('#bei1',238.0,243.4,0,6,3); ALIVE('#bei2',238.2,243.4,7,6,3);
 SLAPW('bec',239.44,-1);
""" + burst('best', 4, 236.9)
SEG.append(BR(236.62, D, clip('be', 236.62, D, J(*h)), js,
   mid=[('bem1', 'thumb', 50, 520, 110, -6, 236.8, D), ('bem2', 'bell', 1760, 520, 110, 6, 237.0, D)]))
add('bass-drop', 237.0); add('sparkle', 236.9); add('pop', 236.75, 237.64, 238.1); add(felt, 237.9); add('mouse-click', 238.7, 239.2); add(paper, 239.44); add('chime', 240.2)

# ------------------------------------------------------------------ framing: 100% asli; close-up hanya yang naskah minta
REG = [(0, 1.0), (221.38, 1.12)]
def reg(t): return [s for a, s in REG if a <= t + .01][-1]
ths = [round(s.t0, 2) for s in SEG if s.kind == 'th']
inbr = lambda t: any(s.t0 - .05 <= t <= s.t1 + .05 for s in SEG if s.kind == 'br')
PUNCH = [(t, reg(t), 0) for t in sorted(set(ths + [a for a, _ in REG])) if t in ths]
PUNCH += [(round(a - .45, 2), s, 1.1) for a, s in REG if a > 0 and not inbr(a) and round(a, 2) not in ths]
PUNCH.sort()

TG = {k: v + 3.5 for k, v in voxlib.TGT.items()}; TG.update({"typing": -26, "notification": -25, "error": -22, "sparkle": -24})
TG.update(use_file_transition(P, SEG))      # tanpa .vox/transition.json -> robekan gambar voxlib biasa

CHAPTERS = {'labels': ['① Priority Queue', '② Kenalan Heap', '③ Membangun Heap', '④ Ambil Data Prioritas', '⑤ Seberapa Cepat?'],
            'start': 21.75, 'active': [(21.75, 0), (44.2, 1), (74.85, 2), (122.9, 3), (178.1, 4)]}

build(P, SEG, D, VD, sfx=SFX, punch=PUNCH, chapters=CHAPTERS, face=f"{Z['face'][0]}px {Z['face'][1]}px", sfx_targets=TG, base=1.0)
if LOGO: add_logo(P, D, LOGO)
BGM = (sorted(glob.glob(f'{P}/assets/bgm/*.wav')) or [None])[0]      # dari scripts/bgm.mjs; pilih yang cocok
if BGM: add_bgm(P, BGM, D, end_t=236.62)
add_shift(P, SHIFT)
print('build selesai', len(SEG), 'segmen,', add_file_transition(P, SEG), 'transisi file')

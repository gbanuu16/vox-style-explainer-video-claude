#!/usr/bin/env python3
"""WORKED EXAMPLE (lolos QA + dirender): "Balanced Tree & B+Tree" Scene 1-3, 76.4 dtk, 10 segmen.
Salin pola ini untuk video baru: satu TH(...) / BR(...) per segmen, waktu ABSOLUT (detik master th.mp4),
diambil dari .vox/words.txt (kata@detik). Jalankan:  python3 .vox/beats.py
"""
import os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/vox-talkinghead-edit/scripts'))
from voxlib import *   # TH, BR, build, clip, st, ic, nd, edges, path, bx, bxw

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VD = 74.70            # durasi master assets/th.mp4
D = 76.4              # durasi video (B-roll penutup ditahan ~1.7 dtk setelah suara habis)

# ------------------------------------------------------------------ geometry
SKEW1 = [(980 + 160 * i, 240 + 155 * i) for i in range(5)]
BAL = {3: (560, 400), 2: (400, 560), 4: (720, 560), 1: (300, 720), 5: (820, 720)}
SKEW3 = [(1110 + 120 * i, 360 + 110 * i) for i in range(5)]
RW, BH = bxw(2), 138
SW6 = 105; LW = bxw(3, SW6)
RX, RY, LY = 960 - RW // 2, 300, 620
LCX = [470, 960, 1450]; LX = [c - LW // 2 for c in LCX]
RCW = 580; bw3 = bxw(3, 90, 8, 12)

SEG = []
# ================================================================== S1 TH 0-3.45  cold open
SEG.append(TH(0, 3.45, clip('t0', 0, 3.45, '\n'.join([
    f'<div id="t0a" class="dk s" style="left:110px;top:150px">{ic("rewind",54)} Lanjutan video BST</div>',
    '<div id="t0b" class="sk" style="left:110px;top:256px;font-size:64px">1, 2, 3, 4, 5</div>',
    '<div id="t0c" class="tag y" style="left:124px;top:400px">data masuk udah urut</div>',
    st('t0t', 'tree', 1480, 200, 150)]), 10), r"""
 SLAP('#t0a',.1,-1.5); TEAR('#t0b',1.3,-1.5); POP('#t0c',1.95,-3); POP('#t0t',.6,8); FLOAT('#t0t',1.3,3.0);
"""))
# ================================================================== S2 BR 3.45-10.62  BST miring (flashback)
h = ['<div id="b1bd" class="board" style="left:760px;top:120px;width:960px;height:860px"></div>',
     f'<div id="b1a" class="dk s" style="left:200px;top:140px">{ic("rewind",58)} Video kemarin: BST</div>',
     '<div id="b1row" style="position:absolute;left:214px;top:258px;display:flex;gap:16px">' + ''.join(f'<i id="b1q{i}" class="sl" style="width:84px;height:84px;font-size:46px">{i}</i>' for i in range(1, 6)) + '</div>',
     '<div id="b1t" class="tag y" style="left:214px;top:376px">data masuk udah urut</div>',
     edges('b1e', list(zip(SKEW1, SKEW1[1:]))),
     '<svg class="dr" viewBox="0 0 1920 1080"><ellipse id="b1ring" class="red" pathLength="1" cx="1300" cy="550" rx="600" ry="118" transform="rotate(44 1300 550)"/></svg>']
for i, (x, y) in enumerate(SKEW1):
    h += [nd(f'b1n{i+1}', x, y, i + 1, ring=True), f'<div id="b1l{i+1}" class="tag" style="left:790px;top:{y-24}px;font-size:28px;padding:0 12px">Level {i+1}</div>']
h += [st('b1ok', 'check', 1640, 790, 74), '<div id="b1lv" class="tag y" style="left:1160px;top:900px">5 level</div>',
      '<div id="b1h" class="dk h" style="left:180px;top:160px;font-size:70px">Miring = <span id="b1m" class="mk">lambat</span></div>',
      st('b1sad', 'sad', 560, 600, 130),
      '<div id="b1k" class="dk s" style="left:180px;top:350px">cari 5 = <span class="w">5 kali cek</span></div>',
      '<div id="b1c" class="ch yl" style="left:190px;top:470px"><i></i>O(n) <small>bisa sampai</small></div>']
SEG.append(BR(3.45, 10.62, clip('b1', 3.45, 10.62, '\n'.join(h)), r"""
 cam(3.7,1.05,1200,560,1.6); cam(7.1,1.0,960,540,.7); cam(8.3,1.05,1250,560,.8); cam(9.2,1.0,960,540,.6);
 IN('#b1bd',3.5,{y:40},{y:0},.6); SLAP('#b1a',3.55,-2);
 [1,2,3,4,5].forEach((i,k)=>POP('#b1q'+i,3.7+k*.05,0)); TEAR('#b1t',3.95,-2);
 [4.0,4.3,4.6,4.9,5.2].forEach((t,i)=>{tl.to('#b1q'+(i+1),{opacity:.35,scale:.86,duration:.2},t);POP('#b1n'+(i+1),t,0);IN('#b1l'+(i+1),t+.05,{x:-30},{x:0,rotation:-2},.45);if(i)DRAW('#b1e-'+(i-1),t-.14,.28)});
 DRAW('#b1ring',5.5,.6); POP('#b1lv',5.85,-4);
 PEEL(['#b1a','#b1row','#b1t'],7.15);
 SLAP('#b1h',7.45,-1); MARK('#b1m',7.85); POP('#b1sad',8.0,8); SHAKE('#b1sad',8.7,-12,5);
 TEAR('#b1k',8.35,-1);
 [8.5,8.66,8.82,8.98,9.14].forEach((t,i)=>RING('#b1n'+(i+1)+' .rg',t,i<4?.5:1.2));
 POP('#b1ok',9.25,8); POP('#b1c',9.3,-3);
""", mid=[('m1', 'rewind', 46, 600, 130, -7, 3.6, 10.5), ('m2', 'play', 1750, 150, 120, 6, 3.8, 10.5), ('m3', 'mag', 1754, 830, 112, -8, 8.4, 10.5)]))
# ================================================================== S3 TH 10.62-20.25  pertanyaan + Balanced Tree
SEG.append(TH(10.62, 20.25, clip('t2', 10.62, 20.25, '\n'.join([
    '<div id="t2a" class="dk h" style="left:110px;top:150px;font-size:80px;line-height:1.15">Gimana biar<br>tetep <span id="t2m" class="mk">rapi</span>?</div>',
    st('t2q', 'q', 1480, 150, 200)]
    + [f'<div id="t2o{i}" class="sk" style="left:{x}px;top:{y}px;font-size:34px;padding:8px 22px">{txt}</div>' for i, (txt, x, y) in enumerate([("1,2,3,4,5", 120, 412), ("5,2,4,1,3", 170, 492), ("3,1,4,5,2", 220, 572)])]
    + [st('t2sh', 'shuffle', 560, 470, 110),
       '<div id="t2b" class="dk h" style="left:110px;top:170px;font-size:88px"><span id="t2n" class="mk">Balanced</span> Tree</div>',
       st('t2sc', 'scale', 1420, 170, 300),
       '<div id="t2c" class="dk s" style="left:110px;top:350px;font-size:38px;line-height:1.3">salah satunya, yang paling sering<br>dipakai di <span class="w">dunia nyata</span></div>',
       st('t2db', 'db', 140, 500, 100), st('t2fo', 'folder', 280, 515, 122)]), 11), r"""
 SLAP('#t2a',10.95,-1); POP('#t2q',11.0,10); SHAKE('#t2q',11.7,-8,5); MARK('#t2m',12.6);
 [0,1,2].forEach(i=>IN('#t2o'+i,13.05+i*.14,{x:-40,rotation:-8},{x:0,rotation:[-3,2,-2][i]},.45,'back.out(2)'));
 POP('#t2sh',13.5,8);
 PEEL(['#t2a','#t2q','#t2o0','#t2o1','#t2o2','#t2sh'],14.3);
 SLAP('#t2b',15.9,-1); MARK('#t2n',16.45); POP('#t2sc',15.95,4); BALANCE('#t2sc',16.25); FLOAT('#t2sc',17.5,19.7,8);
 TEAR('#t2c',17.3,-1); POP('#t2db',18.4,-6); POP('#t2fo',18.6,6);
"""))
# ================================================================== S4 BR 20.25-22.4  judul
SEG.append(BR(20.25, 22.4, clip('b2', 20.25, 22.4, '\n'.join([
    '<div id="b2s" class="dk s ct" style="top:190px;font-size:38px">salah satu yang paling sering dipakai di dunia nyata</div>',
    '<div id="b2a" class="dk h ct" style="top:330px;font-size:96px">Balanced Tree &amp;</div>',
    '<div id="b2b" class="dk h ct" style="top:500px;font-size:170px"><span id="b2m" class="mk">B+Tree</span></div>',
    st('b2t', 'tree', 330, 420, 190), st('b2sc', 'scale', 1390, 450, 260)])), r"""
 cam(20.3,1.06,960,500,2.0,'sine.inOut');
 TEAR('#b2s',20.28,-1); SLAP('#b2a',20.32,-1.5);
 IN('#b2b',20.4,{scale:.3,rotation:-8},{scale:1,rotation:-1,duration:.7,ease:'back.out(1.8)'}); MARK('#b2m',20.85);
 POP('#b2t',20.55,-8); POP('#b2sc',20.7,6); BALANCE('#b2sc',21.0);
""", mid=[('m4', 'tree', 60, 820, 120, -6, 20.3, 22.35), ('m5', 'minitree', 1744, 820, 140, 5, 20.5, 22.35), ('m5b', 'db', 60, 170, 104, -6, 20.6, 22.35), ('m5c', 'folder', 1752, 170, 128, 6, 20.7, 22.35)]))
# ================================================================== S5 TH 22.4-26.36  sifat
SEG.append(TH(22.4, 26.36, clip('t3', 22.4, 26.36, '\n'.join([
    '<div id="t3a" class="dk s" style="left:110px;top:140px">Balanced Tree itu…</div>',
    '<div id="t3b" class="tag" style="left:124px;top:250px;font-size:32px">nama satu struktur data</div>',
    path('t3x', 'M134 282C260 274 420 270 610 262'),
    '<div id="t3c" class="dk h" style="left:110px;top:340px;font-size:112px">= <span id="t3m" class="mk">SIFAT</span></div>',
    path('t3o', 'M330 352C200 360 186 470 262 506C360 548 560 540 640 500C720 456 690 360 560 344C470 334 380 340 300 362'),
    st('t3t', 'tag', 700, 380, 120), st('t3sc', 'scale', 1430, 190, 280)]), 12), r"""
 SLAP('#t3a',22.5,-1.5); TEAR('#t3b',23.15,-2); DRAW('#t3x',23.7,.35);
 SLAP('#t3c',24.85,-1); MARK('#t3m',25.15); DRAW('#t3o',25.4,.5); POP('#t3t',25.2,10);
 POP('#t3sc',22.6,4); FLOAT('#t3sc',23.3,25.8,8);
"""))
# ================================================================== S6 BR 26.36-33.5  rapi vs miring
h = ['<div id="b3bd" class="board" style="left:200px;top:240px;width:1520px;height:790px"></div>',
     '<div id="b3h" class="dk h ct" style="top:118px;font-size:60px">Tinggi tetap ≈ <span class="mo b">log n</span>, apapun urutannya</div>',
     edges('b3e', [(BAL[3], BAL[2]), (BAL[3], BAL[4]), (BAL[2], BAL[1]), (BAL[4], BAL[5])])]
h += [nd(f'b3n{v}', *BAL[v], v) for v in (3, 2, 4, 1, 5)]
h += [st('b3ok', 'check', 690, 290, 84), '<div id="b3v1" class="tag" style="left:860px;top:520px;font-size:28px;padding:0 12px">3 level</div>',
      edges('b3s', list(zip(SKEW3, SKEW3[1:])), w=6)]
h += [nd(f'b3m{i+1}', x, y, i + 1, d=92) for i, (x, y) in enumerate(SKEW3)]
h += ['<div id="b3v2" class="tag" style="left:1200px;top:770px;font-size:28px;padding:0 12px">5 level</div>',
      '<div id="b3l1" class="tag" style="left:270px;top:880px">Balanced</div>',
      '<div id="b3c1" class="ch bl" style="left:530px;top:866px"><i></i>O(log n)</div>',
      '<div id="b3l2" class="tag" style="left:1040px;top:880px">BST biasa: miring</div>',
      '<div id="b3c2" class="ch yl" style="left:1460px;top:866px"><i></i>O(n)</div>']
SEG.append(BR(26.36, 33.5, clip('b3', 26.36, 33.5, '\n'.join(h)), r"""
 cam(26.5,1.05,620,520,1.0); cam(30.25,1.0,960,540,.8); cam(30.6,1.04,1250,540,1.2);
 IN('#b3bd',26.4,{y:40},{y:0},.6);
 [[3,26.5],[2,26.65],[4,26.75],[1,26.9],[5,27.0]].forEach(([v,t])=>POP('#b3n'+v,t,0));
 [26.6,26.7,26.85,26.95].forEach((t,i)=>DRAW('#b3e-'+i,t,.3));
 POP('#b3ok',27.75,6); TEAR('#b3l1',28.0,-2); SLAP('#b3h',28.95,-1); POP('#b3v1',29.3,-3); POP('#b3c1',29.55,-2);
 [30.55,30.68,30.81,30.94,31.07].forEach((t,i)=>{POP('#b3m'+(i+1),t,0); if(i)DRAW('#b3s-'+(i-1),t-.1,.25)});
 POP('#b3v2',31.25,3); TEAR('#b3l2',31.4,2); POP('#b3c2',31.65,2);
""", mid=[('m6', 'funnel', 50, 470, 120, 6, 30.5, 33.45), ('m7', 'ruler', 66, 120, 70, -3, 28.9, 33.45), ('m8', 'minitree', 1748, 470, 136, -5, 27.8, 33.45)]))
# ================================================================== S7 TH 33.5-43.1  AVL / Red-Black / rotasi
SEG.append(TH(33.5, 43.1, clip('t4', 33.5, 43.1, '\n'.join([
    '<div id="t4a" class="dk s" style="left:110px;top:140px">Contohnya:</div>',
    f'<div id="t4b" class="pw kc" style="left:124px;top:240px">AVL Tree {ic("rotate",50)}</div>',
    f'<div id="t4c" class="pw kc" style="left:124px;top:384px">Red-Black Tree {ic("rotate",50)}</div>',
    '<div id="t4d" class="tag y" style="left:128px;top:540px;font-size:30px">= BST yang otomatis balanced</div>',
    '<div id="t4e" class="dk h" style="left:1430px;top:150px;font-size:76px">Rotasi</div>',
    '<div id="t4f" class="tag" style="left:1440px;top:290px;font-size:28px">(dibahas di video lain)</div>',
    st('t4r', 'rotate', 1560, 380, 170), st('t4n', 'newdata', 1450, 600, 150)]), 13), r"""
 SLAP('#t4a',33.55,-1.5); POP('#t4b',34.45,-2); POP('#t4c',35.47,2); TEAR('#t4d',37.1,-1);
 SLAP('#t4e',39.2,2); POP('#t4r',39.3,0); tl.to('#t4r',{rotation:720,duration:2.4,ease:'power2.inOut'},39.7);
 TEAR('#t4f',39.8,1); POP('#t4n',41.85,-6); tl.fromTo('#t4n',{x:0},{x:18,duration:.35,yoyo:true,repeat:1,ease:'sine.inOut'},42.0);
"""))
# ================================================================== S8 BR 43.1-45.85  fokus ke B+Tree
SEG.append(BR(43.1, 45.85, clip('b4', 43.1, 45.85, '\n'.join([
    f'<div id="b4a" class="pw kc" style="left:470px;top:250px">AVL Tree {ic("rotate",50)}</div>',
    f'<div id="b4b" class="pw kc" style="left:1000px;top:250px">Red-Black Tree {ic("rotate",50)}</div>',
    '<div id="b4c" class="dk h ct" style="top:500px;font-size:160px"><span id="b4m" class="mk">B+Tree</span></div>',
    st('b4x', 'box3', 1330, 700, 230)])), r"""
 cam(44.9,1.06,960,600,.6);
 POP('#b4a',43.15,-3); POP('#b4b',43.3,3);
 tl.to(['#b4a','#b4b'],{opacity:.12,scale:.82,y:-50,duration:.45,ease:'power2.in'},44.6);
 IN('#b4c',45.05,{scale:.25,rotation:-8},{scale:1,rotation:-1,duration:.6,ease:'back.out(1.8)'}); MARK('#b4m',45.3); POP('#b4x',45.35,8);
""", mid=[('m9', 'rotate', 70, 760, 120, -8, 43.2, 45.8), ('m10', 'box3', 1730, 790, 160, 6, 44.75, 45.8)]))
# ================================================================== S9 TH 45.85-62.25  BST vs B+Tree (kartu di kiri-kanan wajah)
SEG.append(TH(45.85, 62.25, clip('t5', 45.85, 62.25, '\n'.join([
    '<div id="t5a" class="dk s" style="left:110px;top:140px">B+Tree itu…</div>',
    '<div id="t5b" class="dk h" style="left:110px;top:240px;font-size:76px;line-height:1.15"><span id="t5m" class="mk">beda</span> bentuk<br>dari BST</div>',
    st('t5bx', 'box3', 1460, 220, 230), st('t5nd', 'node', 1500, 420, 110),
    '<div id="t5L" class="pw" style="left:80px;top:140px;width:560px;height:620px"><div class="tag" style="left:28px;top:26px">BST</div>'
    '<svg class="dr" style="width:560px;height:620px" viewBox="0 0 560 620"><path id="t5le0" pathLength="1" stroke="#6E6A62" stroke-width="7" d="M280 170L160 330"/><path id="t5le1" pathLength="1" stroke="#6E6A62" stroke-width="7" d="M280 170L400 330"/></svg>'
    + nd('t5n1', 280, 170, 3, d=120) + nd('t5n2', 160, 330, 1, d=96) + nd('t5n3', 400, 330, 5, d=96) +
    '<div id="t5L1" class="cap" style="top:430px">1 angka per kotak</div><div id="t5L2" class="cap" style="top:510px">maks <b id="t5Lh" class="hi">2 anak</b></div></div>',
    f'<div id="t5R" class="pw" style="left:1290px;top:140px;width:{RCW}px;height:620px"><div class="tag" style="left:28px;top:26px">B+Tree</div>'
    f'<svg class="dr" style="width:{RCW}px;height:620px" viewBox="0 0 {RCW} 620">'
    + ''.join(f'<path id="t5re{i}" pathLength="1" stroke="#6E6A62" stroke-width="6" d="M{RCW/2-120+80*i:.0f} 228L{70+147*i:.0f} 316"/>' for i in range(4)) + '</svg>'
    + f'<div id="t5rb" class="bx" style="left:{RCW//2 - bw3//2}px;top:118px;padding:12px;gap:8px">' + ''.join(f'<i class="sl" style="width:90px;height:84px;font-size:46px">{v}</i>' for v in (10, 20, 30)) + '</div>'
    + ''.join(f'<div id="t5rc{i}" class="bx" style="left:{70+147*i-50:.0f}px;top:316px;padding:8px;gap:6px"><i class="sl" style="width:84px;height:52px;font-size:30px">·</i></div>' for i in range(4))
    + '<div id="t5R1" class="cap" style="top:430px">banyak angka per kotak</div><div id="t5R2" class="cap" style="top:510px">bisa <b id="t5Rh" class="hi">&gt; 2 anak</b></div></div>',
    '<div id="t5vs" class="dk s" style="left:888px;top:150px;font-size:52px">VS</div>']), 14), r"""
 SLAP('#t5a',45.95,-1.5); SLAP('#t5b',47.25,-1); MARK('#t5m',47.6); POP('#t5bx',47.4,6); POP('#t5nd',47.7,-6);
 PEEL(['#t5a','#t5b','#t5bx','#t5nd'],49.05);
 IN('#t5L',49.4,{x:-140,rotation:-5},{x:0,rotation:-1.5},.7,'back.out(1.4)');
 POP('#t5n1',49.6,0); DRAW('#t5le0',49.85,.25); DRAW('#t5le1',49.95,.25); POP('#t5n2',50.05,0); POP('#t5n3',50.15,0);
 IN('#t5L1',52.1,{y:20},{y:0},.45); IN('#t5L2',53.25,{y:20},{y:0},.45); HI('#t5Lh',53.95);
 tl.fromTo(['#t5n2','#t5n3'],{scale:1},{scale:1.18,duration:.16,yoyo:true,repeat:1,ease:'power2.out'},54.4);
 IN('#t5R',55.85,{x:140,rotation:5},{x:0,rotation:1.5},.7,'back.out(1.4)'); POP('#t5rb',56.1,0);
 [0,1,2,3].forEach(i=>{DRAW('#t5re'+i,56.35+i*.08,.25);POP('#t5rc'+i,56.45+i*.08,0)});
 POP('#t5vs',56.3,-4);
 IN('#t5R1',58.6,{y:20},{y:0},.45); IN('#t5R2',60.6,{y:20},{y:0},.45); HI('#t5Rh',61.1);
 tl.fromTo(['#t5rc0','#t5rc1','#t5rc2','#t5rc3'],{y:0},{y:-14,duration:.14,yoyo:true,repeat:1,stagger:.06,ease:'power2.out'},60.75);
"""))
# ================================================================== S10 BR 62.25-76.4  struktur B+Tree (penutup)
h = ['<div id="b6bd" class="board" style="left:200px;top:180px;width:1520px;height:850px"></div>',
     '<div id="b6h" class="dk s" style="left:250px;top:228px">Bentuk B+Tree</div>',
     edges('b6e', [((960 - 110 + 110 * i, RY + BH), (LCX[i], LY)) for i in range(3)]),
     edges('b6k', [((LX[0] + LW + 6, LY + BH // 2), (LX[1] - 10, LY + BH // 2)), ((LX[1] + LW + 6, LY + BH // 2), (LX[2] - 10, LY + BH // 2))], color="#D9D6CE", w=8, cls="dsh"),
     '<svg class="dr" viewBox="0 0 1920 1080">' + ''.join(f'<path id="b6ah{i}" stroke="#D9D6CE" stroke-width="8" d="M{x-18} {LY+BH//2-15}L{x} {LY+BH//2}L{x-18} {LY+BH//2+15}"/>' for i, x in enumerate([LX[1] - 8, LX[2] - 8])) + '</svg>',
     bx('b6rt', RX, RY, [20, 40]), f'<div id="b6rb" class="tag wb" style="left:{RX-150}px;top:{RY+44}px">ROOT</div>']
h += [bx(f'b6lf{i+1}', LX[i], LY, v, sw=SW6, fs=56) for i, v in enumerate([[5, 10, 15], [20, 25, 30], [40, 45, 50]])]
h += ['<div id="b6l" class="dk s ct" style="top:812px">Leaf = <span id="b6lm" class="mk">data asli</span> di sini</div>', st('b6leaf', 'leaf', 1300, 790, 104),
      f'<div id="b6p" class="dk s" style="left:{RX+RW+44}px;top:{RY+10}px">{ic("sign",44)} penunjuk arah</div>',
      f'<div id="b6i" class="tag" style="left:{RX+RW+60}px;top:{RY+104}px;font-size:28px">internal node</div>',
      '<div id="b6c" class="dk s ct" style="top:812px">Leaf saling <span id="b6cm" class="mk">terhubung</span></div>', st('b6ch', 'chain', 1290, 806, 120),
      '<div id="b6r" class="tag y ct" style="top:916px">berurutan dari kiri → kanan</div>', st('b6ar', 'arrow', 1300, 908, 120)]
SEG.append(BR(62.25, D, clip('b6', 62.25, D, '\n'.join(h)), r"""
 cam(63.8,1.04,960,560,.8); cam(65.9,1.06,960,420,.8); cam(69.6,1,960,540,.8); cam(71.5,1.05,960,600,.9); cam(74.3,1.0,960,540,2.0,'sine.inOut');
 IN('#b6bd',62.3,{y:40},{y:0},.6); SLAP('#b6h',62.35,-1.5); POP('#b6rt',62.5,0);
 [0,1,2].forEach(i=>DRAW('#b6e-'+i,62.75+i*.08,.35));
 ['#b6lf1','#b6lf2','#b6lf3'].forEach((e,i)=>POP(e,62.95+i*.12,0));
 [1,2,3].forEach(i=>RING('#b6lf'+i+' .rg',63.95+(i-1)*.08,1.9));
 SLAP('#b6l',65.2,-1); MARK('#b6lm',65.5); POP('#b6leaf',65.45,-12); PEEL(['#b6l','#b6leaf'],69.55);
 RING('#b6rt .rg',66.0,3.4); POP('#b6rb',66.3,-4); TEAR('#b6p',68.35,-1.5); POP('#b6i',68.8,2);
 [0,1].forEach(i=>{DASH('#b6k-'+i,71.65+i*.25);tl.fromTo('#b6ah'+i,{opacity:0},{opacity:1,duration:.2},71.95+i*.25)});
 tl.to(['#b6k-0','#b6k-1'],{strokeDashoffset:-1.4,duration:4.4,ease:'none'},72.3);
 SLAP('#b6c',71.7,-1); MARK('#b6cm',72.05); POP('#b6ch',72.2,-8);
 [1,2,3].forEach((i,k)=>RING('#b6lf'+i+' .rg',73.65+k*.32,.45));
 TEAR('#b6r',73.7,-1.5); POP('#b6ar',74.0,4); tl.fromTo('#b6ar',{x:0},{x:26,duration:.5,ease:'sine.inOut',yoyo:true,repeat:3},74.6);
""", mid=[('m11', 'stack', 50, 520, 118, 7, 62.6, 76.4), ('m12', 'branch', 1744, 520, 140, -5, 62.9, 76.4)]))

# ------------------------------------------------------------------ punch-ins (CONTOH LAMA era framing 120% — sekarang pakai pola REG di beats_blank.py: dasar 1.0, zoom halus)
PUNCH = [(0, 1.0, 0), (0.3, 1.05, 3.0), (10.62, 1.0, 0), (12.6, 1.12, .35), (14.56, 1.04, 0), (15.95, 1.14, .35),
         (17.24, 1.0, 0), (17.3, 1.06, 2.9), (22.40, 1.08, 0), (24.85, 1.16, .35), (33.50, 1.0, 0), (36.42, 1.08, 0),
         (39.2, 1.15, .35), (40.9, 1.04, 1.6), (45.85, 1.06, 0), (47.25, 1.13, .35), (49.4, 1.0, .7), (55.9, 1.035, 5.5)]

# ------------------------------------------------------------------ SFX (nama file di assets/sfx tanpa .mp3, detik)
SFX = []
def add(n, *ts):
    for k, t in enumerate(ts): SFX.append((n[k % len(n)] if isinstance(n, list) else n, t))
paper, felt, mc = ['paper-spread', 'paper-spread-2'], ['felt-pen', 'felt-pen-2'], ['mouse-click', 'mouse-click-2']
add(paper, .1, 1.3); add('pop', .6, 1.95)
add(paper, 3.55); add('click-soft', 3.7, 3.95); add(mc, 4.0, 4.3, 4.6, 4.9, 5.2); add(felt, 5.5); add('pop', 5.85)
add('buzz', 7.5); add(paper, 7.45); add(felt, 7.85); add('pop', 8.0); add(paper, 8.35)
add('click-soft', 8.5, 8.66, 8.82, 8.98, 9.14); add('slowdown', 9.25); add('pop', 9.3)
add(paper, 10.95); add('pop', 11.0); add(felt, 12.6); add('click-soft', 13.05, 13.19, 13.33); add('pop', 13.5)
add(paper, 15.9); add('ding-kecil', 16.3); add(felt, 16.45); add(paper, 17.3); add('pop', 18.4, 18.6)
add('bass-drop', 20.32); add(felt, 20.85); add('pop', 20.55, 20.7)
add(paper, 22.5, 23.15); add(felt, 23.7); add('ding-serius', 24.85); add(felt, 25.15, 25.4); add('pop', 25.2)
add(mc, 26.5, 26.75, 27.0); add('ding-kecil', 27.75); add(paper, 28.0, 28.95); add('pop', 29.3, 29.55)
add(mc, 30.55, 30.81, 31.07); add('pop', 31.25); add(paper, 31.4); add('pop', 31.65)
add(paper, 33.55); add('pop', 34.45, 35.47); add(paper, 37.1, 39.2); add('whoosh-short', 39.7); add('click-soft', 39.8); add('pop', 41.85)
add('pop', 43.15, 43.3); add('whoosh-short', 44.55); add('ding-kecil', 45.15); add(felt, 45.3)
add(paper, 45.95, 47.25); add(felt, 47.6); add('pop', 47.4, 47.7)
add('whoosh-short', 49.35); add('pop', 49.6); add(mc, 50.05, 50.15); add('click-soft', 52.1, 53.25); add(felt, 53.95)
add('whoosh-short', 55.8); add('pop', 56.1, 56.3); add(mc, 56.45, 56.53, 56.61, 56.69); add('click-soft', 58.6, 60.6); add(felt, 61.1)
add(paper, 62.35); add('pop', 62.5); add(mc, 62.95, 63.07, 63.19); add('click-soft', 63.95)
add('ding-kecil', 65.2); add(felt, 65.5); add('pop', 65.45); add('click-soft', 66.0); add('pop', 66.3)
add('ding-kecil', 68.35); add('pop', 68.8); add(felt, 71.65); add('chime', 71.7); add(felt, 72.05); add('pop', 72.2)
add('click-soft', 73.65, 73.97, 74.29); add(paper, 73.7); add('pop', 74.0)

CHAPTERS = {'labels': ['① Balanced Tree', '② Kenalan B+Tree', '③ Membangun B+Tree', '④ Mencari Data', '⑤ Seberapa Cepat?'],
            'start': 22.4, 'active': [(22.4, 0), (45.85, 1)]}

build(P, SEG, D, VD, sfx=SFX, punch=PUNCH, chapters=CHAPTERS)

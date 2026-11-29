#!/usr/bin/env python3
"""voxlib — engine for 16:9 talking-head + Vox-collage B-roll videos in HyperFrames.

A project's `.vox/beats.py` imports this module, declares SEGMENTS (alternating talking-head
and B-roll, absolute master times), SFX cues, punch-ins and chapters, then calls `build(...)`.

Every segment becomes its own sub-composition (compositions/sNN-th.html / sNN-br.html), mounted
only around its own time window, so a long multi-scene video never piles every heavy element
into one composition. Inside a segment you write ABSOLUTE master times; voxlib shifts them.

Generated per B-roll segment: paper desk + sheet + lined paper + drifting red ring / disc,
edge stickers that pop + float, 3-layer parallax camera, and the drawn torn-paper transition
(tear in from the left at the segment start, tear away to the right at its end).
Generated per talking-head segment: left text-column shade, auto peel of every overlay before
the next tear. Global: punch-ins on the camera (base framing = original footage, 100%) with a settle after every tear,
chapter strip, SFX mix ducked under the talent's voice.
"""
import json, os, re, subprocess

W, H = 1920, 1080
TEAR_LEAD = .42          # a tear starts this long before the switch time
TEAR_DUR = .85           # sweep length
PAD = .55                # extra mount time around each segment

# ============================================================== sticker library (series SVG cut-outs)
SV = {
 'rewind': ('0 0 64 44', '<rect x="2" y="2" width="60" height="40" rx="8" fill="#1c1b17" stroke="#111" stroke-width="3"/><path d="M31 12L15 22L31 32ZM49 12L33 22L49 32Z" fill="#F4C70F" stroke="#111" stroke-width="2" stroke-linejoin="round"/>'),
 'play': ('0 0 60 44', '<rect x="2" y="2" width="56" height="40" rx="8" fill="#E4372B" stroke="#111" stroke-width="3"/><path d="M24 12L40 22L24 32Z" fill="#F4F0E4" stroke="#111" stroke-width="2" stroke-linejoin="round"/>'),
 'mag': ('0 0 56 56', '<circle cx="22" cy="22" r="16" fill="#F4F0E4" stroke="#111" stroke-width="4"/><path d="M34 34L52 52" stroke="#111" stroke-width="7" stroke-linecap="round"/><path d="M14 16Q17 11 23 10" stroke="#9D78F2" stroke-width="3" fill="none" stroke-linecap="round"/>'),
 'q': ('0 0 50 60', '<path d="M4 6L46 2L44 56L6 58Z" fill="#F4C70F" stroke="#111" stroke-width="3" stroke-linejoin="round"/><path d="M17 22Q17 12 25 12Q34 12 34 21Q34 27 26 30V36" stroke="#111" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="26" cy="46" r="3.4" fill="#111"/>'),
 'shuffle': ('0 0 60 56', '<rect x="2" y="2" width="56" height="52" rx="6" fill="#F4F0E4" stroke="#111" stroke-width="3"/><path d="M10 18H22Q30 18 34 28Q38 38 46 38H50M10 38H22Q28 38 31 32M37 24Q40 18 46 18H50" stroke="#111" stroke-width="3.6" fill="none" stroke-linecap="round"/><path d="M44 12L51 18L44 24M44 32L51 38L44 44" stroke="#E4372B" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
 'tree': ('0 0 60 64', '<path d="M27 40H33V60H27Z" fill="#8a5a2b" stroke="#111" stroke-width="2.6"/><circle cx="30" cy="22" r="17" fill="#6fae4f" stroke="#111" stroke-width="3"/><circle cx="18" cy="34" r="10" fill="#6fae4f" stroke="#111" stroke-width="3"/><circle cx="42" cy="34" r="10" fill="#6fae4f" stroke="#111" stroke-width="3"/>'),
 'minitree': ('0 0 64 52', '<rect x="2" y="2" width="60" height="48" rx="6" fill="#1c1b17" stroke="#111" stroke-width="3"/><path d="M32 15L18 36M32 15L46 36" stroke="#B9B4A8" stroke-width="2.6"/><g fill="#9D78F2" stroke="#F4F0E4" stroke-width="2.2"><circle cx="32" cy="15" r="7"/><circle cx="18" cy="36" r="7"/><circle cx="46" cy="36" r="7"/></g>'),
 'db': ('0 0 56 64', '<path d="M4 12V52Q28 64 52 52V12" fill="#F4F0E4" stroke="#111" stroke-width="3"/><path d="M4 26Q28 38 52 26M4 39Q28 51 52 39" fill="none" stroke="#111" stroke-width="3"/><ellipse cx="28" cy="12" rx="24" ry="8" fill="#9D78F2" stroke="#111" stroke-width="3"/>'),
 'folder': ('0 0 64 50', '<path d="M3 8Q3 4 7 4H24L29 10H57Q61 10 61 14V44Q61 47 57 47H7Q3 47 3 44Z" fill="#F4C70F" stroke="#111" stroke-width="3" stroke-linejoin="round"/><path d="M3 18H61" stroke="#111" stroke-width="3"/><g fill="#9D78F2" stroke="#111" stroke-width="1.8"><rect x="12" y="25" width="12" height="9" rx="2"/><rect x="27" y="25" width="12" height="9" rx="2"/><rect x="42" y="25" width="12" height="9" rx="2"/></g>'),
 'tag': ('0 0 64 44', '<path d="M4 8Q4 4 8 4H44L60 22L44 40H8Q4 40 4 36Z" fill="#F4C70F" stroke="#111" stroke-width="3" stroke-linejoin="round"/><circle cx="46" cy="22" r="4" fill="#F4F0E4" stroke="#111" stroke-width="2.4"/><path d="M12 17H32M12 27H26" stroke="#111" stroke-width="3" stroke-linecap="round"/>'),
 'ruler': ('0 0 30 120', '<rect x="3" y="3" width="24" height="114" rx="3" fill="#F4C70F" stroke="#111" stroke-width="3"/><path d="M3 18H14M3 33H19M3 48H14M3 63H19M3 78H14M3 93H19M3 108H14" stroke="#111" stroke-width="2.6"/>'),
 'funnel': ('0 0 60 60', '<path d="M6 8H54L36 30V50L24 56V30Z" fill="#F4F0E4" stroke="#111" stroke-width="3" stroke-linejoin="round"/><g fill="#9D78F2" stroke="#111" stroke-width="1.6"><rect x="11" y="1" width="9" height="9" rx="2"/><rect x="25" y="1" width="9" height="9" rx="2"/><rect x="39" y="1" width="9" height="9" rx="2"/></g>'),
 'rotate': ('0 0 60 60', '<circle cx="30" cy="30" r="27" fill="#1c1b17" stroke="#111" stroke-width="3"/><path d="M17 26A14 14 0 0 1 42 21M43 34A14 14 0 0 1 18 39" stroke="#F4C70F" stroke-width="4.4" fill="none" stroke-linecap="round"/><path d="M36 15L43 21L35 25M24 45L17 39L25 35" stroke="#F4C70F" stroke-width="4.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
 'newdata': ('0 0 64 52', '<rect x="2" y="2" width="60" height="48" rx="6" fill="#F4F0E4" stroke="#111" stroke-width="3"/><path d="M12 26H30M24 18L32 26L24 34" stroke="#111" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="45" cy="26" r="10" fill="#F08A24" stroke="#111" stroke-width="3"/>'),
 'node': ('0 0 60 60', '<circle cx="30" cy="30" r="26" fill="#9D78F2" stroke="#111" stroke-width="4"/><rect x="24" y="24" width="12" height="12" rx="3" fill="#F4F0E4"/>'),
 'box3': ('0 0 72 34', '<rect x="2" y="2" width="68" height="30" rx="5" fill="#9D78F2" stroke="#111" stroke-width="3.4"/><path d="M24.6 2V32M47.3 2V32" stroke="#111" stroke-width="2.4" opacity=".6"/><g fill="#F4F0E4"><rect x="8" y="12" width="10" height="10" rx="2.5"/><rect x="31" y="12" width="10" height="10" rx="2.5"/><rect x="54" y="12" width="10" height="10" rx="2.5"/></g>'),
 'branch': ('0 0 70 50', '<path d="M35 48V26M35 26L12 6M35 26L28 4M35 26L44 4M35 26L60 8" stroke="#8a5a2b" stroke-width="5" fill="none" stroke-linecap="round"/><g fill="#6fae4f" stroke="#111" stroke-width="2"><circle cx="12" cy="6" r="5"/><circle cx="28" cy="5" r="5"/><circle cx="44" cy="5" r="5"/><circle cx="60" cy="8" r="5"/></g>'),
 'stack': ('0 0 60 56', '<g stroke="#111" stroke-width="2.6"><rect x="4" y="34" width="52" height="16" rx="4" fill="#9D78F2"/><rect x="8" y="19" width="44" height="16" rx="4" fill="#F4C70F"/><rect x="12" y="4" width="36" height="16" rx="4" fill="#F4F0E4"/></g><g fill="#111"><rect x="20" y="10" width="20" height="4" rx="2"/><rect x="16" y="25" width="28" height="4" rx="2"/></g><g fill="#F4F0E4"><rect x="12" y="40" width="36" height="4" rx="2"/></g>'),
 'leaf': ('0 0 60 60', '<path d="M8 52C8 24 26 6 54 6C54 34 36 52 8 52Z" fill="#6fae4f" stroke="#111" stroke-width="3.4" stroke-linejoin="round"/><path d="M8 52L40 20M22 38H32M28 32V22" stroke="#111" stroke-width="2.6" stroke-linecap="round"/>'),
 'sign': ('0 0 60 64', '<path d="M28 6H34V62H28Z" fill="#8a5a2b" stroke="#111" stroke-width="2.6"/><path d="M8 10H46L56 18L46 26H8Z" fill="#F4C70F" stroke="#111" stroke-width="3" stroke-linejoin="round"/><path d="M52 32H14L4 40L14 48H52Z" fill="#F4F0E4" stroke="#111" stroke-width="3" stroke-linejoin="round"/>'),
 'chain': ('0 0 64 40', '<g fill="none" stroke="#111" stroke-width="5"><rect x="4" y="10" width="30" height="20" rx="10"/><rect x="30" y="10" width="30" height="20" rx="10"/></g><path d="M22 20H42" stroke="#F4C70F" stroke-width="5" stroke-linecap="round"/>'),
 'arrow': ('0 0 70 40', '<rect x="2" y="2" width="66" height="36" rx="6" fill="#1c1b17" stroke="#111" stroke-width="3"/><path d="M12 20H54M44 11L56 20L44 29" stroke="#F4C70F" stroke-width="4.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
 'sad': ('0 0 60 60', '<circle cx="30" cy="30" r="26" fill="#F4C70F" stroke="#111" stroke-width="3.4"/><path d="M17 22L25 26L17 30M43 22L35 26L43 30" stroke="#111" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M19 44Q24 38 30 41Q36 38 41 44" stroke="#111" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M46 10Q50 16 47 20" stroke="#4DA3FF" stroke-width="3" fill="#4DA3FF"/>'),
 'happy': ('0 0 60 60', '<circle cx="30" cy="30" r="26" fill="#F4C70F" stroke="#111" stroke-width="3.4"/><circle cx="21" cy="25" r="3.4" fill="#111"/><circle cx="39" cy="25" r="3.4" fill="#111"/><path d="M18 36Q30 50 42 36" stroke="#111" stroke-width="3.6" fill="none" stroke-linecap="round"/>'),
 'check': ('0 0 56 56', '<rect x="3" y="3" width="50" height="50" rx="10" fill="#2FA84F" stroke="#111" stroke-width="3.4"/><path d="M14 29L24 39L43 17" stroke="#fff" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
 'cross': ('0 0 56 56', '<rect x="3" y="3" width="50" height="50" rx="10" fill="#E4372B" stroke="#111" stroke-width="3.4"/><path d="M17 17L39 39M39 17L17 39" stroke="#fff" stroke-width="6.5" fill="none" stroke-linecap="round"/>'),
 'bolt': ('0 0 40 60', '<path d="M24 3L6 34h13l-4 23 20-33H21z" fill="#F4C70F" stroke="#111" stroke-width="3" stroke-linejoin="round"/>'),
 'clock': ('0 0 60 64', '<rect x="23" y="2" width="14" height="7" rx="2" fill="#111"/><circle cx="30" cy="37" r="23" fill="#fff" stroke="#111" stroke-width="3"/><circle cx="30" cy="37" r="17" fill="#F4C70F" stroke="#111" stroke-width="2"/><path d="M30 37V24M30 37l9 6" stroke="#111" stroke-width="3.5" stroke-linecap="round" fill="none"/>'),
 'code': ('0 0 70 50', '<rect x="3" y="3" width="64" height="44" rx="8" fill="#fff" stroke="#111" stroke-width="3"/><path d="M26 15L15 25L26 35M44 15L55 25L44 35" stroke="#111" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
 'chartup': ('0 0 100 70', '<rect x="2" y="2" width="96" height="66" rx="3" fill="#F4F0E4" stroke="#111" stroke-width="3"/><path d="M14 56V12M14 56H88" stroke="#111" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M16 52C30 30 50 22 84 18" stroke="#2B7FE0" stroke-width="4" stroke-linecap="round" fill="none"/><circle cx="84" cy="18" r="4" fill="#F4C70F" stroke="#111" stroke-width="2.5"/>'),
 'bars': ('0 0 70 50', '<rect x="2" y="2" width="66" height="46" rx="4" fill="#F4F0E4" stroke="#111" stroke-width="3"/><g stroke="#111" stroke-width="2" fill="#fff"><rect x="9" y="36" width="8" height="6"/><rect x="20" y="30" width="8" height="12"/><rect x="31" y="23" width="8" height="19"/><rect x="42" y="15" width="8" height="27"/><rect x="53" y="7" width="8" height="35" fill="#F4C70F"/></g>'),
 'hash': ('0 0 60 60', '<rect x="3" y="3" width="54" height="54" rx="10" fill="#1c1b17" stroke="#111" stroke-width="3"/><path d="M24 14L20 46M40 14L36 46M14 24H48M12 36H46" stroke="#3ED96B" stroke-width="5" stroke-linecap="round"/>'),
 'key': ('0 0 70 40', '<circle cx="18" cy="20" r="13" fill="#F4C70F" stroke="#111" stroke-width="3"/><circle cx="18" cy="20" r="4.5" fill="#F4F0E4" stroke="#111" stroke-width="2.4"/><path d="M31 20H64M52 20V30M60 20V28" stroke="#111" stroke-width="5" stroke-linecap="round"/>'),
 'scale': ('0 0 120 90', '<path d="M60 18V80M40 84H80" stroke="#111" stroke-width="5" stroke-linecap="round"/><g class="bm"><path d="M14 18H106" stroke="#111" stroke-width="5" stroke-linecap="round"/><g class="pl"><path d="M14 18L4 46M14 18L24 46" stroke="#111" stroke-width="2.6"/><path d="M2 46H26Q24 56 14 56Q4 56 2 46Z" fill="#F4C70F" stroke="#111" stroke-width="3"/></g><g class="pr"><path d="M106 18L96 46M106 18L116 46" stroke="#111" stroke-width="2.6"/><path d="M94 46H118Q116 56 106 56Q96 56 94 46Z" fill="#F4C70F" stroke="#111" stroke-width="3"/></g></g><circle cx="60" cy="18" r="6" fill="#E4372B" stroke="#111" stroke-width="3"/>'),
}

# ============================================================== HTML helpers (Python side)
def st(id_, k, x, y, w, rot=0, cls='cut', extra=''):
    """Sticker cut-out. Rotation is applied by POP(el,t,rot) in JS, not CSS."""
    vb, body = SV[k]
    return f'<svg id="{id_}" class="{cls}" style="left:{x}px;top:{y}px;width:{w}px{extra}" viewBox="{vb}">{body}</svg>'
def ic(k, w=54):
    """Inline icon inside a text plate (replaces emoji)."""
    vb, body = SV[k]
    return f'<svg class="ic" style="width:{w}px" viewBox="{vb}">{body}</svg>'
def nd(id_, x, y, v, d=110, fs=None, ring=False):
    """Purple circle node centred at x,y. ring=True adds a white 'compared' ring (.rg) for RING()."""
    fs = fs or int(d * .52)
    r = '<u class="rg"></u>' if ring else ''
    return f'<div id="{id_}" class="nd" style="left:{x-d/2:.0f}px;top:{y-d/2:.0f}px;width:{d}px;height:{d}px;font-size:{fs}px">{r}<b>{v}</b></div>'
def edges(id_, pairs, color="#8A877F", w=7, cls=""):
    """Straight solid edges (draw with DRAW('#id-i')). cls='dsh' = dashed link (animate dashoffset)."""
    p = ''.join(f'<path id="{id_}-{i}" class="{cls}" pathLength="1" stroke="{color}" stroke-width="{w}" d="M{a[0]} {a[1]}L{b[0]} {b[1]}"/>' for i, (a, b) in enumerate(pairs))
    return f'<svg class="dr" viewBox="0 0 1920 1080">{p}</svg>'
def path(id_, d, cls='red', w=None):
    """Free hand-drawn marker path (red by default) for DRAW()."""
    sw = f' stroke-width="{w}"' if w else ''
    return f'<svg class="dr" viewBox="0 0 1920 1080"><path id="{id_}" class="{cls}" pathLength="1"{sw} d="{d}"/></svg>'
def bx(id_, x, y, vals, sw=120, sh=110, fs=60, cls=''):
    """B+Tree style box: several purple slots in a paper box, with a .rg ring."""
    s = ''.join(f'<i class="sl" style="width:{sw}px;height:{sh}px;font-size:{fs}px">{v}</i>' for v in vals)
    return f'<div id="{id_}" class="bx {cls}" style="left:{x}px;top:{y}px">{s}<u class="rg"></u></div>'
def bxw(n, sw=120, gap=10, pad=14): return n * sw + (n - 1) * gap + 2 * pad
def clip(id_, t0, t1, inner, track=3):
    """A timed group inside a segment (absolute master times)."""
    return f'<div id="{id_}" class="clip" data-start="{t0:.2f}" data-duration="{t1-t0:.2f}" data-track-index="{track}">\n{inner}\n</div>'

# ============================================================== CSS
TEX = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.75 .55' numOctaves='3' seed='4' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .25 0 0 0 0 .22 0 0 0 0 .18 .9 0 0 0 -.28'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E\")"
CSS0 = r"""
@font-face{font-family:'Hira';src:local('HiraginoSans-W6'),local('Hiragino Sans W6'),local('Hiragino Sans');font-weight:600}
#root{position:absolute;inset:0;overflow:hidden;font:600 40px 'Hira',Poppins,sans-serif;letter-spacing:-3px;color:#111;background:transparent;--tex:__TEX__}
.lay{position:absolute;inset:0;transform-origin:0 0}
.clip{position:absolute;inset:0}
.ct{left:0;right:0;margin:0 auto;width:fit-content}
.dk{position:absolute;color:#F4C70F;text-shadow:2px 3px 2px rgba(0,0,0,.6);padding:14px 40px 18px;line-height:1.25;white-space:nowrap;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.35)) drop-shadow(10px 18px 20px rgba(0,0,0,.22))}
.dk::before{content:"";position:absolute;inset:-6px -20px;z-index:-1;background:var(--tex) 0 0/440px,#1c1b17;clip-path:var(--c1)}
.dk::after{content:"";position:absolute;inset:-18px -32px;z-index:-2;background:var(--tex) 0 0/440px,#F1EDE0;clip-path:var(--c2)}
.dk.s{font-size:44px;padding:10px 32px 14px}
.dk.h{font-size:88px}
.dk .w{color:#F2EFE6}
.mk{display:inline-block;padding:0 20px;color:#F4C70F;background:linear-gradient(transparent 8%,#F4C70F 8% 92%,transparent 92%) no-repeat 0 0/0% 100%;text-shadow:none}
.mo{font-family:'JetBrains Mono',monospace;letter-spacing:0;font-weight:700}.mo.b{color:#4DA3FF}.mo.g{color:#3ED96B}.mo.y{color:#F4C70F}.mo.r{color:#FF5A4D}.mo.m{color:#FF5FB4}
.pw{position:absolute;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.35)) drop-shadow(10px 18px 20px rgba(0,0,0,.22))}
.pw::before{content:"";position:absolute;inset:-12px;z-index:-1;background:var(--tex) 0 0/440px,#F1EDE0;clip-path:var(--c2)}
.pw::after{content:"";position:absolute;inset:0;z-index:-1;background:var(--tex) 0 0/440px,linear-gradient(120deg,rgba(255,255,255,.6),rgba(255,255,255,0) 35%,rgba(0,0,0,.07)),#fff;clip-path:var(--c1)}
.pw.kc{padding:16px 36px 20px;font-size:52px;white-space:nowrap;letter-spacing:-2px;display:flex;align-items:center;gap:18px}
.cap{position:absolute;left:0;right:0;text-align:center;font-size:42px;letter-spacing:-2px;white-space:nowrap}
.cap .hi{display:inline-block;font-weight:600;padding:0 12px;background:linear-gradient(transparent 6%,#F4C70F 6% 94%,transparent 94%) no-repeat 0 0/0% 100%}
.sk{position:absolute;color:#F2EFE6;font:600 44px/1.4 'JetBrains Mono',monospace;letter-spacing:0;white-space:pre;padding:12px 30px;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.35)) drop-shadow(10px 18px 20px rgba(0,0,0,.22))}
.sk::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--tex) 0 0/440px,#1c1b17;clip-path:var(--c1)}
.sk::after{content:"";position:absolute;inset:-8px;z-index:-2;background:var(--tex) 0 0/440px,#F1EDE0;clip-path:var(--c2)}
.sk .k{color:#BDB9AD}.sk .c{color:#8B8880}.sk .b{color:#4DA3FF}.sk .y{color:#F4C70F}.sk .g{color:#3ED96B}.sk .r{color:#FF5A4D}
.ch{position:absolute;display:flex;align-items:center;gap:18px;color:#4DA3FF;font:700 54px 'JetBrains Mono',monospace;letter-spacing:0;padding:12px 32px;white-space:nowrap;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.35)) drop-shadow(10px 18px 20px rgba(0,0,0,.22))}
.ch::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--tex) 0 0/440px,#1c1b17;clip-path:var(--c1)}
.ch::after{content:"";position:absolute;inset:-8px;z-index:-2;background:var(--tex) 0 0/440px,#F1EDE0;clip-path:var(--c2)}
.ch i{width:38px;height:38px;border-radius:50%;background:#2B7FE0;border:5px solid #fff;box-shadow:0 0 0 4px #111}
.ch.yl{color:#F4C70F}.ch.yl i{background:#F4C70F}.ch.gr{color:#3ED96B}.ch.gr i{background:#2FA84F}.ch.rd{color:#FF5A4D}.ch.rd i{background:#E4372B}.ch.pk{color:#FF5FB4}.ch.pk i{background:#E0479E}
.ch small{font:600 30px 'Hira',Poppins,sans-serif;letter-spacing:-1px;color:#F2EFE6}
.tag{position:absolute;font:700 34px 'JetBrains Mono',monospace;letter-spacing:0;color:#111;background:#fff;border:5px solid #111;border-radius:14px;padding:2px 18px;white-space:nowrap;box-shadow:5px 6px 0 rgba(17,17,17,.55)}
.tag.y{background:#F4C70F}
.tag.wb{background:#fff;border-color:#fff;box-shadow:0 0 0 4px #111,5px 6px 0 rgba(17,17,17,.6);font-size:28px}
.cut{position:absolute;overflow:visible;filter:drop-shadow(7px 0 0 #fff) drop-shadow(-7px 0 0 #fff) drop-shadow(0 7px 0 #fff) drop-shadow(0 -7px 0 #fff) drop-shadow(6px 10px 8px rgba(0,0,0,.3))}
.ic{display:inline-block;vertical-align:middle;overflow:visible;margin-left:8px;filter:drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff)}
.nd{position:absolute;border-radius:50%;background:#7B4FD6;color:#fff;display:grid;place-items:center;border:6px solid #F1EDE0;box-shadow:inset 6px 8px 0 rgba(255,255,255,.16),inset -6px -8px 0 rgba(0,0,0,.18),0 0 0 4px #111,6px 10px 14px rgba(0,0,0,.35);letter-spacing:0;text-shadow:1px 2px 1px rgba(0,0,0,.35)}
.nd b{font-weight:600;position:relative;z-index:2}
.nd .rg{position:absolute;inset:-18px;border:8px solid #fff;border-radius:50%;opacity:0;box-shadow:0 0 0 3px #111,inset 0 0 0 3px #111}
.bx{position:absolute;display:flex;gap:10px;padding:14px;background:var(--tex) 0 0/440px,#F1EDE0;border-radius:10px;box-shadow:0 0 0 4px #111,6px 10px 14px rgba(0,0,0,.35)}
.sl{font-style:normal;display:grid;place-items:center;background:#7B4FD6;box-shadow:inset 4px 5px 0 rgba(255,255,255,.16),inset -4px -5px 0 rgba(0,0,0,.18);color:#fff;font-weight:600;border-radius:6px;border:3px solid #111;letter-spacing:0;text-shadow:1px 2px 1px rgba(0,0,0,.35)}
.bx .rg{position:absolute;inset:-14px;border:8px solid #fff;border-radius:18px;opacity:0;box-shadow:0 0 0 3px #111}
.dr{position:absolute;overflow:visible;left:0;top:0;width:1920px;height:1080px}
.dr path,.dr ellipse{fill:none;stroke-linecap:round;stroke-linejoin:round}
.dr .dsh{stroke-dasharray:.1 .075;stroke-linecap:butt}
.red{stroke:#E4372B;stroke-width:9}
svg .bm{transform-box:view-box;transform-origin:60px 18px}
svg .pl,svg .pr{transform-box:fill-box;transform-origin:50% 0}
""".replace('__TEX__', TEX)

BR_CSS = r"""
.wwrap{position:absolute;inset:0;--a:-40%;--b:-40%;--e:-40%;filter:drop-shadow(0 0 22px rgba(0,0,0,.55))}
.world{position:absolute;inset:0;background:#C9C5B9;clip-path:var(--cw)}
.wz{position:absolute;inset:0;transform-origin:50% 50%}
.rim{position:absolute;inset:0;background:var(--tex) 0 0/440px,linear-gradient(90deg,#FBF8EF,#E9E3D2);clip-path:var(--cr)}
.yst{position:absolute;inset:0;background:var(--tex) 0 0/440px,#F4C70F;clip-path:var(--cy);opacity:0}
.bit{position:absolute;left:var(--e);opacity:0;clip-path:polygon(4% 10%,40% 0,92% 8%,100% 52%,88% 96%,46% 88%,8% 100%,0 50%)}
.desk{position:absolute;inset:-40px;background:var(--tex) 0 0/440px,#C9C5B9}
.sheet{position:absolute;left:22px;top:22px;right:22px;bottom:26px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.28))}
.sheet div{position:absolute;inset:0;clip-path:var(--c3);background:var(--tex) 0 0/440px,linear-gradient(101deg,transparent 47%,rgba(0,0,0,.05) 49%,rgba(255,255,255,.4) 50.4%,transparent 53%),linear-gradient(rgba(17,17,17,.07) 2px,transparent 2px) 0 0/40px 40px,linear-gradient(90deg,rgba(17,17,17,.07) 2px,transparent 2px) 0 0/40px 40px,linear-gradient(rgba(17,17,17,.14) 2px,transparent 2px) 0 0/200px 200px,linear-gradient(90deg,rgba(17,17,17,.14) 2px,transparent 2px) 0 0/200px 200px,#EFEDE7}
.lined{position:absolute;clip-path:var(--c1);background:repeating-linear-gradient(transparent 0 22px,rgba(17,17,17,.17) 22px 26px);opacity:.6}
.lined.l1{right:110px;top:90px;width:500px;height:400px;rotate:3deg}
.lined.l2{left:140px;bottom:90px;width:420px;height:300px;rotate:-4deg;opacity:.45}
.blob{position:absolute;border-radius:50%}
.blob.ra{right:-110px;bottom:150px;width:400px;height:400px;border:27px solid #E4372B;opacity:.7}
.blob.db{left:-140px;bottom:-140px;width:400px;height:400px;background:#DAD6CA;border:10px solid #111}
.tape{position:absolute;width:170px;height:54px;background:rgba(236,230,205,.85);box-shadow:0 2px 6px rgba(0,0,0,.15);clip-path:polygon(0 0,100% 0,98% 20%,100% 40%,98% 60%,100% 80%,98% 100%,0 100%,2% 80%,0 60%,2% 40%,0 20%)}
.board{position:absolute;filter:drop-shadow(2px 4px 3px rgba(0,0,0,.35)) drop-shadow(10px 18px 22px rgba(0,0,0,.25))}
.board::before{content:"";position:absolute;inset:0;background:var(--tex) 0 0/440px,#1f1e1a;clip-path:var(--c1)}
.board::after{content:"";position:absolute;inset:-10px;z-index:-1;background:var(--tex) 0 0/440px,#F1EDE0;clip-path:var(--c2)}
.vg{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,transparent 55%,rgba(0,0,0,.22) 100%)}
.gr{position:absolute;inset:0;pointer-events:none;opacity:.08;mix-blend-mode:multiply;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
"""
TH_CSS = r"""
.shade{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(0,0,0,.30),rgba(0,0,0,.10) 34%,transparent 50%);opacity:0}
"""
CH_CSS = r"""
#chr{position:absolute;right:40px;top:28px;display:flex;gap:10px}
#chr span{font:600 28px 'Hira',Poppins,sans-serif;letter-spacing:-1px;padding:8px 16px;border-radius:8px;background:rgba(28,27,23,.74);color:#F4F0E4;opacity:.62;white-space:nowrap}
"""

# ============================================================== JS shared helpers
JS_HEAD = r"""
 const R=document.querySelector('[data-composition-id="__CID__"]'),$=s=>R.querySelector(s),$$=s=>[...R.querySelectorAll(s)];
 let sd=__SEED__;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 function poly(a,N,M){const P=[],ph=rnd()*9,j=(i,k)=>k*(.3+.35*rnd()+.3*Math.sin(i*.3+ph)+(rnd()>.93?.8:0));
  for(let i=0;i<=N;i++)P.push([i*100/N,j(i,a[0])]);
  for(let i=1;i<=M;i++)P.push([100-j(i,a[1]),i*100/M]);
  for(let i=1;i<=N;i++)P.push([100-i*100/N,100-j(i,a[2])]);
  for(let i=1;i<M;i++)P.push([j(i,a[3]),100-i*100/M]);
  return 'polygon('+P.map(q=>q[0].toFixed(1)+'% '+q[1].toFixed(1)+'%').join(',')+')'}
 $$('.dk,.pw,.sk,.ch').forEach(e=>{const k=e.matches('.pw')?1:e.matches('.dk')?1.3:3;
  e.style.setProperty('--c1',poly([3.2*k,1.8,3.2*k,1.8],130,60));e.style.setProperty('--c2',poly([6*k,3,6*k,3],130,60))});
 $$('.board').forEach(e=>{e.style.setProperty('--c1',poly([.9,.5,.9,.5],160,90));e.style.setProperty('--c2',poly([1.6,.9,1.6,.9],160,90))});
 $$('.lined').forEach(e=>e.style.setProperty('--c1',poly([2,1.5,2,1.5],60,40)));
 $$('.sheet div').forEach(e=>e.style.setProperty('--c3',poly([.5,.4,1,.4],160,90)));
 // segment-local timeline: authored times are ABSOLUTE master seconds; at() converts them
 const T0=__T0__, TL=gsap.timeline({paused:true}), at=t=>Math.max(0,+(t-T0).toFixed(4));
 const tl={to:(a,b,t)=>TL.to(a,b,at(t)),fromTo:(a,b,c,t)=>TL.fromTo(a,b,c,at(t)),set:(a,b,t)=>TL.set(a,b,at(t)),add:(x,t)=>TL.add(x,at(t)),call:(f,p,t)=>TL.call(f,p,at(t))};
 const IN=(el,t,from,to,d=.8,ease='expo.out')=>tl.fromTo(el,Object.assign({opacity:0},from),Object.assign({opacity:1,duration:d,ease},to),t);
 const OUT=(el,t,to={},d=.28)=>tl.to(el,Object.assign({opacity:0,duration:d,ease:'power2.in'},to),t);
 const PEEL=(el,t)=>tl.to(el,{opacity:0,y:-28,rotation:'+=5',duration:.26,ease:'power2.in'},t);
 const MARK=(el,t,c='#111111')=>tl.fromTo(el,{backgroundSize:'0% 100%',color:'#F4C70F'},{backgroundSize:'100% 100%',color:c,duration:.45,ease:'power3.out'},t);
 const HI=(el,t)=>tl.fromTo(el,{backgroundSize:'0% 100%'},{backgroundSize:'100% 100%',duration:.45,ease:'power3.out'},t);
 const POP=(el,t,rot=0)=>IN(el,t,{scale:.3,rotation:rot-24},{scale:1,rotation:rot,duration:.7,ease:'back.out(2)'});
 const SLAP=(el,t,rot=-1.5)=>IN(el,t,{scale:1.28,rotation:rot-7,y:-22},{scale:1,rotation:rot,y:0,duration:.5,ease:'back.out(2.6)'},.5);
 const TEAR=(el,t,rot=-1.5)=>{tl.fromTo(el,{opacity:0},{opacity:1,duration:.06},t);tl.fromTo(el,{clipPath:'inset(-60px 100% -60px -60px)',rotation:rot-2,x:-14},{clipPath:'inset(-60px -60px -60px -60px)',rotation:rot,x:0,duration:.5,ease:'power3.out'},t)};
 const DRAW=(el,t,d=.45)=>tl.fromTo(el,{strokeDasharray:1,strokeDashoffset:1,opacity:0},{strokeDashoffset:0,opacity:1,duration:d,ease:'power2.inOut'},t);
 const DASH=(el,t,d=.6)=>tl.fromTo(el,{opacity:0,strokeDashoffset:.35},{opacity:1,strokeDashoffset:0,duration:d,ease:'power2.out'},t);
 const RING=(el,t,hold=.9)=>{tl.fromTo(el,{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.25,ease:'power2.out'},t);if(hold)tl.to(el,{opacity:0,duration:.25},t+hold)};
 const FLOAT=(el,t0,t1,amp=10,per=2.4)=>{const n=Math.max(0,Math.floor((t1-t0)/per)-1);if(t1-t0>per)tl.fromTo(el,{y:0},{y:-amp,duration:per,ease:'sine.inOut',yoyo:true,repeat:n},t0)};
 const SHAKE=(el,t,deg=4,n=5)=>tl.to(el,{rotation:'+='+deg,duration:.1,yoyo:true,repeat:n,ease:'sine.inOut'},t);
 const BALANCE=(el,t)=>{tl.fromTo(el+' .bm',{rotation:-16},{rotation:0,duration:1.2,ease:'elastic.out(1,.45)'},t);tl.fromTo([el+' .pl',el+' .pr'],{rotation:16},{rotation:0,duration:1.2,ease:'elastic.out(1,.45)'},t)};
"""

BR_JS = r"""
 const wr=$('.wwrap'), WZ=$('.wz');
 // living background (finite yoyo = seek-safe)
 tl.fromTo($('.blob.ra'),{x:0,y:0,scale:1},{x:-70,y:-50,scale:1.07,duration:7,ease:'sine.inOut',yoyo:true,repeat:30},0);
 tl.fromTo($('.blob.db'),{x:0,y:0,rotation:0},{x:60,y:-40,rotation:14,duration:9,ease:'sine.inOut',yoyo:true,repeat:24},0);
 tl.fromTo($('.lined.l1'),{x:0,y:0},{x:-30,y:18,duration:6,ease:'sine.inOut',yoyo:true,repeat:36},0);
 tl.fromTo($('.lined.l2'),{x:0,y:0},{x:24,y:-14,duration:8,ease:'sine.inOut',yoyo:true,repeat:27},0);
 // 3-layer parallax camera: cam(t, scale<=1.06, focusX, focusY, dur)
 const L=[[$('.lay.bg'),.35],[$('.lay.mid'),.65],[$('.lay.cam'),1]];
 const cl=(v,a,b)=>Math.min(b,Math.max(a,v));
 function cam(t,s,fx,fy,d,ease='power2.inOut'){L.forEach(([el,dp])=>{const z=1+(s-1)*dp;
  const p={scale:z,x:cl(960-fx*z,1920*(1-z),0),y:cl(540-fy*z,1080*(1-z),0)};
  d?tl.to(el,Object.assign(p,{duration:d,ease}),t):tl.set(el,p,t)})}
 L.forEach(([el])=>tl.set(el,{transformOrigin:'0 0'},0));
 cam(0,1,960,540,0);
 // torn-paper transition geometry (jagged, tilted edges; cream fibre rim; yellow strip; flying scraps)
 const N=46,TILT=1.7,jit=()=>{const r=rnd();return r*16+(r>.9?22:0)};
 const ys=[...Array(N+1)].map((_,i)=>i*100/N), tilt=y=>(y-50)*TILT;
 const EA=ys.map(y=>tilt(y)+jit()), EB=ys.map(y=>tilt(y)-jit()), EA2=ys.map(y=>tilt(y)+30+jit()*.6), EB2=ys.map(y=>tilt(y)-30-jit()*.6);
 const pt=(v,o,y)=>`calc(var(--${v}) + ${o.toFixed(1)}px) ${y.toFixed(2)}%`;
 wr.style.setProperty('--cw','polygon('+ys.map((y,i)=>pt('a',EA[i],y)).concat(ys.map((y,i)=>pt('b',EB[i],y)).reverse()).join(',')+')');
 $('.rim.ra').style.setProperty('--cr','polygon('+ys.map((y,i)=>pt('a',EA[i]-1,y)).concat(ys.map((y,i)=>pt('a',EA2[i],y)).reverse()).join(',')+')');
 $('.rim.rb').style.setProperty('--cr','polygon('+ys.map((y,i)=>pt('b',EB[i]+1,y)).concat(ys.map((y,i)=>pt('b',EB2[i],y)).reverse()).join(',')+')');
 const Y1=ys.map(y=>tilt(y)*1.25+jit()*.8), Y2=ys.map(y=>tilt(y)*1.25+52+jit()*.8);
 $('.yst.yb').style.setProperty('--cy','polygon('+ys.map((y,i)=>pt('b',Y1[i]+26,y)).concat(ys.map((y,i)=>pt('b',Y2[i]+26,y)).reverse()).join(',')+')');
 $('.yst.ya').style.setProperty('--cy','polygon('+ys.map((y,i)=>pt('a',-Y2[i]-26,y)).concat(ys.map((y,i)=>pt('a',-Y1[i]-26,y)).reverse()).join(',')+')');
 const BITS=$$('.bit'), TD=__TD__, LEAD=__LEAD__;
 function tearIn(t){const a=t-LEAD;
  tl.set(wr,{'--a':'-40%','--b':'-40%','--e':'-40%'},Math.max(0,a-.01));
  tl.to(wr,{'--b':'140%','--e':'140%',duration:TD,ease:'power2.inOut'},a);
  tl.fromTo($('.yst.yb'),{opacity:1},{opacity:0,duration:.15},a+TD-.12);
  tl.fromTo(WZ,{scale:1.07,rotation:-.8},{scale:1,rotation:0,duration:1.0,ease:'power3.out'},a);
  BITS.forEach((b,i)=>tl.fromTo(b,{opacity:1,x:20+i*7,y:0,rotation:i*40},{opacity:0,x:-60-i*22,y:(i%2?1:-1)*(40+i*14),rotation:i*40+(i%2?160:-160),duration:.75,ease:'power2.out'},a+.06+i*.07));}
 function tearOut(t){const a=t-LEAD;
  tl.set(wr,{'--a':'-40%','--b':'140%','--e':'-40%'},a-.01);
  tl.to(wr,{'--a':'140%','--e':'140%',duration:TD,ease:'power2.inOut'},a);
  tl.fromTo($('.yst.ya'),{opacity:1},{opacity:0,duration:.15},a+TD-.12);
  tl.to(WZ,{scale:1.05,duration:TD,ease:'power2.in'},a);
  BITS.forEach((b,i)=>tl.fromTo(b,{opacity:1,x:-30-i*6,y:0,rotation:i*30},{opacity:0,x:-140-i*20,y:(i%2?-1:1)*(50+i*12),rotation:i*30+(i%2?-150:150),duration:.75,ease:'power2.out'},a+.06+i*.07));}
 __TEARS__
 // edge stickers: pop in, float, pop out
 __MID__.forEach(([id,t0,t1,r])=>{POP('#'+id,t0,r);FLOAT('#'+id,t0+.7,t1-.3,9,2.2+((t0*7)%1));OUT('#'+id,t1-.25,{scale:.6},.22)});
"""

BR_SKELETON_TOP = ('<div class="wwrap"><div class="world"><div class="wz">'
  '<div class="lay bg"><div class="desk"></div><div class="sheet"><div></div></div>'
  '<div class="lined l1"></div><div class="lined l2"></div><div class="blob ra"></div><div class="blob db"></div>'
  '<u class="tape" style="left:-40px;top:30px;rotate:-32deg"></u><u class="tape" style="right:-40px;top:30px;rotate:32deg"></u>'
  '<u class="tape" style="left:-40px;bottom:40px;rotate:32deg"></u><u class="tape" style="right:-40px;bottom:40px;rotate:-32deg"></u></div>')
BITS_SPEC = [(120, 60, 40, '#F4F0E4'), (300, 44, 30, '#F4C70F'), (470, 70, 46, '#1c1b17'), (640, 50, 36, '#F4F0E4'), (800, 64, 40, '#F4C70F'), (960, 46, 32, '#F4F0E4')]
BR_SKELETON_BOTTOM = ('<div class="vg"></div><div class="gr"></div></div></div>'
  '<div class="rim ra"></div><div class="rim rb"></div><div class="yst ya"></div><div class="yst yb"></div>'
  + ''.join(f'<i class="bit" style="top:{y}px;width:{w}px;height:{h}px;background:var(--tex) 0 0/440px,{c}"></i>' for y, w, h, c in BITS_SPEC) + '</div>')

# ============================================================== segment model
class TH:
    """Talking-head segment [t0,t1): overlays on the webcam. html = list/str of clips, js = timeline code."""
    kind = 'th'
    def __init__(self, t0, t1, html='', js='', name=''):
        self.t0, self.t1, self.html, self.js, self.name = t0, t1, html, js, name
class BR:
    """B-roll segment [t0,t1): full collage sheet. mid = edge stickers [(id,key,x,y,w,rot,t_in,t_out)]."""
    kind = 'br'
    def __init__(self, t0, t1, html='', js='', mid=(), name=''):
        self.t0, self.t1, self.html, self.js, self.mid, self.name = t0, t1, html, js, list(mid), name

def _shift_starts(html, off):
    return re.sub(r'data-start="([0-9.]+)"', lambda m: f'data-start="{max(0.0, float(m.group(1)) - off):.3f}"', html)

def _comp(cid, css, body, js):
    return (f'<template>\n<style>{css}</style>\n<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">\n'
            f'{body}\n</div>\n<script>\n(function(){{\n{js}\n window.__timelines["{cid}"]=TL;\n}})();\n</script>\n</template>\n')

def _ids_in(html):
    return re.findall(r'<(?:div|svg|span|i|b)[^>]*\sid="([^"]+)"', html)

# ============================================================== build
def build(P, segments, D, VD, sfx=(), punch=(), chapters=None, face="940px 520px", base=1.0, sfx_targets=None, seed=7):
    """Write compositions/sNN-*.html, index.html and assets/sfx-mix.wav for project folder P.
    segments: list of TH/BR in time order covering [0,D). punch: [(t, scale_rel_to_100, dur)] (dur 0 = hard set).
    chapters: {'labels':[...], 'start':t, 'active':[(t, index0), ...]} or None.
    """
    D, VD = round(D, 2), round(VD, 2)
    os.makedirs(f'{P}/compositions', exist_ok=True)
    for f in os.listdir(f'{P}/compositions'):
        if re.match(r's\d\d-(th|br)\.html$|chapters\.html$', f): os.remove(f'{P}/compositions/{f}')
    segs = sorted(segments, key=lambda s: s.t0)
    # sanity: contiguous coverage
    for a, b in zip(segs, segs[1:]):
        assert abs(a.t1 - b.t0) < .02, f'segments must touch: {a.t0}-{a.t1} then {b.t0}-{b.t1}'
        assert a.kind != b.kind, f'two {a.kind} segments in a row at {b.t0}: merge them'
    allids = []
    hosts = []
    for n, sg in enumerate(segs, 1):
        cid = f's{n:02d}-{sg.kind}'
        m0, m1 = max(0, sg.t0 - PAD), min(D, sg.t1 + PAD)
        html = sg.html if isinstance(sg.html, str) else '\n'.join(sg.html)
        if sg.kind == 'br' and sg.t1 < D - .01:   # keep B-roll content alive while it is torn away
            def ext(m):
                s0, du = float(m.group(2)), float(m.group(3))
                return m.group(0) if abs(s0 + du - sg.t1) > .06 else f'{m.group(1)}data-start="{m.group(2)}" data-duration="{du + TEAR_LEAD + .05:.2f}"'
            html = re.sub(r'(<div id="[^"]+" class="clip" )data-start="([0-9.]+)" data-duration="([0-9.]+)"', ext, html)
        allids += _ids_in(html)
        if sg.kind == 'br':
            tears = []
            if sg.t0 > .01: tears.append(f'tearIn({sg.t0});')
            else: tears.append("tl.set(wr,{'--a':'-40%','--b':'140%','--e':'140%'},0);")
            if sg.t1 < D - .01: tears.append(f'tearOut({sg.t1});')
            mid = ''.join(st(i, k, x, y, w, r) for i, k, x, y, w, r, *_ in sg.mid)
            allids += [m[0] for m in sg.mid]
            body = (BR_SKELETON_TOP + f'<div class="lay mid" data-layout-ignore="">{mid}</div><div class="lay cam">\n{html}\n</div>' + BR_SKELETON_BOTTOM)
            js = (JS_HEAD.replace('__CID__', cid).replace('__SEED__', str(seed + n * 13))
                  + BR_JS.replace('__TD__', str(TEAR_DUR)).replace('__LEAD__', str(TEAR_LEAD)).replace('__TEARS__', ' '.join(tears))
                    .replace('__MID__', json.dumps([[i, a, b, r] for i, k, x, y, w, r, a, b in sg.mid]))
                  + sg.js)
            css, z = CSS0 + BR_CSS, 2
        else:
            # shade in at start, out before the next tear; every overlay peels before the tear reaches it
            sh = [f"tl.fromTo($('.shade'),{{opacity:0}},{{opacity:.9,duration:.4}},{max(0, sg.t0):.2f});"]
            if sg.t1 < D - .01:
                sh.append(f"tl.to($('.shade'),{{opacity:0,duration:.3}},{sg.t1 - .45:.2f});")
                live = [c for c in re.finditer(r'<div id="([^"]+)" class="clip" data-start="([0-9.]+)" data-duration="([0-9.]+)"', html)
                        if float(c.group(2)) <= sg.t1 - .45 < float(c.group(2)) + float(c.group(3)) + .01]
                for c in live:
                    sh.append(f"PEEL('#{c.group(1)} > *',{sg.t1 - .45:.2f});")
            body = f'<div class="shade"></div><div class="lay ov">\n{html}\n</div>'
            js = JS_HEAD.replace('__CID__', cid).replace('__SEED__', str(seed + n * 13)) + '\n'.join(sh) + '\n' + sg.js
            css, z = CSS0 + TH_CSS, 3
        js = js.replace('__T0__', f'{m0:.3f}')
        body = _shift_starts(body, m0)
        open(f'{P}/compositions/{cid}.html', 'w').write(_comp(cid, css, body, js))
        hosts.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{m0:.3f}" data-duration="{m1 - m0:.3f}" data-track-index="{1 if sg.kind == "br" else 2}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{z}"></div>')
    dup = sorted({i for i in allids if allids.count(i) > 1})
    assert not dup, f'duplicate element ids across segments: {dup}'

    if chapters:
        c0 = chapters['start']
        body = '<div id="chr">' + ''.join(f'<span id="chp{i+1}">{c}</span>' for i, c in enumerate(chapters['labels'])) + '</div>'
        js = JS_HEAD.replace('__CID__', 'chapters').replace('__SEED__', '3') + f"\n IN('#chr',{c0},{{y:-30}},{{y:0}},.6);\n"
        prev = None
        for t, k in chapters['active']:
            if prev is not None: js += f" tl.set('#chp{prev+1}',{{opacity:.62,color:'#F4F0E4',boxShadow:'0 0 0 0 #F4C70F'}},{t});\n"
            js += f" tl.set('#chp{k+1}',{{opacity:1,color:'#F4C70F',boxShadow:'0 0 0 3px #F4C70F'}},{t});\n"
            prev = k
        js = js.replace('__T0__', f'{c0:.3f}')
        open(f'{P}/compositions/chapters.html', 'w').write(_comp('chapters', CSS0 + CH_CSS, body, js))
        hosts.append(f'      <div id="chapters" data-composition-id="chapters" data-composition-src="compositions/chapters.html" data-start="{c0:.3f}" data-duration="{D - c0:.3f}" data-track-index="3" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:4"></div>')

    # ---- punch-ins on the camera (base framing = original footage, 100%); settle after every tear into a TH segment
    z = lambda s: round(base + (s - 1) * .8, 3)
    th_entries = [sg.t0 for sg in segs if sg.kind == 'th' and sg.t0 > .01]
    lines = []
    for t, s, d in punch:
        if d == 0 and any(abs(t - e) < .05 for e in th_entries):
            a = round(t - TEAR_LEAD, 2)
            lines.append(f'      tl.set("#th-cam", {{ scale: {round(z(s) + .07, 3)} }}, {a});')
            lines.append(f'      tl.to("#th-cam", {{ scale: {z(s)}, duration: 1.0, ease: "power3.out" }}, {a});')
        elif d == 0:
            lines.append(f'      tl.set("#th-cam", {{ scale: {z(s)} }}, {t});')
        else:
            lines.append(f'      tl.to("#th-cam", {{ scale: {z(s)}, duration: {d}, ease: "{"power3.out" if d <= 1 else "sine.inOut"}" }}, {t});')
    if not punch: lines.append(f'      tl.set("#th-cam", {{ scale: {base} }}, 0);')
    INDEX = f'''<!doctype html>
<html lang="id" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600;700&family=Poppins:wght@600&display=swap" rel="stylesheet" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #c9c5b9; }}
      #th-cam {{ position: absolute; inset: 0; overflow: hidden; z-index: 1; }}
      #th {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; object-fit: cover; }}
      #th-vg {{ position: absolute; inset: 0; z-index: 1; pointer-events: none; background: radial-gradient(ellipse at 50% 48%, transparent 58%, rgba(0,0,0,.26) 100%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">
      <div id="th-cam">
        <video id="th" src="assets/th.mp4" data-start="0" data-duration="{VD}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
      </div>
      <div id="th-vg"></div>
      <audio id="sfx" src="assets/sfx-mix.wav" data-start="0" data-duration="{D}" data-track-index="9" data-volume="1"></audio>
{chr(10).join(hosts)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#th-cam", {{ transformOrigin: "{face}" }}, 0);
{chr(10).join(lines)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(f'{P}/index.html', 'w').write(INDEX)

    # ---- SFX: tear sound + soft whoosh at every switch, then the authored cues; ducked under the voice
    sw = [sg.t0 for sg in segs[1:]]
    cues = [('tear', t - .47) for t in sw] + [('whoosh-short', t - .44) for t in sw] + list(sfx)
    mix_sfx(P, cues, D, sfx_targets)
    print(f'built {len(segs)} segments ({sum(s.kind=="br" for s in segs)} B-roll), {len(cues)} SFX cues, D={D}')

# ============================================================== SFX mixing
# target peak (dBFS) per sound, before ducking; ~16 dB under the voice in practice
TGT = {'tear': -17, 'bass-drop': -18, 'crash': -20, 'ding-serius': -21, 'ding-kecil': -21, 'chime': -23, 'buzz': -20, 'slowdown': -24,
       'whoosh-short': -24, 'paper-spread': -25, 'paper-spread-2': -25, 'felt-pen': -25, 'felt-pen-2': -25, 'pop': -25,
       'click-soft': -28, 'key-press': -28, 'mouse-click': -27, 'mouse-click-2': -27, 'ping': -24}

def _peak(f):
    o = subprocess.run(['ffmpeg', '-i', f, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.search(r'max_volume: (-?[\d.]+)', o)
    return float(m.group(1)) if m else -6.0

def mix_sfx(P, cues, D, targets=None):
    T = dict(TGT, **(targets or {}))
    S = f'{P}/assets/sfx'
    cache_f = f'{P}/.vox/sfx_peaks.json'
    peaks = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    inp, fl, k = [], [], 0
    for n, t in cues:
        if t < 0 or t > D: continue
        f = f'{S}/{n}.mp3'
        assert os.path.exists(f), f'missing SFX {f}'
        if n not in peaks: peaks[n] = _peak(f)
        inp += ['-i', f]
        ms = int(t * 1000)
        fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume={T.get(n, -25) - peaks[n]:.1f}dB[s{k}]')
        k += 1
    json.dump(peaks, open(cache_f, 'w'))
    fl.append(''.join(f'[s{i}]' for i in range(k)) + f'amix=inputs={k}:normalize=0:duration=longest,apad=whole_dur={D}[o]')
    open(f'{P}/.vox/sfx_fc.txt', 'w').write(';\n'.join(fl))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-/filter_complex', f'{P}/.vox/sfx_fc.txt', '-map', '[o]', '-ar', '48000', '-ac', '2', f'{P}/.vox/sfx-raw.wav'], check=True, timeout=240)
    v = f'{P}/.vox/voice48.wav'
    if not os.path.exists(v):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{P}/assets/th.mp4', '-vn', '-ar', '48000', '-ac', '2', v], check=True, timeout=240)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{P}/.vox/sfx-raw.wav', '-i', v, '-filter_complex',
                    f'[1:a]apad=whole_dur={D}[vk];[0:a][vk]sidechaincompress=threshold=0.02:ratio=3:attack=8:release=280,alimiter=limit=0.18:level=disabled[o]',
                    '-map', '[o]', '-ar', '48000', '-ac', '2', f'{P}/assets/sfx-mix.wav'], check=True, timeout=240)

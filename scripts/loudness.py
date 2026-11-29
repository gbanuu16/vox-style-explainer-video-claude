#!/usr/bin/env python3
"""Tahap 7 — pastikan SFX tidak lebih keras dari suara talent. Pakai: loudness.py <proyek>
Lulus bila median SFX-vs-suara saat bicara <= -12 dB dan SFX momentary max <= suara max - 10 dB."""
import os, re, subprocess, sys
P = os.path.abspath(sys.argv[1]); V = f'{P}/.vox'
def mom(f, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'ebur128=metadata=1,ametadata=mode=print:key=lavfi.r128.M:file={out}', '-f', 'null', '-'], check=True)
    return [float(x) for x in re.findall(r'lavfi.r128.M=(\S+)', open(out).read().replace('-inf', '-120'))]
v = mom(f'{V}/voice48.wav', f'{V}/_v.txt'); s = mom(f'{P}/assets/sfx-mix.wav', f'{V}/_s.txt')
n = min(len(v), len(s)); d = sorted(s[i] - v[i] for i in range(n) if v[i] > -35 and s[i] > -70)
med = d[len(d) // 2] if d else -99
print(f'momentary max: SFX {max(s):.1f} LUFS | suara {max(v):.1f} LUFS')
print(f'SFX relatif suara saat bicara: median {med:+.1f} dB, terkeras {d[-1] if d else 0:+.1f} dB')
ok = med <= -12 and max(s) <= max(v) - 10
print('LULUS' if ok else 'TERLALU KERAS: turunkan sfx_targets di beats.py (mis. semua -4 dB) lalu build ulang'); sys.exit(0 if ok else 1)

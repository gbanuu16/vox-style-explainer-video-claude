#!/usr/bin/env python3
"""Tahap 4 — render master talking head: potong (cuts.json) + gabung semua klip + color grade + loudnorm,
lalu transkripsi ulang master supaya jam per kata PASTI (dipakai untuk semua animasi).
Pakai: master.py <proyek> [--grade dlogm|rec709|none] [--lut file.cube] [--width 0=otomatis] [--no-retranscribe]
Hasil: assets/th.mp4 (H.264 CRF16, 30 fps, 16:9, -16 LUFS; lanjut: smooth.py untuk dissolve jump cut), .vox/voice48.wav, .vox/words.txt, .vox/master.json
 grade dlogm  : LUT D-Log M -> Rec.709 (default: assets/luts/dlogm-pocket3-rec709.cube dari skill) + koreksi seri
                (kulit dinetralkan, saturasi 0.9, kontras 1.07, kurva S ringan) — pilihan yang disetujui pengguna
 grade rec709 : hanya koreksi seri (footage sudah normal)
 grade none   : tanpa grade
"""
import json, os, re, subprocess, argparse, sys

SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORR = "colorbalance=rs=-0.05:bs=0.05:rm=-0.04:gm=0.005:bm=0.03:rh=-0.01:bh=0.01,eq=saturation=0.9:contrast=1.07,curves=master='0/0.015 0.2/0.18 0.8/0.82 1/0.985'"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('project'); ap.add_argument('--grade', default='dlogm', choices=['dlogm', 'rec709', 'none'])
    ap.add_argument('--lut', default=f'{SK}/assets/luts/dlogm-pocket3-rec709.cube'); ap.add_argument('--width', type=int, default=0)   # 0 = otomatis: lebar sumber terbesar, maks 2560
    ap.add_argument('--no-retranscribe', action='store_true'); ap.add_argument('--prompt', default=''); ap.add_argument('--lang', default='id')
    a = ap.parse_args()
    P = os.path.abspath(a.project); V = f'{P}/.vox'; os.makedirs(f'{P}/assets', exist_ok=True)
    clips = json.load(open(f'{V}/clips.json')); cuts = json.load(open(f'{V}/cuts.json'))
    used = sorted({c[0] for c in cuts})
    idx = {ci: k for k, ci in enumerate(used)}
    if not a.width: a.width = min(2560, max(c.get('width', 1920) for c in clips))
    w = a.width - a.width % 2; h = round(w * 9 / 16 / 2) * 2
    f, conc = [], ''
    for i, (ci, t0, t1, *_) in enumerate(cuts):
        k = idx[ci]; d = t1 - t0
        f.append(f'[{k}:v:0]trim={t0}:{t1},setpts=PTS-STARTPTS,fps=30,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setsar=1[v{i}]')
        f.append(f'[{k}:a:0]atrim={t0}:{t1},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0, d - 0.04):.3f}:d=0.04[a{i}]')
        conc += f'[v{i}][a{i}]'
    if a.grade == 'dlogm':
        if not os.path.exists(a.lut): sys.exit(f'LUT tidak ada: {a.lut} — unduh LUT D-Log M -> Rec.709 dari situs DJI ke assets/luts/dlogm-pocket3-rec709.cube, atau pakai --lut <file.cube>')
        lut = a.lut.replace("'", "\\'")
        G = f"format=gbrpf32le,lut3d='{lut}':interp=tetrahedral,{CORR},format=yuv420p"
    elif a.grade == 'rec709':
        G = f'format=gbrpf32le,{CORR},format=yuv420p'
    else:
        G = 'format=yuv420p'
    f.append(f'{conc}concat=n={len(cuts)}:v=1:a=1[cv][ca];[cv]{G}[ov];[ca]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[oa]')
    open(f'{V}/master_fc.txt', 'w').write(';\n'.join(f))
    inp = []
    for ci in used: inp += ['-i', clips[ci - 1]['path']]
    print(f'== render master: {len(cuts)} potongan dari {len(used)} klip, grade={a.grade}, {w}x{h}')
    subprocess.run(['ffmpeg', '-v', 'error', '-stats', '-y', *inp, '-/filter_complex', f'{V}/master_fc.txt', '-map', '[ov]', '-map', '[oa]',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
                    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-g', '30',
                    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', f'{P}/assets/th.mp4'], check=True)
    VD = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{P}/assets/th.mp4'], capture_output=True, text=True).stdout)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{P}/assets/th.mp4', '-vn', '-ar', '48000', '-ac', '2', f'{V}/voice48.wav'], check=True)
    # master offsets of every cut (for reference)
    off, t = [], 0.0
    for ci, t0, t1, *rest in cuts:
        off.append(dict(clip=ci, src_in=t0, src_out=t1, master_in=round(t, 3), text=rest[0] if rest else '')); t += t1 - t0
    json.dump(dict(VD=round(VD, 3), cuts=off, grade=a.grade), open(f'{V}/master.json', 'w'), indent=1, ensure_ascii=False)
    print(f'== master {VD:.2f} dtk -> assets/th.mp4')
    if a.no_retranscribe: return
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from prep import whisper, silences, clean, ensure_whisper
    ensure_whisper()
    wav = f'{V}/master16.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{P}/assets/th.mp4', '-vn', '-ac', '1', '-ar', '16000', wav], check=True)
    words = clean(whisper(wav, V, a.lang, a.prompt), VD)
    sil = silences(wav, d=.25)
    json.dump(words, open(f'{V}/master_words.json', 'w'), ensure_ascii=False)
    lines, cur = [], []
    for w_ in words:
        cur.append(f'{w_["w"]}@{w_["s"]:.2f}')
        if w_['w'][-1:] in '.?!': lines.append(' '.join(cur)); cur = []
    if cur: lines.append(' '.join(cur))
    open(f'{V}/words.txt', 'w').write(f'# master {VD:.2f} dtk | kata@detik (pakai detik ini untuk SEMUA animasi)\n'
                                      + '\n'.join(lines) + '\n# diam: ' + ' '.join(f'{x:.2f}-{y:.2f}' for x, y in sil) + '\n')
    print(f'== jam kata master -> {V}/words.txt')

if __name__ == '__main__':
    main()

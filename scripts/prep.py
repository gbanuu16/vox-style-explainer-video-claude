#!/usr/bin/env python3
"""Tahap 1 — siapkan proyek + transkripsi SEMUA klip sekaligus.
Pakai: prep.py <folder-proyek> <klip1> [klip2 ...] [--prompt "istilah, teknis, ..."] [--lang id]
Klip diurutkan sesuai urutan argumen (urutan scene). Hasil di <proyek>/.vox/:
  clips.json            daftar klip (id c1.., path, durasi, fps, resolusi, audio)
  c1.json ...           kata + jam (Whisper large-v3-turbo, mlx), termasuk isian celah yang terlewat Whisper
  c1.sil.json ...       interval diam (silencedetect -38 dB, >= 0.3 dtk)
  transcript.txt        ringkasan per klip: segmen | teks | kata@detik  (untuk dibaca)
  sheet_c1.png ...      contact sheet per klip (wajah, framing, look log)
"""
import json, os, re, subprocess, sys, argparse

VENV = os.path.expanduser('~/.local/share/vox-shorts/venv')
WHISPER = f'{VENV}/bin/mlx_whisper'

def sh(*a, **k):
    return subprocess.run(list(a), check=True, capture_output=True, text=True, **k)

def ensure_whisper():
    if os.path.exists(WHISPER): return
    print('== memasang mlx-whisper (sekali saja, butuh Apple Silicon) ==')
    subprocess.run(['python3', '-m', 'venv', VENV], check=True)
    subprocess.run([f'{VENV}/bin/pip', 'install', '-q', '--upgrade', 'pip', 'mlx-whisper'], check=True)

def probe(f):
    o = json.loads(sh('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f).stdout)
    v = next(s for s in o['streams'] if s['codec_type'] == 'video')
    a = [s for s in o['streams'] if s['codec_type'] == 'audio']
    num, den = v['r_frame_rate'].split('/')
    return dict(duration=float(o['format']['duration']), width=int(v['width']), height=int(v['height']),
                fps=round(int(num) / int(den), 3), codec=v['codec_name'], pix_fmt=v.get('pix_fmt'),
                transfer=v.get('color_transfer'), has_audio=bool(a), encoder=o['format'].get('tags', {}).get('encoder', ''))

def silences(wav, db=-38, d=.3):
    o = subprocess.run(['ffmpeg', '-i', wav, '-af', f'silencedetect=n={db}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    dur = float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav).stdout)
    if len(en) < len(st): en.append(dur)
    return [[round(a, 3), round(b, 3)] for a, b in zip(st, en)]

def whisper(wav, outdir, lang, prompt):
    base = os.path.splitext(os.path.basename(wav))[0]
    cmd = [WHISPER, wav, '--model', 'mlx-community/whisper-large-v3-turbo', '--language', lang, '--output-format', 'json',
           '--word-timestamps', 'True', '--output-dir', outdir]
    if prompt: cmd += ['--initial-prompt', prompt]
    subprocess.run(cmd, check=True, capture_output=True)
    d = json.load(open(f'{outdir}/{base}.json'))
    words = []
    for s in d.get('segments', []):
        for w in s.get('words') or []:
            words.append(dict(w=w['word'].strip(), s=round(w['start'], 3), e=round(w['end'], 3)))
    return words

def speech_gaps(words, sil, dur, minlen=.6):
    """Non-silent stretches not covered by any word = speech Whisper skipped (often a retake)."""
    talk, t = [], 0.0
    for a, b in sil:
        if a - t >= minlen: talk.append([t, a])
        t = b
    if dur - t >= minlen: talk.append([t, dur])
    out = []
    for a, b in talk:
        cov = sum(max(0, min(b, w['e']) - max(a, w['s'])) for w in words)
        if cov < .25 * (b - a): out.append([a, b])
    return out

def clean(words, dur):
    # drop Whisper's end-of-file hallucinations (many words at the same instant / beyond the file)
    out = [w for w in words if w['s'] < dur - .05 and w['e'] - w['s'] >= 0]
    return [w for i, w in enumerate(out) if not (i > 2 and abs(w['s'] - out[i - 1]['s']) < .005 and abs(w['s'] - out[i - 2]['s']) < .005)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('project'); ap.add_argument('clips', nargs='+')
    ap.add_argument('--prompt', default=''); ap.add_argument('--lang', default='id')
    a = ap.parse_args()
    P = os.path.abspath(a.project); V = f'{P}/.vox'; os.makedirs(V, exist_ok=True)
    ensure_whisper()
    clips, txt = [], []
    for i, f in enumerate(a.clips, 1):
        f = os.path.abspath(f); cid = f'c{i}'
        info = probe(f); info.update(id=cid, path=f, name=os.path.basename(f))
        print(f'== {cid} {info["name"]}  {info["width"]}x{info["height"]} {info["fps"]}fps {info["duration"]:.1f}s {info["pix_fmt"]} {info["encoder"]}')
        wav = f'{V}/{cid}.wav'
        sh('ffmpeg', '-v', 'error', '-y', '-i', f, '-map', '0:a:0', '-ac', '1', '-ar', '16000', wav)
        sil = silences(wav)
        words = clean(whisper(wav, V, a.lang, a.prompt), info['duration'])
        # fill speech Whisper skipped (e.g. a second take after a long pause)
        for g0, g1 in speech_gaps(words, sil, info['duration']):
            gw = f'{V}/{cid}_gap.wav'
            sh('ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, g0 - .3):.3f}', '-to', f'{g1 + .3:.3f}', '-i', wav, gw)
            extra = [dict(w=x['w'], s=round(x['s'] + max(0, g0 - .3), 3), e=round(x['e'] + max(0, g0 - .3), 3)) for x in whisper(gw, V, a.lang, a.prompt)]
            extra = [x for x in extra if x['s'] >= g0 - .4 and x['e'] <= g1 + .5]
            if extra:
                print(f'   + isi celah {g0:.2f}-{g1:.2f}: {" ".join(x["w"] for x in extra)}')
                words = sorted(words + extra, key=lambda x: x['s'])
        json.dump(words, open(f'{V}/{cid}.json', 'w'), ensure_ascii=False)
        json.dump(sil, open(f'{V}/{cid}.sil.json', 'w'))
        d = info['duration']
        sh('ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', f'fps=12/{d},scale=480:-2,tile=4x3', '-frames:v', '1', f'{V}/sheet_{cid}.png')
        clips.append(info)
        txt.append(f'===== {cid}  {info["name"]}  ({d:.1f}s)')
        txt.append('diam: ' + ' '.join(f'{x:.2f}-{y:.2f}' for x, y in sil))
        line = []
        for w in words:
            line.append(f'{w["w"]}@{w["s"]:.2f}')
            if w['w'][-1:] in '.?!':
                txt.append('  ' + ' '.join(line)); line = []
        if line: txt.append('  ' + ' '.join(line))
    json.dump(clips, open(f'{V}/clips.json', 'w'), indent=1)
    open(f'{V}/transcript.txt', 'w').write('\n'.join(txt) + '\n')
    print(f'\nSELESAI. Baca {V}/transcript.txt, lalu jalankan autocut.py {P} --script <naskah.txt>')

if __name__ == '__main__':
    main()

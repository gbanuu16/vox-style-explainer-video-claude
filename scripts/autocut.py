#!/usr/bin/env python3
"""Tahap 2 — usulan potongan untuk SEMUA klip: buang diam, take yang diulang, ucapan di luar naskah.
Pakai: autocut.py <proyek> [--script naskah.txt] [--gap 0.45] [--min-match 0.35]
Hasil: .vox/cuts.json  = [[klip_index(1..), masuk, keluar, "teks"], ...]  (urutan = urutan video)
       .vox/cuts_review.txt = apa yang DISIMPAN / DIBUANG + alasannya.  WAJIB dibaca dan dikoreksi manual.
Aturan:
 - kalimat = kata yang dipisah jeda >= 0.35 dtk atau tanda baca akhir
 - batas potongan ditarik ke tepi diam (Whisper sering memulai kata terlalu awal)
 - take ulang: kalimat yang mirip (rasio >= 0.6) dengan salah satu dari 4 kalimat sesudahnya -> buang yang lebih awal
 - sampah/penutup rekaman ("terima kasih", "dah", "cut", "oke", "eh") -> buang
 - --script: kalimat yang kecocokannya dengan naskah < min-match -> buang (luar naskah)
 - kalimat bersambung (jeda mentah < --gap 0.3) digabung; jeda lebih panjang dipotong rapat (sisa jeda alami ±0.24 dtk)
 - kalimat pendek yang semua katanya muncul lagi di kalimat sesudahnya = salah mulai -> buang; kata berulang-ulang = gagap -> buang
"""
import json, os, re, sys, argparse, difflib

JUNK = {'terima kasih', 'makasih', 'dah', 'udah', 'oke', 'ok', 'okay', 'cut', 'eh', 'ehm', 'em', 'hmm', 'sip', 'ya', 'yak', 'lanjut', 'ulang', 'sekali lagi', 'bentar', 'aduh', 'salah'}

def norm(t):
    return re.sub(r'\s+', ' ', re.sub(r'[^0-9a-z+ ]', ' ', t.lower())).strip()

def sentences(words, gap=.35):
    out, cur = [], []
    for i, w in enumerate(words):
        if cur and (w['s'] - cur[-1]['e'] >= gap):
            out.append(cur); cur = []
        cur.append(w)
        if w['w'][-1:] in '.?!':
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def snap(t0, t1, sil, prev_end, next_start):
    """Pull boundaries to the edges of silence; never cross the neighbours."""
    for a, b in sil:
        if a - .05 <= t0 <= b: t0 = max(t0, b - .12)
        if a <= t1 <= b + .05: t1 = min(t1, a + .12)
    t0 = max(t0 - .10, prev_end + .02, 0)
    t1 = min(t1 + .14, next_start - .02)
    return round(t0, 3), round(t1, 3)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('project'); ap.add_argument('--script'); ap.add_argument('--gap', type=float, default=.3)
    ap.add_argument('--min-match', type=float, default=.35)
    a = ap.parse_args()
    V = os.path.abspath(a.project) + '/.vox'
    clips = json.load(open(f'{V}/clips.json'))
    script = []
    if a.script:
        raw = open(a.script, encoding='utf-8').read()
        raw = re.sub(r'\([^)]*\)|\[[^]]*\]', ' ', raw)
        script = [norm(s) for s in re.split(r'(?<=[.?!])\s+|\n+', raw) if len(norm(s).split()) >= 3]
    def smatch(t):
        if not script: return 1.0
        n = norm(t)
        return max(difflib.SequenceMatcher(None, n, s).ratio() for s in script) if n else 0
    keep_all, review = [], []
    for ci, c in enumerate(clips, 1):
        words = json.load(open(f'{V}/{c["id"]}.json'))
        sil = json.load(open(f'{V}/{c["id"]}.sil.json'))
        ss = sentences(words)
        items = []
        for k, s in enumerate(ss):
            text = ' '.join(w['w'] for w in s)
            items.append(dict(k=k, t0=s[0]['s'], t1=s[-1]['e'], text=text, n=norm(text), why=None))
        for i, it in enumerate(items):
            if it['n'] in JUNK or (len(it['n'].split()) <= 2 and set(it['n'].split()) <= JUNK) or not it['n']:
                it['why'] = 'sampah/penutup rekaman'
                continue
            for j in range(i + 1, min(len(items), i + 5)):
                o = items[j]
                if not o['n']: continue
                head = ' '.join(o['n'].split()[:max(3, len(it['n'].split()))])
                r = max(difflib.SequenceMatcher(None, it['n'], o['n']).ratio(), difflib.SequenceMatcher(None, it['n'], head).ratio())
                if r >= .6:
                    it['why'] = f'take ulang (diulang di {o["t0"]:.2f}, mirip {r:.2f})'; break
            if not it['why']:
                toks = it['n'].split()
                if len(toks) >= 4 and len(set(toks)) <= len(toks) / 2:
                    it['why'] = 'gagap/ulang-ulang kata'
                elif len(toks) <= 6:
                    for o in items[i + 1:i + 7]:
                        if o['n'] and set(toks) <= set(o['n'].split()):
                            it['why'] = f'potongan/salah mulai (lengkapnya di {o["t0"]:.2f})'; break
            if not it['why']:
                m = smatch(it['text'])
                it['m'] = m
                if m < a.min_match: it['why'] = f'luar naskah (cocok {m:.2f})'
        kept = [it for it in items if not it['why']]
        # snap + merge
        cuts = []
        for idx, it in enumerate(kept):
            pe = kept[idx - 1]['t1'] if idx else 0
            ns = kept[idx + 1]['t0'] if idx + 1 < len(kept) else c['duration']
            t0, t1 = snap(it['t0'], it['t1'], sil, pe, ns)
            if cuts and it['t0'] - cuts[-1][5] < a.gap and it['k'] == cuts[-1][4] + 1:
                cuts[-1][2] = t1; cuts[-1][3] += ' ' + it['text']; cuts[-1][4] = it['k']; cuts[-1][5] = it['t1']
            else:
                cuts.append([ci, t0, t1, it['text'], it['k'], it['t1']])
        keep_all += [x[:4] for x in cuts]
        review.append(f'===== c{ci} {c["name"]}')
        for it in items:
            mark = 'BUANG' if it['why'] else 'SIMPAN'
            extra = f'  <- {it["why"]}' if it['why'] else (f'  (naskah {it.get("m", 1):.2f})' if script else '')
            review.append(f'  {mark:6} {it["t0"]:6.2f}-{it["t1"]:6.2f}  {it["text"]}{extra}')
    json.dump(keep_all, open(f'{V}/cuts.json', 'w'), indent=1, ensure_ascii=False)
    tot = sum(x[2] - x[1] for x in keep_all)
    review.append(f'\n{len(keep_all)} potongan, total {tot:.1f} dtk')
    open(f'{V}/cuts_review.txt', 'w').write('\n'.join(review) + '\n')
    print('\n'.join(review))

if __name__ == '__main__':
    main()

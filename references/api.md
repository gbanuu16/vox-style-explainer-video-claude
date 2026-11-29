# API: voxlib (scripts/voxlib.py) + voxextra (scripts/voxextra.py)

## Python (dipakai di .vox/beats.py)
| Fungsi | Isi |
|---|---|
| `TH(t0, t1, html, js)` | segmen on-cam. html = string/list (biasanya satu `clip(...)`), js = kode timeline |
| `BR(t0, t1, html, js, mid=[...])` | segmen B-roll. `mid` = stiker tepi `(id, key, x, y, w, rot, t_in, t_out)` (pop+melayang otomatis) |
| `clip(id, t0, t1, inner, track)` | grup bertimer (waktu absolut) |
| `st(id, key, x, y, w)` | stiker SVG ber-kontur putih (rotasi lewat `POP(el,t,rot)`) |
| `ic(key, w)` | ikon SVG inline di dalam teks pelat (pengganti emoji) |
| `nd(id, x, y, v, d=110, ring=False)` | node lingkaran ungu (pusat x,y); `ring=True` + `RING('#id .rg',t)` = sorotan "dibandingkan" |
| `bx(id, x, y, vals, sw, sh, fs)` / `bxw(n, sw)` | kotak berisi beberapa slot ungu (B+Tree/array); lebar total |
| `edges(id, [(a,b),...], color, w, cls)` | garis solid (`DRAW('#id-i')`); `cls='dsh'` = putus-putus (`DASH(...)`) |
| `path(id, d)` | coretan spidol merah bebas (`DRAW`) — lingkari/coret kata |
| `build(P, SEG, D, VD, sfx, punch, chapters, face, base=1.0, sfx_targets)` | tulis semua komposisi + index.html + sfx-mix.wav |
`SV` = pustaka stiker. Kunci: rewind play mag q shuffle tree minitree db folder tag ruler funnel rotate newdata node box3
branch stack leaf sign chain arrow sad happy check cross bolt clock code chartup bars hash key scale(.bm .pl .pr → `BALANCE`).
Setelah `install()` (voxextra) bertambah ±40 kunci (stickers_more): brain chat robot filmbot news phone mail bulb recipe cards cat
dog kid books cart stove basket pan spoon browser table warn lock calendar mask letters steth gavel coin thumb bell comment down
family office tap search stamp. Tambah stiker baru: `SV['nama'] = (viewBox, '<svg-body>')` di beats.py (gaya: stroke #111 3px,
isi #fff/#F4F0E4/#F4C70F + warna kategori).

## voxextra (Python) — `from voxextra import install, ui, sp, lower, add_shift, add_logo, add_bgm` lalu `install()`
| Fungsi | Isi |
|---|---|
| `install(new_stickers=None)` | muat stiker tambahan + CSS/JS komponen di bawah + label bab digeser ke kiri logo. Panggil SEBELUM membuat elemen |
| `ui(id, x, y, w, h, title, cls, body)` | jendela aplikasi fiktif (bar 3 titik + judul). `cls` g/o/b/k = warna bar. body = HTML bebas (`.mono`, `.bub`, `.tbl`) |
| `sp(id)` | panel kertas sobek kanan (x 1055–1960) untuk layout SPLIT — masuk `SLIDE('#id',t,1000,.6)` |
| `lower(id, num, text)` | lower-third angka + teks |
| `add_shift(P, [(t, x, dur)])` | geser kamera (`x:-400` = pemateri ke kiri, `0` = kembali); otomatis sembunyikan logo & label bab selama split |
| `add_logo(P, D, src)` | watermark logo bulat kanan atas (74 px, opacity .82) |
| `add_bgm(P, src, D, end_t, bed=-25)` | musik latar: loop crossfade → loudnorm bed → sidechain duck di bawah suara → `<audio id="bgm">`; `end_t` = musik naik di end screen |
| `subtitles(P, lines, D, kw)` / `sub_lines(words)` | subtitle dibakar — HANYA bila pengguna minta (default tidak) |

Kelas tambahan: `kw b/g/o/y/r/w` chip kata kunci tebal berwarna · `ck` baris checklist (ikon + teks) · `rc` kartu merah bernomor
(`<b class="n">1</b>`) · `tbl` tabel (th oranye; `td.m` mono) · `bub u/a/w` balon chat (+`<small>` pengirim) · `mono` teks
mono (`.h` hijau, `.d` abu) · `lt` lower-third · `thumb` (+`.pl`) thumbnail video · `lgo` logo bulat · `big` angka raksasa.
JS tambahan: `TYPE(el,t,dur,steps)` teks diketik · `UP(el,t)` naik + pop · `SLIDE(el,t,dx,d)` geser masuk · `STAMP(el,t,rot)` stempel.

## Kelas HTML
| Kelas | Bentuk |
|---|---|
| `dk s` / `dk h` | pelat kertas hitam sobek, teks kuning (s 44px, h 88px; atur `font-size`) · `.w` = teks putih di dalamnya |
| `mk` | stabilo kuning (animasi `MARK`) — satu per layar |
| `pw` / `pw kc` | kartu kertas putih / kartu label satu baris |
| `sk` | kode/angka mono di pelat gelap (`.k .c .b .y .g .r`) |
| `ch bl / yl / gr / rd / pk` | chip Big O (biru log n, kuning n, hijau 1, merah n², pink n log n) `<i></i>O(..)` |
| `tag` / `tag y` / `tag wb` | label mono kecil putih / kuning / badge putih solid (ROOT) |
| `board` | papan kertas gelap besar untuk diagram (BR) |
| `ct` | tengah horizontal |
| `cap` + `.hi` | keterangan di dalam kartu + stabilo (`HI`) |
| `mo b/g/y/r/m` | notasi mono berwarna kategori di dalam teks |
| `red` | stroke spidol merah untuk `path`/ellipse |

## JS (di string js segmen; waktu ABSOLUT detik master)
`IN(el,t,from,to,d,ease)` · `OUT(el,t)` · `PEEL(el,t)` keluar dikelupas · `SLAP(el,t,rot)` tempel kertas (judul/pelat) ·
`TEAR(el,t,rot)` dibuka sobek dari kiri (tag/keterangan) · `POP(el,t,rot)` stiker/node/chip · `MARK(el,t)` stabilo ·
`HI(el,t)` stabilo di kartu putih · `DRAW(el,t,d)` gambar garis · `DASH(el,t)` garis putus-putus · `RING(el,t,hold)` ·
`FLOAT(el,t0,t1,amp)` melayang · `SHAKE(el,t,deg,n)` goyang · `BALANCE(el,t)` timbangan seimbang ·
`tl.to/fromTo/set(el,vars,t)` untuk gerak khusus · BR saja: `cam(t,s,fx,fy,d,ease)`.
Otomatis: robekan masuk/keluar tiap BR, shade kolom kiri + PEEL semua overlay sebelum robekan tiap TH, label bab, settle zoom.
Satu `TH(...)` boleh berisi LIST beberapa `clip(...)` berurutan (dua segmen TH tidak boleh menempel).

## Tata letak 1920×1080 (teruji)
- TH: zona pemateri dari `.vox/zones.json` (`scripts/zones.sh`). Untuk pemateri di tengah (kepala 790–1100 × 190–570,
  badan 600–1300 × 540–720): kolom kiri x 60–580, kolom kanan x 1330–1880. Saat close-up 1.15: ≤ 540 dan ≥ 1360.
  Pelat kecil di y 140–150, pelat besar di y 240–340, baris berikut +60–80 px. Pelat 2 baris → turunkan elemen di bawahnya.
  Area atas y < 100 di kanan dipakai label bab + logo. Skala PUNCH tidak boleh < 1.0 (tepi video terlihat).
- TH SPLIT: kamera x −400 (pemateri di x ±200–900), panel `sp` x 1055+, jendela `ui` di x `X0=1090` lebar ±800,
  y 96–960. Kartu tag di bawah jendela y ≥ 970 bila perlu.
- BR: judul `ct` di y 110–200; board x 200–1720 y 180–1030; isi di x 240–1680; stiker tepi x < 190 / x > 1730.
- Label bab: kanan atas y 28–80 — jangan taruh judul di sana; zoom BR ≤ 1.05 jika ada judul di atas.
- Font: Hiragino Sans W6 (layar), JetBrains Mono (kode/angka/tag). Min 28px.

## voxmotion (Python) — `from voxmotion import *` lalu `install_motion()` (SETELAH `install()`)
| Fungsi | Isi |
|---|---|
| `kt(id, teks)` / `plate(id, teks, x, y, cls='dk s', fs, lh)` | teks kinetic per kata. `/` baris baru, `*kata*` stabilo (id+'m'), `_kata_` putih, `{ic:kunci:lebar}` ikon. `x=None` = tengah. Animasi: `SLAPW(id,t)` (atau `WORDS(id,t)`) |
| `stk(L, id, key, x, y, w, t_in, t_out, rot, how='POP', amp, sw)` | stiker + entri (`POP/DROP/SPIN/GROW`) + `ALIVE` sampai t_out; JS masuk list `L` → `J(js, *L)` |
| `stars(p, [(x,y)..], w)` + `burst(p, n, t)` | letupan bintang sesaat |
| `nd2(id,x,y,v,d)` / `slot(id,x,y,d)` / `lines(id,{k:(a,b)})` / `digits(name,n)` | node bercincin ber-id (`#id+'r'`) · lingkaran kosong · garis ber-id · counter berlapis (ROLL) |
| `use_file_transition(P, SEG)` / `add_file_transition(P, SEG)` | transisi dari file pengguna (setelah `scripts/transition.sh`); sebelum `build()` / paling akhir |
Stiker tambahan: person personb persong personk amb hosp crown printer map gear up dn hand eyes fifo star heart.
CSS tambahan: `.slot .cell .tile .idx .dg .ringb .hlbox .pill(.g/.y/.r) .rung .board(di TH juga) .tbl.tblx`.
JS: `WORDS SLAPW ALIVE(el,t0,t1,rot,amp,sway) DROP SPIN GROW ROLL(a,b,t) BUMP(el,t,s) BURST([ids],t)`.
Id berakhiran `bd sp gsp tb hl slt` = latar (papan/panel/kontainer/tabel/sorotan/slot) → diabaikan audit tumpukan.

## Skrip tambahan
- `scripts/mask.sh <proyek>` → `.vox/mask192.gray` (masker pemateri 4 fps) untuk `scripts/bake/audit_strict.py --rec`.
- `scripts/transition.sh <proyek> <file>` → `assets/transition.webm`, `assets/sfx/transition.mp3`, `.vox/transition.json`.

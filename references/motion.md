# Gerak (motion) — supaya tidak "slop" dan tidak "kaku"

Pengguna menolak versi yang gerakannya kaku (pop-muncul-diam-hilang) dan aset yang menumpuk atau menghalangi
pemateri (2026-11-28). Patokan di bawah ini berlaku untuk SEMUA naskah dan scene. Helper ada di `scripts/voxmotion.py`
(`install_motion()` setelah `install()`). Contoh lengkap yang lolos QA: `templates/beats_example_heap.py` (teknik saja).

## 1. Tidak ada elemen yang diam
- **Teks = per kata.** Pelat memakai `plate(id, 'kata kata/baris dua *stabilo*', x, y)`, lalu `SLAPW(id, t)` (pelat ditempel,
  kata naik satu-satu). Stabilo `MARK('#'+id+'m', t)` tepat pada katanya. Satu stabilo per layar.
- **Stiker selalu hidup.** Pakai `stk(L, id, key, x, y, w, t_in, t_out, rot, how)`: entri bervariasi lalu `ALIVE`
  (melayang + bergoyang) sampai keluar. Jangan stiker diam 3 dtk lebih.
- **Entri bervariasi** sesuai makna: `DROP` (jatuh memantul: benda/angka masuk), `SPIN` (ikon/centang), `GROW` (pohon,
  grafik), `POP` (umum), `SLAP` (pelat), `TEAR` (tag), `STAMP` (penekanan). Jangan semua `POP`.
- **Penekanan sesaat:** `BUMP` (denyut), `SHAKE` (salah/lambat), `BURST` bintang (`stars()` + `burst()`) saat "berhasil".
  Bintang diletakkan jauh dari pelat/stiker lain (audit menangkap tumpukan ≥ 0.4 dtk).

## 2. Ilustrasi bergerak di samping pemateri (bukan hanya stiker)
Di kolom aman TH (kanan biasanya) taruh kartu kecil yang MEMERAGAKAN kalimatnya:
- kartu dengan garis yang menggambar sendiri (EKG, grafik O(n) vs O(log n), garis waktu) — `DRAW` / dashoffset berulang;
- benda yang bergerak sesuai narasi: kaca pembesar menyusuri array, antrean conveyor, kotak masuk di ujung;
- angka/kartu yang bertukar, naik, atau mengantre.
Satu ilustrasi per beat. Lebar kartu ≤ 430 px, x ≥ 1430 (lihat §5).

## 3. Data bergerak = "magic move", bukan muncul-hilang
Untuk demo struktur data / algoritma / alur:
- elemen PINDAH dari tempat asalnya ke tujuan (antrean → slot pohon → sel array) dengan `fromTo` x/y offset + lintasan
  melengkung (x dua tahap dengan bulge, y bounce). Jangan fade di satu tempat lalu pop di tempat lain.
- tukar posisi dengan lengkungan berlawanan arah (satu bulge kiri, satu kanan), plus panah lengkung yang digambar.
- "dibandingkan" = `RING` di kedua node + garis penghubung jadi putih tebal sementara.
- angka baru oranye → ungu saat menetap; hasil = ungu terang + centang + letupan.
- counter berganti dengan `ROLL` (gulung), bukan set.
- tree + array (atau representasi lain) SELALU sinkron.
- Gerak yoyo pada elemen yang sudah digeser: pakai `yPercent`/`scale`, JANGAN `fromTo({y:0},…)` (mereset posisi; lihat pitfalls).

## 4. Demo panjang sambil bicara = SPLIT
Proses langkah-demi-langkah yang lama (puluhan detik) → TH SPLIT (`SHIFT` −400), bukan B-roll panjang:
- panel `sp()` + kontainer ber-id berakhiran `gsp` (diabaikan audit tumpukan) berisi `.board` gelap;
- judul bab di atas panel (label bab & logo otomatis disembunyikan), tag langkah di area kosong board,
  counter di bawah, total ditahan ≥ 1.5 dtk;
- semua posisi dihitung di Python (simulasi) → JS dibangkitkan, supaya hasil akhir PERSIS sesuai naskah.

## 5. Jangan menghalangi pemateri, jangan menumpuk
- Tangan pemateri sering keluar dari zona statis. Wajib: `scripts/mask.sh <proyek>` (masker per frame) lalu
  `scripts/bake/audit_strict.py --rec` (pemateri + tumpukan TH **dan B-roll** + label/logo). Target: hanya momen ≤ 1 dtk.
- Kolom aman praktis: kiri x ≤ 500, kanan x ≥ 1430 (sesuaikan dari masker). Kartu kanan jangan turun terlalu rendah
  (tangan sering naik ke y 450–650 di sisi kanan).
- Coretan merah (silang, lingkaran, centang hijau) dibuat dengan `path` (diabaikan audit) — jangan stempel stiker besar di atas teks.
- Stiker tepi B-roll (`mid`) di x < 190 / > 1730 dan jauh dari ujung pelat panjang.
- Zoom kamera B-roll ≤ 1.03 bila ada judul di y ≈ 128 (zoom 1.05 mendorong judul ke label bab).

## 6. B-roll juga tidak diam
- `cam()` bergerak pelan sepanjang segmen (push 1.03–1.04, `sine.inOut`) + fokus ke beat.
- Proses digambar terus berjalan: antrean conveyor, hitung 1→N bersamaan dengan tangga/batang, node meluncur di jalurnya.
- Tabel muncul utuh bila naskah minta, lalu sel kunci `BUMP` berurutan dan kolom jawaban disorot (`hlbox` berdenyut).

## 7. Transisi dari file pengguna
Bila folder video berisi file transisi (mis. `transisi-robekan.mov` ber-alpha) atau pengguna minta "pakai transisi yang ada di file":
`bash scripts/transition.sh <proyek> <file>` → `use_file_transition(P, SEG)` sebelum `build()` dan
`add_file_transition(P, SEG)` paling akhir. Titik kertas menutup penuh diukur otomatis dan ditaruh tepat di titik ganti;
robekan gambar voxlib diciutkan di baliknya; suara file menggantikan tear+whoosh otomatis.

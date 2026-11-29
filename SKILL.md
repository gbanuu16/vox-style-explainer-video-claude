---
name: vox-talkinghead-edit
description: Edit video talking head 16:9 (bahasa Indonesia) dari BANYAK klip/scene sekaligus mengikuti NASKAH apa pun — transkripsi semua klip, buang diam / take ulang / salah ucap / di luar naskah, gabung jadi satu master dengan jump cut yang di-dissolve mulus, color grade (D-Log/log → Rec.709 atau footage normal), framing footage asli 100% + close-up/zoom halus hanya bila naskah minta, overlay teks & stiker gaya kolase kertas (Vox Collage) yang TIDAK menutupi pemateri dan tidak saling tindih (diaudit otomatis), layout split untuk simulasi aplikasi / demo algoritma langkah-demi-langkah, motion yang HIDUP (teks kinetic per kata, stiker yang selalu bergerak, magic move data, ilustrasi bergerak di samping pemateri), B-roll motion graphic kertas sobek, kartu bab, transisi robekan kertas (digambar, atau FILE transisi milik pengguna), label bab, logo channel (opsional), musik lo-fi + SFX yang di-duck di bawah suara, tanpa subtitle, lalu proyek HyperFrames yang setiap asetnya bisa digeser/diedit di Studio dan render MP4 1920×1080. Gunakan SETIAP KALI pengguna memberi naskah + satu atau beberapa file video (.MP4/.MOV) dan minta digabung, dipotong, di-color grade, diberi motion graphic/B-roll/zoom/SFX/musik, "edit seperti video sebelumnya", "jadikan satu video", atau melanjutkan seri explainer ini — meski tidak menyebut nama skill. Untuk Shorts vertikal 9:16 satu klip pakai vox-shorts.
---

# Vox Talking-Head Edit (16:9, banyak scene, naskah & footage apa pun)

**Input:**
- **Naskah** dalam format apa pun: per scene/segmen dengan Arahan/Naskah/Visual/Audio/Catatan editor, Hook–Intro–Segmen–Rangkuman–Penutup, atau naskah polos.
- **Klip video** dari kamera apa pun (D-Log/log/Rec.709, 4K/1080p, 24–60 fps), satu atau banyak.
- Opsional: **nama channel & logo**, **panduan seri** (warna kategori, kamus, larangan), musik sendiri, **file transisi**
  (mis. `transisi-robekan.mov` ber-alpha di folder video — bila ada, atau pengguna bilang "pakai transisi yang ada di file", PAKAI).

Skill ini untuk channel APA PUN: nama channel, logo, dan warna kategori **kosong secara default**. Isi hanya dari yang
diberikan pengguna untuk proyek itu (tanyakan sekali bila naskah menyebut bumper/subscribe tapi nama atau logo tidak ada).
Jangan pernah memakai nama/logo channel dari proyek lain. Tanpa nama channel → bumper dilewati; tanpa logo → tanpa watermark.

SEMUA isi layar diambil dari naskah proyek itu. Gaya, ritme, dan aturan tata letak selalu sama: **`references/style.md`**
(wajib dibaca, panduan dari awal sampai akhir).

Skrip ada di `S=~/.claude/skills/vox-talkinghead-edit/scripts`. Satu proyek = satu folder (`<folder-video>/<slug>-vox`).

Bacaan:
- Wajib: `references/style.md`, `references/motion.md` (gerak hidup, anti-slop/kaku), `references/planning.md` (naskah → beat),
  `references/api.md` (komponen & tata letak), `references/pitfalls.md`.
- Sesuai kebutuhan: `references/sfx.md`, `references/preferences.md`.

Contoh teknik yang sudah lolos QA (isinya JANGAN disalin):
- `templates/beats_example_heap.py`: **contoh gerak terbaru** — 4 menit, 9 scene, teks kinetic, stiker hidup, ilustrasi bergerak,
  SPLIT panjang demo algoritma (tree + array sinkron, magic move, counter ROLL), transisi dari file pengguna, end card tanpa channel.
- `templates/beats_example_long.py`: 7 menit, split layout, UI, checklist, logo, musik.
- `templates/beats_example.py`: diagram di B-roll (era lama, gerak masih sederhana).

Butuh: Apple Silicon (mlx-whisper, terpasang otomatis), ffmpeg ≥ 7, node ≥ 22, `npx hyperframes`.

## Tahapan

1. **Transkripsi semua klip**, urut sesuai scene. Klip "Segmen N.2" adalah lanjutan Segmen N, jadi letakkan tepat setelahnya.
   ```
   python3 $S/prep.py <proyek> klip1 klip2 … --prompt "istilah dari naskah"
   ```
   - Hasil: `.vox/transcript.txt` dan `sheet_cN.png`.
   - Lihat lembar frame: framing, posisi wajah, dan apakah footage log (abu-abu datar).
   - Simpan kalimat naskah saja ke `.vox/naskah.txt`.

2. **Potongan**:
   ```
   python3 $S/autocut.py <proyek> --script <proyek>/.vox/naskah.txt
   ```
   Baca `cuts_review.txt`, lalu koreksi `cuts.json` manual:
   - Setiap kalimat naskah harus ada tepat sekali (take terakhir yang lengkap).
   - Jeda yang diminta arahan dipertahankan.
   - Improvisasi yang bermakna dikembalikan.
   - Buang halusinasi Whisper di bagian diam panjang ("Terima kasih"…) dan gumaman di ujung klip.
   - Sebutkan ke pengguna kata yang salah ucap tapi tidak bisa dibuang.
   - **autocut sering salah menandai kalimat ASLI sebagai "take ulang"** (kalimat mirip di scene yang sama, atau satu klip
     tanpa jeda panjang dianggap "luar naskah"). Cek setiap BUANG: kalau isinya beda makna / tidak diulang, kembalikan.

3. **Grade**: `bash $S/gradetest.sh <proyek> c1`, lalu lihat `grades.png`.
   - Log/D-Log → `--grade dlogm`, atau `--lut <cube>` dari pengguna.
   - Footage normal → `--grade none` (atau `rec709` bila datar).

4. **Master**:
   ```
   python3 $S/master.py <proyek> --grade … --width <lebar sumber, mis. 1920 atau 2560> --prompt "…"
   ```
   - Hasil: `assets/th.mp4`, `.vox/words.txt` (**sumber semua timing**), dan `master.json`.
   - **4b. Haluskan jump cut (wajib)**: `cd <proyek> && python3 $S/smooth.py`. Setiap potongan jadi dissolve 8 frame; durasi dan sinkron tetap.
   - **4c. Zona pemateri (wajib)**: `bash $S/zones.sh <proyek>` → lihat `.vox/zones_grid.png`, lalu tulis `.vox/zones.json`:
     ```json
     {"face":[x,y], "head":[x0,y0,x1,y1], "body":[x0,y0,x1,y1], "ok_pairs":[]}
     ```
   - **4d. Masker pemateri per frame (wajib)**: `bash $S/mask.sh <proyek>` (±3 mnt / 4 mnt video). Tangan pemateri sering keluar
     dari zona statis; masker ini dipakai `audit_strict.py`. Lihat `.vox/mask_sheet.png`.

5. **Proyek HyperFrames**:
   ```
   bash $S/init.sh <proyek> [logo.png|jpg]
   ```
   Ini membuat scaffold 1920×1080, menyalin SFX seri, menyalin `.vox/beats.py` dari template, dan menyalin `assets/logo.*`.
   Logo di bawah 300 px → beri tahu pengguna. Tanpa logo/nama channel → jangan isi apa pun (end card memakai ajakan umum).
   - **File transisi pengguna** (opsional): `bash $S/transition.sh <proyek> <file.mov>` → `assets/transition.webm` + suara +
     `.vox/transition.json` (titik kertas menutup penuh diukur otomatis). beats.py memanggil `use_file_transition()` /
     `add_file_transition()` (sudah ada di template; no-op tanpa file).

6. **Rencana & build** (lihat planning.md dan style.md):
   - a. **Tabel beat** di `REVIEW.md` untuk SEMUA scene: detik (words.txt) | kata pemicu | TH/TH-split/BR | elemen | SFX.
   - b. **Isi `.vox/beats.py`**:
     - `SEG`: TH/BR bergantian; satu TH boleh berisi beberapa `clip`.
     - `SHIFT` untuk split, `REG` untuk close-up, `SFX`, dan `CHAPTERS`.
     - Elemen muncul tepat pada katanya. Emoji diganti stiker SVG. Istilah selalu disertai padanan sederhana. Warna kategori dari panduan.
     - **Gerak hidup (references/motion.md):** `plate()+SLAPW` teks per kata, `stk()` stiker dengan ALIVE, entri bervariasi
       (DROP/SPIN/GROW), ilustrasi bergerak di samping pemateri, data pindah dengan magic move, B-roll kamera & proses terus bergerak.
     - Demo algoritma/proses panjang sambil bicara → TH SPLIT dengan papan gelap (posisi dihitung simulasi Python).
     - **Tanpa subtitle.**
   - c. **Musik**: `node $S/bgm.mjs <proyek>` (lo-fi dari katalog HeyGen; token kedaluwarsa → `npx hyperframes auth refresh`),
     lalu isi `BGM=` dan `end_t=` (awal end screen) di beats.py.
   - d. **Build + bake + audit tata letak**: `bash $S/bake/run_audit.sh <proyek>`.
     - Menjalankan beats.py, lalu `bake.py` (setiap aset jadi klip sendiri dengan tween literal, supaya bisa digeser di Studio), lalu audit tiap 0,2 dtk.
     - Audit mengecek aset TH yang menutup WAJAH/BADAN (zona ikut zoom dan geser kamera), aset yang saling tindih, dan aset yang menimpa label bab atau logo.
     - Perbaiki di beats.py lalu ulangi sampai hanya tersisa momen ≤ 1 dtk saat transisi.
     - **Lalu audit ketat (wajib):** `cd <proyek> && python3 $S/bake/audit_strict.py --rec` — aset vs MASKER pemateri per frame,
       tumpukan di TH **dan B-roll**, label bab/logo. Harus "LULUS" (tidak ada momen > 1 dtk).
   - e. **QA visual**:
     ```
     npx hyperframes check --json        # 0 error
     npx hyperframes snapshot --at "<detik tiap beat + pergantian>"
     ```
     BACA contact sheet. Cari teks terpotong, elemen yang tidak hilang, dan teks yang tampil < 1.2 dtk.
     Untuk demo data (tree/array/antrean): snapshot BERURUTAN di tengah gerak (mis. tiap 0.2–0.3 dtk saat tukar posisi) dan di
     akhir tiap langkah — pastikan posisi akhir PERSIS sesuai naskah dan tidak ada node yang lewat di belakang badge/label.
   - f. **Loudness**: `python3 $S/loudness.py <proyek>` → harus LULUS.

7. **Preview untuk pengguna**:
   ```
   cd <proyek> && npx hyperframes preview --background
   ```
   - Beri link `http://localhost:<port>/#project/<nama>` (cek `curl` 200).
   - Jelaskan: setiap aset adalah klip sendiri yang bisa digeser waktu dan posisinya; animasinya ikut.
   - **Setelah pengguna mengedit di Studio:**
     - Cek `npx hyperframes history --json` sebelum mengubah apa pun.
     - Edit file komposisinya langsung, atau, bila harus membangun ulang dari beats.py, beri tahu pengguna edit mana yang tertimpa.
     - Undo di Studio bisa ikut membatalkan perubahan dari luar; periksa `index.html`.

8. **Render**: `bash $S/render.sh <proyek> <out.mp4>` (render di background; 4 menit ≈ 3–4 menit render).
   - Bila pengguna minta "hasil dalam HyperFrames", tetap tawarkan/lanjutkan render MP4 setelah preview — pengguna biasanya
     juga menunggu file MP4-nya.
   - Cek durasi = root, sekitar −15 LUFS, peak ≤ −1 dBFS, lalu lihat `.vox/final_sheet.png`.
   - Versi baru → nama baru (`final v2.mp4` …); versi lama jangan dihapus.
   - Laporkan dalam bahasa Indonesia santai:
     - tabel segmen;
     - apa yang dipotong (detik sumber) dan dissolve "tahan frame" (bila ada);
     - grade, framing, musik, dan logo;
     - hasil audit dan QA (apa yang dilihat vs hanya diukur);
     - asumsi;
     - path MP4 dan link preview.

## Banyak scene / video panjang
- Semua klip masuk sekaligus di tahap 1. `cuts.json` dan `words.txt` mencakup seluruh video, dengan satu `beats.py` untuk semua scene.
- Setiap segmen menjadi komposisi sendiri, jadi jumlah scene tidak dibatasi. Render > 5 menit → di background.
- Label bab: satu per bab/scene naskah, yaitu `CHAPTERS={'labels':[...], 'start':t, 'active':[(t, i), ...]}`.
- Episode baru dari seri yang sama: pakai gaya, SFX, grade, logo, dan warna kategori yang sama; variasikan stiker.

## Ringkas gaya (detail: references/style.md)
- **Framing:** 100% asli, dengan close-up dan zoom halus hanya bila naskah minta. Setiap jump cut di-dissolve.
- **Overlay TH:** hanya di kolom aman. Bahasanya: pelat hitam sobek + teks kuning (`dk`), stabilo (`mk`), chip kata kunci
  berwarna (`kw`), kartu putih (`pw`), tag mono, stiker SVG, coretan merah, checklist (`ck`), kartu merah (`rc`), dan tabel.
- **Simulasi saat bicara:** layout SPLIT (`SHIFT` −400, `sp()` + `ui()` + `TYPE`, atau papan gelap untuk demo data). Logo dan label bab disembunyikan otomatis.
- **Gerak:** tidak ada yang diam — teks per kata, stiker hidup, magic move, ilustrasi bergerak (references/motion.md).
- **B-roll:** hanya untuk yang perlu digambar. Kartu bab, bumper channel (bila ada nama/logo), dan end screen memakai latar hidup + robekan kertas yang digambar.
- **Audio:** SFX seri dan lo-fi ±20 dB di bawah suara, keduanya di-duck.
- **Branding & Studio:** nama channel & logo KOSONG secara default; watermark kanan atas hanya bila pengguna memberi logo. Tanpa subtitle. Semua aset bisa diedit di Studio.

# Jebakan yang sudah terjadi (jangan diulang)

## Potong & master
- Whisper sering memulai kata terlalu awal (mis. 4.94 padahal suara 5.48) → `autocut` menarik batas ke tepi diam. Tetap cek awal tiap potongan.
- Whisper melewatkan take ulang setelah jeda panjang → `prep.py` mengisi celah bicara yang tak tertranskrip (lihat baris "+ isi celah").
- Salah ucap bisa terdengar seperti istilah ("Red Bull, eh" → "Red-Black, Red-Black") → aturan salah-mulai membuangnya; cek `cuts_review.txt`.
- Whisper menghalusinasi di akhir file ("Terima kasih", kalimat berulang di detik yang sama) → dibuang `clean()`/JUNK.
- Jam kata SELALU dari `words.txt` master (transkripsi ulang), bukan dari klip mentah + offset (frame rounding menggeser ±0.2 dtk).
- ffmpeg 8: `-filter_complex_script` tidak ada → pakai `-/filter_complex file`.
- Footage DJI 4K HEVC 10-bit: decode lambat (±0.5x realtime). Master 2560×1440 supaya punch-in 133% tetap tajam.

## HyperFrames / animasi
- Elemen "berat" (clip-path, radial-gradient, blur) > ~40 per komposisi → frame hitam saat render. Karena itu tiap segmen = komposisi sendiri. Jangan pakai radial-gradient di node/slot; jangan `filter:blur` di tween.
- Sub-komposisi: jangan `tl.shiftChildren` ke negatif (GSAP menormalkan ulang → waktu kacau). voxlib memakai `at(t)=t-T0` di setiap `tl.*`. Di beats js SELALU pakai `tl.to/fromTo/set` (proxy), bukan `TL` langsung.
- Pilih elemen dengan id unik global (selector string GSAP mencari di seluruh dokumen). `build()` menolak id ganda.
- `TEAR` awal harus opacity 0 (kalau tidak, strip -60px di kiri elemen terlihat sebelum waktunya).
- Garis `pathLength="1"` + `stroke-dasharray:1` = garis penuh; untuk putus-putus pakai dasharray pecahan (`.dsh` = .1 .075).
- POP 0.7 dtk yang belum selesai saat OUT → elemen tetap terlihat (warning `gsap_tween_tail`). POP ≥ 0.8 dtk sebelum OUT.
- Zoom kamera BR mendorong judul atas ke bawah label bab → judul y ≥ 110 dan zoom ≤ 1.05 bila ada judul.
- Emoji: font Apple Color Emoji tak dikenal lint → jangan pakai emoji; pakai stiker SVG.
- Video ber-alpha (webm VP9 yuva420p) bisa diputar HyperFrames, tapi transisi digambar (voxlib) lebih bagus menurut pengguna.
- Grade di-bake ke th.mp4 oleh ffmpeg (LUT .cube). Jangan menambah filter CSS ke video.

## Audio
- `alimiter` default `level=enabled` menaikkan volume (SFX malah jadi -3.7 dBFS) → selalu `level=disabled`.
- `amix` + `apad` tanpa batas bisa macet → `apad=whole_dur=D`.
- Ducking pakai file wav suara (`.vox/voice48.wav`), bukan th.mp4 (stream video 4K ikut dibaca → sangat lambat).

## Transisi & framing
- Jump cut: jam potongan di master ≠ `master_in` (kuantisasi frame per potongan menumpuk ±0.5 dtk). `smooth.py` menghitung
  frame awal tiap potongan dengan menjalankan filter yang sama per potongan — jangan tebak dari detik.
- Klip tanpa ekor/pre-roll (potongan di ujung file) → dissolve "tahan frame" (bayangan sesaat). Sebutkan ke pengguna.
- Dua tween skala kamera yang tumpang tindih (zoom cepat "kembali" + REG) → lompatan; pakai satu tween per perubahan.
- `tl.set` skala di dalam window BR yang bertabrakan dengan settle → kedip. Titik REG di dalam BR jangan diberi set sendiri.

## Tata letak
- `.kw` adalah flex: `<br>` di dalamnya TIDAK memecah baris → kecilkan font atau pakai `.dk`.
- Pelat dijadikan 2 baris → tingginya bertambah ±60 px; turunkan tag/kartu di bawahnya (audit akan menangkap).
- Snapshot pembanding harus dari state yang sama (subtitle/geser kamera terpasang) — kalau tidak, PSNR menyesatkan.

## Studio / bake
- Undo di Studio bisa mengembalikan perubahan dari luar (beats.py) → subtitle/geser kamera hilang. Selalu cek
  `npx hyperframes history --json` sebelum membangun ulang; jelaskan ke pengguna bila ada yang dipulihkan.
- Studio hanya membaca tween literal `tl.to/fromTo/set("#id", {...}, angka)`; helper (POP/SLAP…) tidak terbaca → `bake.py`.
- Nilai relatif (`rotation:'+=5'`) gagal lint `gsap_relative_value_second_writer` setelah bake → bake mengganti ke nilai
  absolut dari playback berurutan.
- Target tween yang memuat `<style>` (selector `#x > *`) → bake melewatinya.
- File hasil bake ditandai `// hf-baked`; sumber asli di `.vox/compositions_prebake`. Jangan bake di atas file ber-tanda.
- `timeline move` CLI hanya memindah klip; Studio (UI) juga menggeser tween lewat `shift-positions`.
- Aset yang tampil sampai akhir segmen hanya bisa digeser lebih awal (batas = durasi komposisi).

## Musik
- Token HeyGen bisa kedaluwarsa → `npx hyperframes auth refresh`; kalau gagal, minta file lo-fi bebas royalti dari pengguna.
- Bed −29 LUFS terlalu pelan (tak terdengar); −25 LUFS + duck = ±20 dB di bawah suara.

## Dari proyek explainer struktur data (2026-11-28)
- **autocut salah buang kalimat asli**: satu klip panjang tanpa jeda > 0.4 dtk dianggap "luar naskah"; dua kalimat mirip di scene
  yang sama dianggap "take ulang". Cek setiap BUANG di `cuts_review.txt`, kembalikan yang maknanya beda.
- **Zona statis tidak cukup**: tangan pemateri keluar dari `zones.json` → aset "menghalangi pembicara" tanpa terdeteksi.
  Pakai `scripts/mask.sh` + `scripts/bake/audit_strict.py --rec` (juga mengecek tumpukan di B-roll; `analyze.py` hanya TH).
- **Yoyo `fromTo({y:0},{y:-18})` pada elemen yang sudah digeser** (node hasil tukar posisi) mereset y ke 0 → node lompat ke
  posisi awal, susunan tree salah. Denyut/lompat bareng pakai `yPercent` atau `scale`.
- **Kelas bentrok**: `.big` = angka raksasa kuning bergaris (voxextra). Jangan pakai sebagai modifier tabel/kartu
  (teks tabel jadi kuning bergaris) — pakai `tblx`.
- **Id stabilo `kt()` = id + 'm'**: elemen lain jangan diberi id yang sama (mis. pelat `h2a` + stiker `h2am` → id ganda).
  `build()` menolak id ganda; beri stiker sufiks lain (`h2amb`).
- **Tabel**: tanpa `table-layout:fixed` lebar kolom diabaikan → kotak sorot kolom meleset; ikon di header bisa meluber ke
  kolom sebelah (`white-space:nowrap` + fixed). `tbl tblx` sudah fixed.
- **Ikon tinggi di pelat** (`ruler` tegak) membuat pelat sangat tinggi dan menimpa baris di bawahnya. Pakai ikon pendek.
- **Zoom `cam()` 1.05 di B-roll berjudul** mendorong judul ke label bab → maks 1.03.
- **Node bergerak lewat di belakang badge/tag** (ROOT di sisi kiri, node tukar posisi melengkung ke kiri). Letakkan badge di sisi
  yang tidak dilewati lintasan, atau atur arah bulge.
- **Tag panjang di panel split** terpotong di tepi kanan panel → teks langkah ≤ ±20 karakter, font 28–32.
- **Bintang BURST / stiker tepi** mudah menimpa pelat saat muncul → taruh di ruang kosong, cek audit_strict.
- **Teks yang tampil < 1.05 dtk** (`line_unread`): pelat yang muncul di akhir segmen ikut terkelupas otomatis 0.45 dtk sebelum
  robekan. Majukan pemicunya, perpanjang clip/segmen ke jeda berikutnya, atau pindahkan teks ke segmen berikut.
- **audit.mjs** dulu merekam kamera hanya sampai 427 dtk (video lebih panjang → split/zoom tak terbaca); sekarang mengikuti durasi root.
- **File transisi .mov ProRes 4444**: HyperFrames butuh webm VP9 `yuva420p` (`transition.sh`). Suara transisi di-mix lewat SFX
  (video transisi `muted`), dan auto tear/whoosh voxlib dibuang (`use_file_transition`) supaya tidak dobel.

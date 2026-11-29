# Preferensi pengguna (dari koreksi langsung) — ringkasan; detail gaya: style.md

- Talking head TETAP banyak tampil: B-roll hanya untuk yang perlu digambar; simulasi saat bicara → layout SPLIT.
- Framing kamera = **footage asli (100%)**, bukan 120% (dikoreksi 2026-11-27). Close-up/zoom hanya yang diminta naskah,
  masuk/keluar dengan zoom halus.
- **Transisi harus mulus**: setiap jump cut di-dissolve 8 frame (`smooth.py`), close-up ↔ wide tidak boleh loncat.
- **Aset tidak boleh menutupi pemateri** (wajah + badan) dan **tidak boleh saling tindih**, termasuk dengan label bab/logo
  (dikoreksi 2026-11-27) → `zones.sh` + `bake/run_audit.sh` wajib.
- **Tanpa subtitle** yang dibakar ke video (pengguna menolak, 2026-11-27).
- Musik latar lo-fi ±20 dB di bawah suara (di-duck), naik sedikit di end screen; logo channel (bila diberikan) sebagai watermark kanan atas
  + di bumper & end screen. Skill dipakai untuk banyak channel: nama/logo/warna channel kosong secara default.
- **Semua aset harus bisa digeser/diedit di HyperFrames Studio** (`bake.py`) dan pengguna diberi link preview.
- Motion graphic muncul **tepat saat kata diucapkan**, sesuai naskah/narasi.
- Yang dianggap "slop" (jangan): overlay fade/slide polos, emoji karakter, latar B-roll polos, sapuan robekan sederhana,
  SFX nada sintesis, SFX lebih keras dari suara.
- Yang disukai: gaya kolase kertas seri (pelat hitam sobek + teks kuning, stabilo, stiker SVG berkontur putih, chip kata
  kunci berwarna, jendela aplikasi fiktif dengan teks diketik), latar hidup, coretan spidol merah, transisi robekan digambar.
- Color grade D-Log M: LUT resmi Pocket 3 + sedikit dingin, saturasi 0.9, kontras 1.07 (`master.py --grade dlogm`);
  footage normal: `--grade none`.
- Buang semua bagian diam, salah ucap, take ulang (pakai take terakhir), ucapan di luar naskah.
- Bahasa balasan: Indonesia santai. Sebutkan kata yang ragu (salah dengar Whisper), asumsi, dan apa yang dilihat vs hanya diukur.
- Gerak harus banyak dan hidup (dikoreksi 2026-11-28: "terlalu slop dan kaku", aset menumpuk/menghalangi): teks per kata,
  stiker bergerak terus, magic move, ilustrasi bergerak; wajib lulus audit ketat dengan masker pemateri. Lihat motion.md.
- File transisi milik pengguna di folder video dipakai sebagai transisi TH↔BR bila diminta.
- Hasil = proyek HyperFrames (link preview Studio) DAN MP4; render setelah preview.
- Ubah HANYA skill ini bila pengguna meminta update skill (jangan mengubah skill lain).

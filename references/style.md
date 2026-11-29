# Gaya edit (dari awal sampai akhir) — berlaku untuk SEMUA naskah & footage

Semua aturan di sini sudah dikoreksi langsung oleh pengguna. Isi layar selalu dari naskah proyek. Gaya, ritme, dan
aturan tata letak di bawah ini tetap sama di setiap video.

## 1. Potongan (cut)
- Buang diam, salah ucap, take ulang (pakai take terakhir yang lengkap), ucapan di luar naskah, gumaman di ujung klip,
  serta halusinasi Whisper di bagian diam ("Terima kasih", "Jangan lupa share" dsb.).
- Improvisasi yang bermakna tetap dipakai. Jeda yang diminta arahan pembicara tetap dipertahankan.
- Klip "Segmen N.2 / N.3 …" adalah lanjutan Segmen N: satu bab, satu label chapter, dan dipotong berurutan.
- **Jump cut tidak boleh meloncat kasar.** `smooth.py` memberi dissolve 8 frame di setiap potongan. Durasi dan
  sinkron suara tidak berubah.

## 2. Warna
- D-Log / log: LUT resmi kamera, lalu koreksi seri (`--grade dlogm` / `--lut`).
- Footage normal Rec.709: `--grade none`, atau `rec709` bila tampak datar. Lihat `grades.png`; koreksi seri bisa
  membuat footage normal jadi pucat.
- Jangan pernah memakai filter CSS pada video.

## 3. Framing kamera
- Dasar = **footage asli 100%** (`base=1.0`). JANGAN 120%, dan jangan seling skala di setiap jump cut.
- Close-up (1.12–1.15) hanya di bagian yang naskah minta: hook dramatis, "bukan sulap", kalimat penting.
- Perpindahan close-up ↔ wide memakai zoom halus 1.1 dtk (`sine.inOut`), bukan loncat.
- "Zoom cepat" (1.25–1.3, 0.3 dtk) hanya di momen yang disebut naskah.
- Pusat zoom = wajah (`.vox/zones.json` → `face`).

## 4. Overlay di talking head (TH)
- Overlay **tidak boleh menutup wajah atau badan pemateri**. Overlay juga tidak boleh saling tindih, dan tidak boleh
  menimpa label bab atau logo. Zona pemateri diukur per proyek (`zones.sh`). Kolom aman ada di kiri dan kanan
  zona badan; saat close-up, zona ini ikut melebar.
- Teks panjang dipecah jadi 2 baris, bukan dibiarkan melebar ke wajah. Maksimal 2 baris per pelat, dan satu stabilo
  (`mk`) per layar.
- Satu beat, satu fokus: pelat lama dikelupas (`PEEL`) sebelum pelat baru masuk di area yang sama. Pelat di bawahnya
  diturunkan bila pelat atas jadi 2 baris.
- Simulasi atau UI besar (aplikasi, galeri, chat, tabel) saat talent bicara memakai **SPLIT**:
  - kamera geser −400 px selama 0.7 dtk (`SHIFT`);
  - panel kertas sobek masuk dari kanan (`sp()`), lalu jendela `ui()` di atasnya;
  - logo dan label bab disembunyikan otomatis;
  - panel keluar lalu kamera kembali ke tengah.
- Wajib diverifikasi dengan `bake/run_audit.sh`: hanya boleh tersisa momen ≤ 1 dtk saat transisi. Tumpukan yang
  disengaja (coretan di atas ikon, jari menekan tombol) didaftarkan di `zones.json.ok_pairs`.

## 5. Bahasa visual (kolase kertas seri)
- **Pelat hitam sobek + teks kuning** (`dk`). Masuk dengan `SLAP`.
- **Stabilo kuning** (`MARK`) pada kata kunci.
- **Kartu putih** (`pw`) dan **chip kata kunci berwarna** (`kw b/g/o/y/r/w`). Masuk dengan `POP`.
- **Tag mono** (`tag`). Masuk dengan `TEAR`.
- **Stiker SVG berkontur** (`st`, ±70 kunci). Tidak pernah pakai karakter emoji.
- **Coretan spidol merah** (`path` + `DRAW`): lingkari atau coret.
- **Checklist** (`ck`), **kartu merah bernomor** (`rc`), **tabel** (`tbl`).
- **Jendela aplikasi fiktif** (`ui`) dengan teks yang diketik (`TYPE`).
- Istilah teknis selalu disertai padanan sederhana. Warna kategori diambil dari panduan seri, dan dipakai konsisten
  di kartu, chip, stiker, dan jendela.
- Font: Hiragino Sans W6 (layar) dan JetBrains Mono (kode/angka/tag). Ukuran minimal 28 px.
- Elemen muncul **tepat pada katanya** (`words.txt`), dan bertahan ≥ 0.5 dtk + 0.3 dtk per kata.

## 6. B-roll (BR)
- BR hanya untuk yang perlu digambar: proses, alur, perbandingan, kartu bab, ilustrasi contoh (anak, kucing, buku…),
  rangkuman besar, dan end screen.
- Latar selalu hidup: kertas bergaris, cincin merah, lingkaran gelap, dan stiker tepi yang melayang. Kamera parallax
  ≤ 1.06.
- Kartu bab: "BAGIAN N" + judul besar berwarna kategori + sub-judul + 3 stiker, sekitar 3–6 dtk, dengan bass-drop.
- Bumper intro channel ±3 dtk (logo + nama channel) — HANYA bila pengguna memberi nama/logo channel untuk proyek itu;
  kosong = lewati bumper. Jangan memakai channel dari proyek lain.
- End screen: slot video berikutnya + logo subscribe + "Sampai jumpa!". Tahan ±2 dtk setelah suara habis.
- Talking head tetap dominan: segmen BR 3–15 dtk, dan setiap 60 dtk wajah terlihat ≥ 40%.

## 7. Transisi
- Bila pengguna punya FILE transisi (folder video / "pakai transisi yang ada di file"): pakai file itu di setiap TH ↔ BR
  (`scripts/transition.sh` + `use_file_transition`/`add_file_transition`; kertas menutup penuh tepat di titik ganti).
- Tanpa file: TH ↔ BR memakai robekan kertas yang digambar: tepi bergerigi miring, serat krem, pita kuning, serpihan, dan
  zoom-settle. Robekan mulai 0.42 dtk sebelum titik ganti, di jeda antar-kalimat.
- Jangan pakai fade/slide polos. Overlay keluar dengan `PEEL` sebelum robekan (otomatis).

## 8. Audio
- Suara talent −16 LUFS di master. Hasil akhir sekitar −15 LUFS, peak ≤ −1 dBFS.
- SFX seri (kertas, spidol, pop, whoosh, ding, buzz, typing, notification…) di-duck di bawah suara dan tidak boleh
  lebih keras dari talent (`loudness.py` LULUS). Jangan pakai nada sintesis.
- **Musik latar lo-fi**:
  - Sumber: katalog HeyGen lewat `bgm.mjs`, atau file dari pengguna.
  - Di-loop dengan crossfade, sekitar 20 dB di bawah suara, dan di-sidechain-duck.
  - Fade in 1.5 dtk dan fade out 2.5 dtk; naik sedikit di end screen (`add_bgm(end_t=)`).

## 9. Branding
- Logo channel (bila diberikan): watermark bulat di kanan atas (`add_logo`), dipakai juga di bumper dan slot subscribe end screen.
  Tanpa logo: tanpa watermark, slot subscribe memakai stiker `bell`/`thumb`.
  Bila resolusi logo < 300 px, sebutkan ke pengguna. Label bab digeser ke kiri logo (otomatis `install()`).
- Label bab: satu per bab naskah; yang aktif disorot kuning.

## 10. TIDAK dipakai
- **Subtitle** yang dibakar ke video (pengguna menolak). `voxextra.subtitles()` hanya dipakai bila pengguna memintanya
  secara eksplisit.
- Framing 120%, emoji karakter, latar polos, overlay fade/slide polos, dan SFX yang lebih keras dari suara.

## 10b. Gerak (wajib, detail references/motion.md)
- Tidak ada elemen yang diam: teks muncul per kata, stiker selalu melayang/bergoyang, entri bervariasi (DROP/SPIN/GROW/POP).
- Di samping pemateri ada ilustrasi yang MEMERAGAKAN kalimat (garis menggambar sendiri, benda bergerak), bukan hanya stiker.
- Data/proses = magic move (pindah dari asal ke tujuan dengan lintasan melengkung), counter ROLL, "dibandingkan" = ring + garis putih.
- B-roll: kamera dan proses terus bergerak; tabel utuh lalu sel kunci berdenyut.
- "Slop" juga berarti: menumpuk atau menghalangi pemateri — wajib lulus `audit_strict.py` (masker per frame).

## 11. Bisa diedit
- Setiap aset menjadi klip sendiri di HyperFrames Studio, dan animasinya `tl.fromTo("#id", …)` literal (`bake.py`).
  Dengan begitu pengguna bisa menggeser waktu dan posisinya.
- Setelah pengguna mengedit di Studio, jangan jalankan `beats.py` lagi tanpa memeriksa `npx hyperframes history`.

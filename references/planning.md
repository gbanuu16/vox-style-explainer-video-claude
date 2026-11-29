# Dari naskah + video → rencana segmen & beat

Naskah dan video SELALU berbeda tiap proyek. Semua isi layar (teks, angka, warna, istilah, urutan) diambil dari
naskah dan dokumen panduan yang diberikan pengguna untuk video itu — bukan dari contoh B+Tree. Contoh hanya teknik.

## 1. Baca input
Format naskah yang biasa dipakai pengguna (per scene, bisa banyak scene sekaligus):
- **Scene N — JUDUL (mulai–selesai detik)** — rentang detik naskah hanya perkiraan; jam asli dari `words.txt` master.
- **Arahan pembicara** — nada/jeda. Jeda yang diminta ("beri jeda sebelum X") → jangan dirapatkan di `cuts.json`.
- **Naskah** — kalimat yang diucapkan. Dipakai `autocut.py --script` untuk membuang ucapan di luar naskah.
- **Visual** — daftar "Pas '<kutipan>': <yang muncul>". Ini daftar beat. Kutipan → cari kata pertamanya di `words.txt`.
- **Audio/SFX** — cue SFX per momen (whoosh, pop, ding, tick, buzz…) → petakan ke pustaka (references/sfx.md).
- **Catatan editor** — larangan/kewajiban (mis. "jangan jelaskan rotasi", "garis putus-putus wajib"). Patuhi.
Format lain juga umum, misalnya "Segmen N" dengan blok **Visual / Audio/SFX / Catatan editor**, bagian Hook / Intro / Rangkuman /
Penutup + CTA, atau naskah polos tanpa arahan visual. Untuk naskah polos, rancang sendiri visualnya dari makna kalimat dan
tandai sebagai usulan. Nama file klip "Segmen N.2/N.3" = lanjutan Segmen N (satu bab).
Jika pengguna memberi dokumen panduan seri (warna kategori, kamus istilah, "JANGAN klaim…"), baca dulu dan ikuti.
Aset yang disebut naskah tapi tidak ada (logo, gambar produk) → tanyakan sekali, atau buat placeholder yang jelas dan sebutkan.
Jika naskah tidak menyebut sesuatu (angka contoh, warna), pilih yang netral dan SEBUTKAN sebagai asumsi.

## 2. Petakan beat ke waktu
Buat tabel dulu (tulis di REVIEW.md), satu baris per beat:
| detik (master) | kata pemicu | tampil di | elemen | SFX |
Cara: untuk tiap "Pas '…'" cari kata pertama kutipan di `.vox/words.txt` (kata@detik). Ucapan bisa beda dari naskah
(improvisasi, salah dengar Whisper: "ON"=O(n), "FVL"=AVL, "Babel Street"=B+Tree) — cocokkan dengan makna, bukan huruf.

## 3. TH (on-cam) atau BR (B-roll)?
- **TH**: hook/pembuka, pertanyaan retoris, definisi singkat, daftar nama/istilah, pengantar contoh, kalimat transisi,
  perbandingan sederhana yang muat sebagai dua kartu di kiri-kanan wajah. Teks di kolom kiri, stiker di kanan.
- **BR**: semua yang butuh DIGAMBAR: struktur data, langkah algoritma, grafik, perbandingan rumit, judul besar, penutup.
- Pergantian TH↔BR hanya di jeda antar-kalimat (≥ 0.2 dtk diam di words.txt). Robekan mulai 0.42 dtk sebelum titik ganti,
  jadi kata terakhir segmen lama selesai ≥ 0.4 dtk sebelum ganti bila memungkinkan.
- Ritme: segmen 3–15 dtk; jangan > 15 dtk B-roll tanpa kembali ke wajah kecuali sedang menggambar satu proses.
  Setiap 60 dtk minimal ~40% waktu wajah terlihat (pengguna mau on-cam tetap banyak).
- Judul video / judul bab besar = BR singkat (3–6 dtk): "BAGIAN N" + judul `kw` berwarna kategori + sub-judul + 3 stiker + bass-drop.
- Simulasi aplikasi/HP/tabel saat pemateri masih bicara → TH SPLIT (bukan BR), supaya wajah tetap terlihat.
- Demo algoritma / struktur data / proses langkah-demi-langkah yang panjang (mis. 30–80 dtk insert/hapus data) → TH SPLIT
  dengan papan gelap di panel kanan. Tulis simulasinya di Python (posisi tiap elemen per langkah) lalu bangkitkan JS-nya,
  supaya hasil akhir & hitungan (jumlah bandingin/tukar) PERSIS sesuai naskah. Contoh: templates/beats_example_heap.py.
- Contoh angka/urutan dari naskah dipakai persis; bila naskah saling bertentangan (mis. "2 level" vs "3 level" untuk data
  yang sama), ikuti yang benar secara konsep dan SEBUTKAN ke pengguna.
- Ucapan pemateri yang beda isi dari teks layar naskah (mis. bilang "mengambil" padahal tabel "tambah data") → ikuti naskah
  di layar, sebutkan ke pengguna.
- Daftar poin → kolom kiri (checklist `ck` / kartu `pw kc` bernomor) satu per satu tepat pada katanya; kartu peringatan merah `rc`.
- Penutup = BR, kalimat hasil ditahan ≥ 1.5 dtk setelah suara habis (D = VD + 1.5..2).

## 4. Satu beat, satu fokus
- Elemen beat lama keluar (PEEL) sebelum beat baru masuk di area yang sama.
- Diagram yang tumbuh (node, kotak, leaf) tetap di layar antar-beat dalam satu segmen; jangan slide-show.
- Teks maks 2 baris; satu MARK (stabilo) per layar; istilah teknis selalu bersama padanan sederhana (tag kecil di bawahnya).
- Emoji di naskah → stiker SVG (`st(id, key, …)` / `ic(key)`), BUKAN karakter emoji di teks.

## 5. Tata letak TH (wajib, lihat style.md §4)
- Ukur zona pemateri dulu (`scripts/zones.sh` → `.vox/zones.json`). Semua overlay TH di kolom aman; teks panjang 2 baris.
- Setelah build: `bake/run_audit.sh` → 0 tabrakan selain transisi ≤ 1 dtk.

## 6. Kamera & punch-in
- Framing dasar = footage ASLI (100%, `base=1.0`) — pengguna menolak framing 120%. Jangan seling skala di tiap jump cut.
  Close-up (crop digital ±1.12–1.15) HANYA bila naskah memintanya; zoom cepat hanya di momen yang naskah sebut.
- Pola di beats_blank: `REG=[(detik, skala)]` untuk close-up/wide per bagian → zoom halus 1.1 dtk; "zoom cepat" naskah → `(t, 1.25, .3)`.
- Setelah robekan masuk TH, settle otomatis (scale +0.07 → nilai REG).
- BR: `cam(t, ≤1.06, fx, fy, dur)` ke fokus beat; kembali `cam(t,1,960,540,.8)` sebelum elemen di tepi muncul.

## 7. Gerak per beat (references/motion.md)
Setiap beat di tabel REVIEW.md menulis juga GERAKNYA: entri (DROP/SPIN/GROW/SLAPW), gerak selama tampil (ALIVE, ilustrasi
bergerak, magic move), dan penutup (PEEL/BURST). Beat yang hanya "muncul lalu diam" = slop.

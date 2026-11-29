# SFX

Pustaka seri ada di `assets/sfx/` skill (disalin `init.sh` ke proyek). Kredit: `assets/sfx/CREDITS.md` — sertakan saat publikasi.
SFX sintesis (nada ffmpeg) DITOLAK pengguna ("slop"). Jangan dipakai lagi.

| Momen di naskah | File |
|---|---|
| pelat/teks/kartu masuk ("tick" ringan, kertas) | `paper-spread`, `paper-spread-2` (selang-seling) |
| stabilo/coretan/lingkaran spidol | `felt-pen`, `felt-pen-2` |
| stiker/chip/kartu muncul ("pop") | `pop` |
| node/kotak muncul berurutan, langkah algoritma | `mouse-click`, `mouse-click-2` (selang-seling) |
| sorotan kecil, item daftar, tag | `click-soft` |
| benar/ketemu/positif kecil ("ding") | `ding-kecil` |
| penegasan konsep penting ("ding" serius) | `ding-serius` |
| judul besar / reveal utama | `bass-drop` |
| salah/lambat ("buzz") | `buzz`; nada melambat: `slowdown` |
| benturan ringan | `crash` |
| gerak cepat / fokus pindah ("whoosh") | `whoosh-short` |
| hasil akhir, sesuatu tersambung | `chime` |
| ketik kode | `key-press` |
| transisi robekan | `tear` + `whoosh-short` — OTOMATIS di setiap pergantian segmen |

## Level (wajib)
- SFX tidak boleh lebih keras dari suara talent. `TGT` di voxlib = puncak tiap suara (dBFS) sebelum ducking; lalu
  sidechain-ducking di bawah suara dan limiter -15 dBFS. Hasil teruji: SFX ±16 dB di bawah suara.
- Cek dengan `scripts/loudness.py <proyek>` (median ≤ -12 dB, max ≤ suara-10 dB). Terlalu keras/pelan: `build(..., sfx_targets={'pop': -28})`.
- Jangan beri SFX ke setiap elemen: maks ±1 cue per 0.3 dtk; klik berurutan boleh rapat.
- Musik latar lo-fi WAJIB (preferensi pengguna): `node $S/bgm.mjs <proyek>` (katalog HeyGen) → `add_bgm(...)` di beats.py.
- SFX UI: `typing` (TYPE teks diketik), `notification` (pesan/email masuk), `error` (penolakan/peringatan), `sparkle` (hasil jadi) —
  pustaka HyperFrames (Pixabay Content License). Target loudness: typing -26, notification -25, error -22, sparkle -24 (lihat beats_blank TG).

## Menambah SFX baru
Freesound CDN menolak unduhan langsung (403) dari lingkungan ini; Openverse→Wikimedia isinya kebanyakan pelafalan kata.
Cari dulu di proyek seri lama milik pengguna (folder video sebelumnya: `*/scene*-hf/assets/sfx/`, `*-vox/assets/sfx/`), atau pustaka bawaan HyperFrames
(`~/.claude/skills/media-use/audio/assets/sfx/manifest.json`: whoosh, pop, click, chime, ping, sparkle, riser, impact-bass-*, glitch-*, typing…).

# vox-talkinghead-edit

Skill [Claude Code](https://claude.com/claude-code) untuk mengedit video **talking head 16:9** (bahasa Indonesia) dari naskah + banyak klip
menjadi MP4 1920×1080 bergaya **kolase kertas (Vox Collage)** — lewat [HyperFrames](https://www.npmjs.com/package/hyperframes).

*A Claude Code skill that turns a script + talking-head clips into a finished 16:9 collage-style explainer (Indonesian-first).*

## Yang dikerjakan
- Transkripsi lokal (mlx-whisper), buang diam / take ulang / salah ucap, gabung jadi satu master dengan jump cut di-dissolve.
- Color grade (D-Log/log → Rec.709 dengan LUT, atau footage normal).
- Overlay teks & stiker kolase yang **tidak menutupi pemateri** (diaudit otomatis dengan masker per frame), layout split untuk demo.
- B-roll motion graphic kertas sobek, kartu bab, transisi robekan, label bab, logo opsional.
- Musik lo-fi + SFX yang di-duck di bawah suara, tanpa subtitle.
- Proyek HyperFrames yang setiap asetnya bisa digeser di Studio, lalu render MP4.

Alur lengkapnya ada di [`SKILL.md`](SKILL.md); gaya di [`references/style.md`](references/style.md).

## Kebutuhan
- macOS Apple Silicon (untuk mlx-whisper, terpasang otomatis)
- Python 3.10+, ffmpeg ≥ 7, Node ≥ 22, `npx hyperframes`
- Claude Code

## Pasang
```bash
git clone https://github.com/gbanuu16/vox-talkinghead-edit ~/.claude/skills/vox-talkinghead-edit
cd ~/.claude/skills/vox-talkinghead-edit
bash scripts/setup_sfx.sh      # lengkapi SFX dari pustaka bawaan HyperFrames
```
Untuk footage **DJI D-Log M**: unduh LUT D-Log M → Rec.709 resmi dari situs DJI dan simpan sebagai
`assets/luts/dlogm-pocket3-rec709.cube` (atau beri `--lut <file.cube>` sendiri). LUT tidak disertakan karena lisensinya milik DJI.

Musik lo-fi (`scripts/bgm.mjs`) mengambil dari katalog HeyGen lewat login HyperFrames (`npx hyperframes auth login`);
tanpa itu, pakai file musik bebas royalti milikmu sendiri.

## Pakai
Di Claude Code, ketik `/vox-talkinghead-edit` lalu berikan naskah dan path klip video — atau cukup minta
"edit video ini sesuai naskah" dan skill akan terpanggil otomatis.

Nama channel, logo, dan warna kategori **kosong secara default**; isi hanya untuk proyekmu.

## Lisensi
Kode & dokumen: [Apache-2.0](LICENSE). SFX yang disertakan CC0 — lihat [`assets/sfx/CREDITS.md`](assets/sfx/CREDITS.md).

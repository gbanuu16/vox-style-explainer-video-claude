# SFX Scene 1 (Balanced Tree & B+Tree) — disalin dari seri Hash Table
- `mouse-click*.mp3` — potongan "Computer Mouse Clicks" oleh YOH, CC0 1.0 — https://freesound.org/people/YOH/sounds/195305
- `felt-pen*.mp3` — potongan "fast and slow marker strokes" oleh MBPiM, CC0 1.0 — https://freesound.org/people/MBPiM/sounds/351145
- `paper-spread*.mp3` — potongan "Paper Unfolding Quickly" oleh coolernow123, CC0 1.0 — https://freesound.org/people/coolernow123/sounds/547980
- `pop.mp3`, `ping.mp3`, `whoosh-short.mp3`, `chime.mp3`, `click-soft.mp3`, `key-press.mp3` — pustaka bawaan HyperFrames (Pixabay Content License)
- `buzz.mp3` — `error.mp3` (pustaka HyperFrames) dipotong 0,58–0,96 dtk (dari seri Searching)
- `crash.mp3` — `impact-bass-1.mp3` (pustaka HyperFrames), dipakai pelan sebagai tabrakan ringan
- `bass-drop.mp3` — `impact-bass-2.mp3` (pustaka HyperFrames)
- `slowdown.mp3` — `chime.mp3` diturunkan nadanya & diperlambat (ffmpeg asetrate 0.62 + atempo 0.8) untuk "nada melambat"
- `ding-serius.mp3` — `ping.mp3` diturunkan nadanya (asetrate 0.7)
- `tear.mp3` — audio dari `transisi-robekan.mov` milik pengguna, dipakai untuk suara robekan transisi
- `typing.mp3`, `notification.mp3`, `error.mp3`, `sparkle.mp3` — pustaka bawaan HyperFrames (Pixabay Content License)

## Repo publik
Yang ikut di repo hanya SFX CC0 (`mouse-click*`, `felt-pen*`, `paper-spread*`). Sisanya dibuat oleh
`bash scripts/setup_sfx.sh` dari pustaka bawaan paket npm `hyperframes` (Pixabay Content License, tidak disebar ulang di sini).
`ding-kecil.mp3` = `ping.mp3` dinaikkan nadanya; `tear.mp3` = `paper-spread.mp3` dipercepat + highpass (pengganti — ganti dengan
suara transisimu sendiri bila ada).

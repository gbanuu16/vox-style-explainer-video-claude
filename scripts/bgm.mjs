#!/usr/bin/env node
// Tahap 7 — cari & unduh musik latar lo-fi dari katalog musik HeyGen (akun hyperframes pengguna) ke <proyek>/assets/bgm/.
// Pakai: node bgm.mjs <proyek> ["kueri"] [jumlah=3]
// Default kueri: "calm upbeat study lo-fi, light and unobtrusive, no vocals". Cetak daftar file + durasi; pilih satu
// lalu di beats.py: add_bgm(P, f"{P}/assets/bgm/<id>.wav", D, end_t=<awal end screen>)
// Gagal (belum login / tanpa jaringan)? -> minta pengguna menaruh file lo-fi bebas royalti di assets/bgm/, atau lewati musik.
import { join } from 'node:path';
import { homedir } from 'node:os';
import { mkdirSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const lib = join(homedir(), '.claude/skills/media-use/audio/scripts/lib/heygen.mjs');
if (!existsSync(lib)) { console.error('media-use tidak terpasang: ' + lib); process.exit(2); }
const { searchSounds, heygenAuthHeaders, downloadTo } = await import(lib);
const [, , P, q = 'calm upbeat study lo-fi, light and unobtrusive, no vocals', nArg = '3'] = process.argv;
if (!P) { console.error('pakai: node bgm.mjs <proyek> ["kueri"] [jumlah]'); process.exit(1); }
const dir = join(P, 'assets/bgm'); mkdirSync(dir, { recursive: true });
let res;
try { res = await searchSounds(q, 'music', heygenAuthHeaders(), { limit: +nArg }); }
catch (e) { console.error('pencarian gagal: ' + e.message + '\n-> jalankan `npx hyperframes auth refresh` (atau `auth login`), atau taruh file lo-fi bebas royalti sendiri di assets/bgm/'); process.exit(3); }
for (const r of res) {
  const id = String(r.id ?? r.sound_id ?? Math.random().toString(16).slice(2, 10)).slice(0, 8);
  const raw = join(dir, `${id}.src`), wav = join(dir, `${id}.wav`);
  if (!existsSync(wav)) {
    await downloadTo(r.audio_url, raw);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', raw, '-ar', '48000', '-ac', '2', wav]);
    execFileSync('rm', ['-f', raw]);
  }
  console.log(`${wav}  ${typeof r.duration === 'number' ? r.duration.toFixed(0) + ' dtk' : ''}  ${r.title ?? r.name ?? ''}  ${(r.description ?? '').slice(0, 80)}`);
}

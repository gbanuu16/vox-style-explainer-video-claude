// Rekam kotak (rect) tiap aset terlihat per 0.2 dtk (waktu absolut) untuk komposisi yang di-bake + kamera #th-cam.
// node audit.mjs <chrome> <gsap> <pup> <proj> <out.json> comp:start:dur ...
import { createRequire } from 'module'; const require = createRequire(import.meta.url);
const [,, chrome, gsapPath, pupDir, P, outFile, ...specs] = process.argv;
const puppeteer = require(pupDir), fs = require('fs');
const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] });
const out = { comps: {}, cam: [] };
const fontCss = `@font-face{font-family:'Hira';src:local('HiraginoSans-W6'),local('Hiragino Sans W6'),local('Hiragino Sans');font-weight:600}`;
for (const sp of specs) {
  const [cid, st, du] = sp.split(':'); const S = +st, D = +du;
  const html = fs.readFileSync(`${P}/compositions/${cid}.html`, 'utf8');
  const tpl = html.match(/<template>([\s\S]*)<\/template>/)[1];
  const script = tpl.match(/<script>([\s\S]*?)<\/script>/)[1];
  const body = tpl.replace(/<script>[\s\S]*?<\/script>/, '');
  const page = await browser.newPage(); await page.setViewport({ width: 1920, height: 1080 });
  page.on('pageerror', e => console.error(cid, 'PAGEERR', e.message));
  await page.setContent(`<!doctype html><html><head><style>${fontCss}html,body{margin:0;width:1920px;height:1080px;overflow:hidden;position:relative}</style></head><body><div style="position:absolute;inset:0">${body}</div></body></html>`);
  await page.addScriptTag({ path: gsapPath });
  await page.evaluate(() => document.fonts.ready);
  out.comps[cid] = await page.evaluate((script, cid, S, D) => {
    window.__timelines = {}; new Function(script)(); const TL = window.__timelines[cid];
    const root = document.querySelector(`[data-composition-id="${cid}"]`);
    const assets = [...root.querySelectorAll('[data-start]')].filter(e => e.closest('[data-composition-id]') === root && !e.classList.contains('clip'));
    const win = e => { let ok = true; for (let x = e; x && x !== root; x = x.parentElement) { if (x.hasAttribute('data-start')) { const s = +x.dataset.start, d = +x.dataset.duration; if (!(TLt >= s && TLt < s + d)) ok = false; } } return ok; };
    let TLt = 0; const frames = [];
    const op = el => { let o = 1; for (let e = el; e && e !== root; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; } return o; };
    for (let t = 0; t < D; t += 0.2) {
      TLt = t; TL.seek(t, false); const vis = [];
      for (const a of assets) { if (!win(a)) continue; const o = op(a); if (o < 0.3) continue; const r = a.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
        vis.push([a.id, Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom), a.tagName.toLowerCase() === 'path' ? 1 : 0]); }
      frames.push([+(S + t).toFixed(2), vis]);
    }
    return frames;
  }, script, cid, S, D);
  await page.close(); console.log(cid, out.comps[cid].length);
}
// kamera
const idx = fs.readFileSync(`${P}/index.html`, 'utf8');
const lines = idx.split('\n').filter(l => l.includes('"#th-cam"')).join('\n');
const ROOTD = +((idx.match(/data-composition-id="main"[^>]*data-duration="([0-9.]+)"/) || [0, 600])[1]);
const page = await browser.newPage(); await page.setContent('<div id="th-cam" style="position:absolute;inset:0"></div>'); await page.addScriptTag({ path: gsapPath });
out.cam = await page.evaluate((lines, D) => { const tl = gsap.timeline({ paused: true }); new Function('tl', lines)(tl); const r = [];
  for (let t = 0; t < D + 0.01; t += 0.2) { tl.seek(t, false); r.push([+t.toFixed(2), +gsap.getProperty('#th-cam', 'scale').toFixed(3), +(+gsap.getProperty('#th-cam', 'x')).toFixed(1)]); } return r; }, lines, ROOTD);
fs.writeFileSync(outFile, JSON.stringify(out)); await browser.close();

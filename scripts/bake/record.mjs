// Jalankan komposisi (template) di Chrome headless, rekam semua tween + jendela tampil tiap aset.
// node record.mjs <chrome> <gsap.min.js> <puppeteer-core dir> <comp.html> <compId> <dur> <authoredIds.json> <out.json>
import { createRequire } from 'module';
const [,, chrome, gsapPath, pupDir, compFile, cid, durS, idsFile, outFile] = process.argv;
const require = createRequire(import.meta.url);
const puppeteer = require(pupDir);
const fs = require('fs');
const html = fs.readFileSync(compFile, 'utf8');
const tpl = html.match(/<template>([\s\S]*)<\/template>/)[1];
const script = tpl.match(/<script>([\s\S]*?)<\/script>/)[1];
const body = tpl.replace(/<script>[\s\S]*?<\/script>/, '');
const authored = JSON.parse(fs.readFileSync(idsFile, 'utf8'));
const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
page.on('pageerror', e => console.error('PAGEERR', e.message));
await page.setContent(`<!doctype html><html><head><style>html,body{margin:0;width:1920px;height:1080px;overflow:hidden;position:relative}</style></head><body><div id="host" style="position:absolute;inset:0">${body}</div></body></html>`);
await page.addScriptTag({ path: gsapPath });
const res = await page.evaluate((script, cid, dur, authored) => {
  window.__timelines = {};
  const rec = [], bad = [], tws = [];
  const real = gsap.timeline.bind(gsap);
  const clone = (v, path) => {
    if (v === null || typeof v !== 'object') { if (typeof v === 'function') bad.push(path); return v; }
    if (Array.isArray(v)) return v.map((x, i) => clone(x, path + '[' + i + ']'));
    if (v instanceof Element) { bad.push(path + ':element'); return null; }
    const o = {}; for (const k of Object.keys(v)) o[k] = clone(v[k], path + '.' + k); return o;
  };
  const tg = (t, m) => gsap.utils.toArray(t).filter(e => !['STYLE', 'SCRIPT'].includes(e.tagName)).map(e => { if (!e.id) bad.push(m + ':noid:' + e.tagName + ':' + (e.parentElement && e.parentElement.id) + ':' + e.outerHTML.slice(0,80)); return e.id; });
  gsap.timeline = function (v) {
    const T = real(v);
    for (const m of ['to', 'from', 'fromTo', 'set']) {
      const o = T[m].bind(T);
      T[m] = function (...a) {
        const n = m === 'fromTo' ? 2 : 1;
        const vars = a.slice(1, 1 + n).map((x, i) => clone(x, m + '.v' + i));
        const rel = vars.some(v => v && Object.values(v).some(x => typeof x === 'string' && /^[+-]=/.test(x)));
        if (rel) {   // nilai relatif: satu tween per elemen, nanti diganti nilai absolut hasil playback berurutan
          const els = gsap.utils.toArray(a[0]).filter(e => !['STYLE', 'SCRIPT'].includes(e.tagName));
          for (const el of els) {
            const before = new Set(T.getChildren(false, true, false));
            o(el, ...a.slice(1));
            const tw = T.getChildren(false, true, false).find(c => !before.has(c));
            tws.push(tw); rec.push({ m, ids: [el.id], vars: JSON.parse(JSON.stringify(vars)), pos: a[1 + n], twi: tws.length - 1 });
          }
          return T;
        }
        const ids = tg(a[0], m); if (ids.length) rec.push({ m, ids, vars, pos: a[1 + n] });
        return o(...a);
      };
    }
    for (const m of ['add', 'call', 'addLabel']) { const o = T[m].bind(T); T[m] = (...a) => { bad.push('uses ' + m); return o(...a); }; }
    return T;
  };
  new Function(script)();
  gsap.timeline = real;
  const TL = window.__timelines[cid];
  // asset = elemen ber-id buatan beats (bukan stempel) yang jadi target tween langsung; telusuri dari atas
  const targeted = new Set(rec.flatMap(r => r.ids));
  const root = document.querySelector(`[data-composition-id="${cid}"]`);
  const assets = [];
  const walk = el => { for (const c of el.children) {
    if (['SCRIPT', 'STYLE'].includes(c.tagName)) continue;
    if (c.id && authored.includes(c.id) && targeted.has(c.id) && !c.hasAttribute('data-start')) { assets.push(c); continue; }
    walk(c); } };
  walk(root);
  const vis = el => { let o = 1; for (let e = el; e && e !== root; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; } return o; };
  const win = assets.map(() => [null, null]);
  const step = 1 / 30;
  for (let t = 0; t <= dur + 1e-6; t += step) {
    TL.seek(Math.min(t, dur), false);
    assets.forEach((a, i) => { if (vis(a) > 0.01) { if (win[i][0] === null) win[i][0] = t; win[i][1] = t; } });
  }
  // ganti nilai relatif dengan nilai akhir absolut (start + change) yang tercatat saat playback berurutan
  for (const r of rec) { if (r.twi === undefined) continue; const tw = tws[r.twi]; const v = r.vars[r.vars.length - 1];
    for (const k of Object.keys(v)) { if (typeof v[k] !== 'string' || !/^[+-]=/.test(v[k])) continue;
      let done = false;
      const scan = pt => { for (; pt && !done; pt = pt._next) { if (pt.p === k && typeof pt.s === 'number') { v[k] = +(pt.s + pt.c).toFixed(3); done = true; } else if (pt.d && pt.d._pt) scan(pt.d._pt); } };
      scan(tw && tw._pt);
      if (!done) bad.push('relatif tak terbaca ' + k + ' ' + r.ids[0]); }
    delete r.twi; }
  return { rec, bad: [...new Set(bad)], assets: assets.map((a, i) => ({ id: a.id, tag: a.tagName.toLowerCase(), win: win[i] })), tlDur: TL.duration() };
}, script, cid, +durS, authored);
fs.writeFileSync(outFile, JSON.stringify(res));
console.log(cid, 'tweens', res.rec.length, 'assets', res.assets.length, 'bad', res.bad.slice(0, 8).join(' | '));
await browser.close();

// The graphics modes at the same two moments: the live page, then the test page as Standard, Max, iPad mini and iPhone. Saves pictures; prints ms a frame, frames a second (60 at most here) and graphics memory.
// node tools/modes.mjs <out dir> [mode,mode]   Waits for a free card and an empty chair by itself (card.mjs). The iPad and iPhone are only their settings and screen size on this PC.
import { chromium } from './card.mjs'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const ROOT = path.resolve(import.meta.dirname, '..'), OUT = path.resolve(process.argv[2] || 'shots'); fs.mkdirSync(OUT, { recursive: true });
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.wasm': 'application/wasm', '.css': 'text/css' };
const LOOKFILE = process.env.LOOKFILE; const srv = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html'; const f = path.join(ROOT, p); if (!f.startsWith(ROOT)) { r.writeHead(403); r.end(); return }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return } r.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); r.end(LOOKFILE && lookMode && p.endsWith('/jss-look.js') ? fs.readFileSync(LOOKFILE) : LOOKFILE && lookMode && p.endsWith('/next/index.html') ? String(d).replace('bloom:[0,0,1]', 'bloom:[.25,.5,.8]') : d) }) });
/* LOOKFILE=<path to a newer studio look engine> adds one more run, "newlook": Max with that file and some glow on, to prove it draws */
let lookMode = false;
await new Promise(r => srv.listen(0, '127.0.0.1', r));
const br = await chromium.launch({ channel: 'msedge', headless: true, args: ['--mute-audio', '--use-angle=d3d11', '--ignore-gpu-blocklist', '--disable-renderer-backgrounding', '--disable-background-timer-throttling'] }), errs = [];
/* 60 frames a second at most while a game plays itself in here: uncapped, the card passes 85 C (Jacob's rule) */
const CAP60 = () => { const raf = window.requestAnimationFrame.bind(window); let q = new Map(), on = false, last = 0, id = 0;
  const pump = t => { if (t - last < 15.5) return raf(pump); last = t; on = false; const l = q; q = new Map(); for (const f of l.values()) { try { f(t) } catch (e) { setTimeout(() => { throw e }) } } };
  window.requestAnimationFrame = f => { q.set(++id, f); if (!on) { on = true; raf(pump) } return id }; window.cancelAnimationFrame = i => q.delete(i) };
const mid = l => { const s = [...l].sort((a, b) => a - b); return +s[s.length >> 1].toFixed(2) };
const SHOTS = [['free', { mode: 'free', spot: 0 }, 3], ['derby', { mode: 'derby' }, 6]];   /* name, session, seconds in */
const V = { live: ['index.html', 1920, 1080, 1], standard: ['next/index.html?gfx=standard', 1920, 1080, 1], max: ['next/index.html?gfx=max', 1920, 1080, 1], ipad: ['next/index.html?gfx=ios', 1133, 744, 2], iphone: ['next/index.html?gfx=ios&dev=phone', 852, 393, 3], ...(LOOKFILE ? { newlook: ['next/index.html?gfx=max', 1920, 1080, 1] } : {}) };
const ONLY = (process.argv[3] || Object.keys(V).join()).split(','), EXTRA = process.env.EXTRA || '';
/* every byte the page asks the card to keep: pictures, drawing surfaces and shapes. Sizes by format, a third more for smaller copies */
const COUNT = () => { const P = WebGL2RenderingContext.prototype, M = window.__mem = { tex: 0, rb: 0, buf: 0, big: [] }, size = new WeakMap(), bpp = f => ({ 0x8058: 4, 0x8C43: 4, 0x8051: 4, 0x8C41: 4, 0x881A: 8, 0x8814: 16, 0x822D: 2, 0x822F: 4, 0x8229: 1, 0x822B: 2, 0x81A5: 2, 0x81A6: 4, 0x8CAC: 4, 0x88F0: 4, 0x8C3A: 4, 0x8C3D: 4 }[f] || 4);
  const bind = {}, W = (n, f) => { const o = P[n]; P[n] = function (...a) { const r = o.apply(this, a); try { f.call(this, a) } catch (e) {} return r } }, put = (o, k, b) => { if (!o) return; M[k] += b - (size.get(o) || 0); size.set(o, b) }, tq = t => t === 0x0DE1 ? 0x8069 : t === 0x8513 || (t >= 0x8515 && t <= 0x851A) ? 0x8514 : t === 0x806F ? 0x806A : 0x8C1D;
  W('texStorage2D', function ([t, l, f, w, h]) { let b = 0; for (let i = 0; i < l; i++) b += Math.max(1, w >> i) * Math.max(1, h >> i) * bpp(f); put(this.getParameter(tq(t)), 'tex', b * (t === 0x8513 ? 6 : 1)) });
  W('texStorage3D', function ([t, l, f, w, h, d]) { let b = 0; for (let i = 0; i < l; i++) b += Math.max(1, w >> i) * Math.max(1, h >> i) * d * bpp(f); put(this.getParameter(tq(t)), 'tex', b) });
  W('texImage2D', function (a) { const s = a[a.length - 1], w = a.length > 6 ? a[3] : s.width || s.videoWidth, h = a.length > 6 ? a[4] : s.height; if (a[1] === 0) put(this.getParameter(tq(a[0])), 'tex', w * h * bpp(a[2]) * 4 / 3) });
  W('renderbufferStorage', function ([t, f, w, h]) { put(this.getParameter(0x8CA7), 'rb', w * h * bpp(f)) }); W('renderbufferStorageMultisample', function ([t, s, f, w, h]) { put(this.getParameter(0x8CA7), 'rb', w * h * bpp(f) * Math.max(1, s)) });
  W('bufferData', function ([t, d]) { const b = this.getParameter(t === 0x8893 ? 0x8895 : t === 0x8A11 ? 0x8A28 : 0x8894); if (t === 0x8892 || t === 0x8893) put(b, 'buf', typeof d === 'number' ? d : d.byteLength) });
  for (const [n, k] of [['deleteTexture', 'tex'], ['deleteRenderbuffer', 'rb'], ['deleteBuffer', 'buf']]) W(n, ([o]) => { if (o && size.has(o)) { M[k] -= size.get(o); size.delete(o) } }) };
let bad = 0;
try {
  for (const mode of ONLY) { const [url, vw, vh, dsf] = V[mode]; lookMode = mode === 'newlook';
    const pg = await br.newPage({ viewport: { width: vw, height: vh }, deviceScaleFactor: dsf });
    pg.on('pageerror', e => errs.push(mode + ' ' + e.message)); pg.on('console', m => /error|warning/.test(m.type()) && !/404/.test(m.text()) && errs.push(mode + ' ' + m.text().slice(0, 400)));
    await pg.addInitScript(() => { let s = 12345; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296 } });
  await pg.addInitScript(CAP60); await pg.addInitScript(COUNT);
    await pg.goto(`http://127.0.0.1:${srv.address().port}/${url}${EXTRA && url.includes('?') ? '&' + EXTRA : ''}`);
    await pg.waitForFunction(() => window.__czj && __czj.SES, null, { timeout: 45000 }); await pg.waitForTimeout(1500);
    for (const [name, o, secs] of SHOTS) {
      await pg.evaluate(async o => { window.__czHold = 0; await __czj.startSession(o) }, o);
      await pg.waitForFunction(m => __czj.SES && __czj.SES.o.mode === m && __czj.SES.player, o.mode, { timeout: 60000 });
      await pg.evaluate(() => { document.querySelectorAll('#sTitle,#czLoad').forEach(e => e.classList.add('hide')) });
      await pg.waitForTimeout(secs * 1000);
      await pg.screenshot({ path: `${OUT}/${name}_${mode}_live.jpg`, type: 'jpeg', quality: 92 });   /* the game's own frame: the hangar and menus are only in this one */
      const got = await pg.evaluate(async () => { window.__czHold = 1; await new Promise(r => setTimeout(r, 80));
        const R = __czj.renderer, g = R.getContext(), px = new Uint8Array(4), one = () => { __czj.draw(); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px) }, T = [];
        { const t = performance.now(); let k = 0; while (performance.now() - t < 1200) { one(); if (++k % 20 === 0) await new Promise(r => setTimeout(r, 0)) } }   /* an idle card runs at a low clock: wake it first, then measure without long gaps */
        for (let n = 0; n < 7; n++) { const a = performance.now(); for (let i = 0; i < 15; i++) one(); T.push((performance.now() - a) / 15); await new Promise(r => setTimeout(r, 5)) }
        const w = g.drawingBufferWidth, h = g.drawingBufferHeight; __czj.draw(); let s = 0; for (let y = 1; y < 12; y++) for (let x = 1; x < 20; x++) { g.readPixels(w * x / 20 | 0, h * y / 12 | 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); s += px[0] + px[1] + px[2] }
        const D = window.JSS_DEV || {}, X = window.JSSGFX || {}, mb = v => Math.round(v / 1048576); return { T, w, h, mode: X.mode, best: X.best, why: X.why, check: X.check && !window.__chk ? (window.__chk = X.check()) : 0, dev: D.id, mem: { pictures: mb(__mem.tex), surfaces: mb(__mem.rb), shapes: mb(__mem.buf) }, lum: +(s / 209 / 3).toFixed(1), look: !!__czj.LOOK, gpu: (() => { const e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : '' })() } });
      await pg.evaluate(() => new Promise(r => requestAnimationFrame(() => { __czj.draw(); requestAnimationFrame(r) }))); await pg.screenshot({ path: `${OUT}/${name}_${mode}.jpg`, type: 'jpeg', quality: 92 });
      if (got.lum < 6) { bad = 1; console.log('PICTURE IS BLACK', name, mode) }
      const fps = await pg.evaluate(async () => { window.__czHold = 0; const t = performance.now(); let n = 0; while (performance.now() - t < 2000) { await new Promise(r => requestAnimationFrame(r)); n++ } return +(n / 2).toFixed(0) });
      if (mode !== 'live' && got.mode !== (mode[0] === 'i' ? 'ios' : lookMode ? 'max' : mode)) { bad = 1; console.log('WRONG MODE', got.mode) }
      console.log(JSON.stringify({ mode, name, dev: got.dev, best: got.best, check: got.check, drawn: got.w + 'x' + got.h, gpu: got.gpu.slice(0, 40), look: got.look, brightness: got.lum, ms: mid(got.T), fps, mem: got.mem })) }
    await pg.close(); await new Promise(r => setTimeout(r, 2000)) }
} catch (e) { bad = 1; console.log('FAILED', e.message.slice(0, 600)) }
finally { console.log('messages', JSON.stringify([...new Set(errs)].slice(0, 8))); await br.close(); srv.close() }
process.exit(bad);

// Checks which graphics mode lib/jss-gfx.js picks, with made-up devices, cards and frame times. Opens nothing.  node tools/gfx-pick.mjs
import fs from 'node:fs'; import vm from 'node:vm'; import path from 'node:path';
const src = fs.readFileSync(path.resolve(import.meta.dirname, '../lib/jss-gfx.js'), 'utf8'); let bad = 0;
const UA = { win: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', mac: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)', iph: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0)', and: 'Mozilla/5.0 (Linux; Android 15)' };
function make({ ua = 'win', touch = 0, w = 1920, h = 1080, coarse = false, card = '', url = '', store = {} }) {
  const m = new Map(Object.entries(store)), win = {};
  const gl = { getExtension: n => n === 'WEBGL_debug_renderer_info' ? { UNMASKED_RENDERER_WEBGL: 1 } : { loseContext() {} }, getParameter: () => card };   /* no shader work here, so the speed check answers 999: too slow */
  const c = { window: win, location: { search: url, pathname: '/crumple-zone/', href: 'https://x/' + url }, navigator: { userAgent: UA[ua], maxTouchPoints: touch }, screen: { width: w, height: h }, URLSearchParams, URL, performance, console, JSON, Math, String,
    localStorage: { getItem: k => m.has(k) ? m.get(k) : null, setItem: (k, v) => m.set(k, v), removeItem: k => m.delete(k) }, matchMedia: q => ({ matches: /any-pointer/.test(q) ? !coarse : coarse }),
    document: { currentScript: { dataset: { game: 'crumple-zone' } }, createElement: () => ({ getContext: () => card === null ? null : gl }), addEventListener() {}, hidden: false } };
  vm.runInNewContext(src, c); return win.JSSGFX }
const is = (name, got, want) => { const ok = JSON.stringify(got) === JSON.stringify(want); if (!ok) bad++; console.log((ok ? 'ok   ' : 'WRONG ') + name + (ok ? '' : `: ${JSON.stringify(got)}, expected ${JSON.stringify(want)}`)) };
const RTX = 'ANGLE (NVIDIA, NVIDIA GeForce RTX 4060 Laptop GPU (0x000028E0) Direct3D11 vs_5_0 ps_5_0, D3D11)', UHD = 'ANGLE (Intel, Intel(R) UHD Graphics (0x0000A788) Direct3D11)', K = 'jss.gfx.crumple-zone';
const mode = o => make(o).mode;
is('RTX laptop', mode({ card: RTX }), 'max'); is('RTX laptop with a touchscreen', mode({ card: RTX, touch: 10, coarse: true }), 'max');
is('same laptop drawing on Intel', mode({ card: UHD }), 'standard'); is('no graphics', mode({ card: null }), 'standard');
is('Firefox hides the name, check too slow', mode({ card: 'NVIDIA GeForce GTX 980, or similar' }), 'standard');
is('Firefox, fast in an earlier check', mode({ card: 'NVIDIA GeForce GTX 980, or similar', store: { 'jss.gfx.speed': JSON.stringify({ card: 'NVIDIA GeForce GTX 980, or similar', v: '0.1.0', ms: 1 }) } }), 'max');
is('iPhone', [mode({ ua: 'iph', touch: 5, w: 393, h: 852, coarse: true }), make({ ua: 'iph', touch: 5, w: 393, h: 852, coarse: true }).phone], ['ios', true]);
is('iPad says it is a Mac', [mode({ ua: 'mac', touch: 5, w: 744, h: 1133, coarse: true }), make({ ua: 'mac', touch: 5, w: 744, h: 1133 }).phone], ['ios', false]);
is('Mac, no touch', mode({ ua: 'mac', card: 'Apple GPU' }), 'standard'); is('Android phone', make({ ua: 'and', touch: 5, w: 400, h: 860, coarse: true }).text(), 'Auto (Mobile)');
is('menu choice wins on a PC', mode({ card: RTX, store: { [K]: 'standard' } }), 'standard'); is('link wins over the menu', mode({ card: UHD, url: '?gfx=max', store: { [K]: 'standard' } }), 'max');
is('a stored Max is ignored on an iPhone', mode({ ua: 'iph', touch: 5, w: 393, h: 852, store: { [K]: 'max' } }), 'ios'); is('nonsense in the link', mode({ card: RTX, url: '?gfx=ultra' }), 'max');
{ const g = make({ card: RTX }), L = []; for (let i = 0; i < 4; i++) L.push(g.text() + (g.pending() ? '*' : '')) , g.next(); is('menu steps, * = restart needed', L, ['Auto (Max)', 'Standard*', 'Max', 'Auto (Max)']); const d = make({ card: RTX }); d.demote('Fast'); is('demote', [d.mode, d.text()], ['standard', 'Auto (Standard)']) }
const play = (g, secs, dt) => { for (let t = 0; t < secs; t += dt(g)) g.frame(dt(g)) };
{ const g = make({ card: UHD }); play(g, 60, () => 1 / 60); is('Standard at 60 fps stays sharp', g.scale, 1) }
{ const g = make({ card: UHD }); play(g, 60, g => .024 * g.scale); is('Standard, card too slow, lowers to 0.7', g.scale, .7); play(g, 90, () => 1 / 60); is('and comes back when it is quick again', g.scale, 1) }
{ const g = make({ card: UHD }); play(g, 60, () => 1 / 30); is('Standard on a 30 fps screen gives the sharpness back', g.scale, 1) }
{ const g = make({ card: RTX }), told = []; g.onSlow = f => told.push(f); play(g, 60, () => 1 / 30); is('Max at 30 fps: told once, not lowered', [told, g.scale], [[30], 1]) }
{ const g = make({ card: RTX }), told = []; g.onSlow = f => told.push(f); play(g, 60, () => 1 / 90); is('Max at 90 fps: silent', told, []) }
{ let n = 0; const g = make({ card: UHD }); for (let i = 0; i < 6000; i++) g.frame(i % 40 ? 1 / 60 : .2); is('stalls alone never lower Standard', g.scale, 1) }
console.log(bad ? bad + ' WRONG' : 'all right'); process.exit(bad ? 1 : 0);

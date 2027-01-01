/* Jakey Snakey Studios: the Chromebook graphics setting. One small file that any game can copy.
   Load it as a plain script in <head>, before the game:  <script src="lib/jss-lite.js" data-game="crumple-zone"></script>
   It sets window.JSSLITE. It only decides and measures; the game does the drawing:
     on         true while this page runs in the Chromebook setting. Fixed until the page is opened again
     device     true on a Chromebook (Chrome there, or an Android app's page there)
     why        how it was picked: 'link', 'menu', 'Chromebook' or ''
   Picking order: ?gfx=chromebook or any other ?gfx=, then the player's menu choice, then the device.
   Menu:    JSSLITE.choose(true|false) keeps the choice, JSSLITE.wanted() is that choice, JSSLITE.pending() when the page must be opened again, JSSLITE.restart().
   Sharpness: JSSLITE.dpr(width, height) is the pixel ratio to draw at. JSSLITE.frame(seconds since the last frame) once per drawn frame;
              JSSLITE.onScale() is called when dpr() has changed, so the game can resize. It starts at 720 lines and steps down when the game stays under 40 frames a second.
   Renderer:  JSSLITE.wake() just before it is made (a browser can refuse the first 3D picture area of a page; this uses that one up).
              JSSLITE.tune(renderer) right after it is made: plain texture filtering, and no waiting for shader error texts.
   What the game itself should leave out when on: shadow maps, after-effects, mirrors, clear coats, lights that are off, half of the smoke and sparks, far scenery.
   What it must keep: cars, tracks, controls, rules, and anything the physics reads. */
(function () {
  'use strict';
  var q = new URLSearchParams(location.search), me = document.currentScript, ua = navigator.userAgent;
  var KEY = 'jss.lite.' + (me && me.dataset.game || location.pathname.split('/').filter(Boolean)[0] || 'home');
  var get = function () { try { return localStorage.getItem(KEY) } catch (e) { return null } }, put = function (v) { try { localStorage.setItem(KEY, v) } catch (e) {} };
  var mq = function (s) { return matchMedia(s).matches };
  /* Chrome on a Chromebook says CrOS. An Android app there says Android, but has a mouse or trackpad and a laptop's wide screen; a phone or tablet doesn't */
  var device = /\bCrOS\b|Chromebook/i.test(ua) || (/Android/.test(ua) && mq('(any-pointer:fine)') && mq('(any-hover:hover)') && Math.min(screen.width, screen.height) >= 600 && screen.width / screen.height > 1.5);
  var url = (q.get('gfx') || '').toLowerCase(), saved = get(), choice = saved === 'on' ? true : saved === 'off' ? false : device;
  var L = window.JSSLITE = { version: '0.1.0', device: device, on: url ? url === 'chromebook' : choice, why: url ? 'link' : saved ? 'menu' : device ? 'Chromebook' : '', onScale: null, scale: 1, fps: 0 };
  L.wanted = function () { return choice };
  L.choose = function (v) { choice = !!v; put(choice ? 'on' : 'off') };
  L.pending = function () { return choice !== L.on };
  L.restart = function () { var u = new URL(location.href); u.searchParams.delete('gfx'); if (u.href === location.href) location.reload(); else location.replace(u.href) };

  /* ---------- sharpness ---------- */
  var LINES = 720, STEPS = [1, .85, .72, .6], step = 0, sum = 0, n = 0, slow = 0, skip = 2, before = 0, stay = 0;
  L.dpr = function (w, h) { return Math.min(window.devicePixelRatio || 1, LINES / Math.max(1, Math.min(w, h))) * STEPS[step] };
  function to(k) { step = k; L.scale = STEPS[k]; slow = 0; skip = 1; if (L.onScale) L.onScale() }
  L.settle = function () { sum = n = 0; skip = 2 };   /* after loading, so stalls there don't count */
  document.addEventListener('visibilitychange', L.settle);
  L.frame = function (dt) {
    if (!L.on || document.hidden || !(dt > 0) || dt >= .25) return;
    sum += dt; n++; if (sum < 3) return;
    var f = L.fps = n / sum; sum = n = 0; if (skip > 0) { skip--; return } if (stay > 0) { stay--; return }
    /* a step down that gains under 5% means the processor is the slow part: give the sharpness back and ask again after half a minute */
    if (before) { var was = before; before = 0; if (f < was * 1.05) { stay = 10; to(step - 1); return } }
    if (f < 40) { if (++slow >= 2 && step < STEPS.length - 1) { before = f; to(step + 1) } } else slow = 0;
  };
  L.wake = function () { try { var x = document.createElement('canvas').getContext('webgl2').getExtension('WEBGL_lose_context'); if (x) x.loseContext() } catch (e) {} };
  L.tune = function (r) { if (!L.on) return; r.capabilities.getMaxAnisotropy = function () { return 2 }; r.debug.checkShaderErrors = false };
})();

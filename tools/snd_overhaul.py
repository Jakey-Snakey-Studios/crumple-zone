# Crumple Zone sound overhaul (0.11.0): recorded engines per car class with on-load and off-load loops across the rev range,
# real gear-change sounds, and crash layers graded by impact weight, all cut from Jacob's Game Assets library (Sonniss GDC
# bundle packs, royalty-free). Also renders audition clips (rpm sweeps per engine source) for audition.html.
#   uv run --with numpy --with scipy python tools/snd_overhaul.py "<Game Assets/Audio>"
# Writes assets/snd/e_<class>.wav (engine loops, 16-bit mono 32 kHz: loops must be gapless, mp3 adds padding),
# assets/snd/x_*.mp3 (one-shots), audition/snd/*.mp3 and prints the index (ENG2, XS) to paste into index.html.
import sys, os, json, subprocess, wave, numpy as np
from scipy.signal import butter, sosfiltfilt
FF = 'ffmpeg'
LIB = sys.argv[1]; ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'assets', 'snd'); AUD = os.path.join(ROOT, 'audition', 'snd')
os.makedirs(AUD, exist_ok=True)
SR = 32000
def load(p, sr=SR, t0=0, dur=None):
    a = [FF, '-v', 'error', '-ss', str(t0)] + (['-t', str(dur)] if dur else []) + ['-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).astype(float)
def L(rel, **k): return load(os.path.join(LIB, rel), **k)
def filt(x, f, kind, o=2): return sosfiltfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def track(x, lo, hi, hop=.01, win=.08):
    H, W = int(hop * SR), int(win * SR); t, f, c = [], [], []
    for i in range(0, len(x) - W, H):
        s = x[i:i + W] - x[i:i + W].mean(); n = len(s); F = np.fft.rfft(s, 2 * n); ac = np.fft.irfft(F * np.conj(F))[:n]
        a, b = int(SR / hi), min(n - 2, int(SR / lo) + 1); k = a + int(np.argmax(ac[a:b]))
        if 0 < k < n - 1:
            y0, y1, y2 = ac[k - 1], ac[k], ac[k + 1]; dd = .5 * (y0 - y2) / (y0 - 2 * y1 + y2 + 1e-12)
            if abs(dd) < 1: k = k + dd
        t.append((i + W / 2) / SR); f.append(SR / k); c.append(ac[int(round(k))] / (ac[0] + 1e-12))
    return np.array(t), np.array(f), np.array(c)
def runrms(x, d):
    K = int(d * SR); cs = np.concatenate([[0], np.cumsum(x ** 2)]); r = np.sqrt(np.maximum(0, (cs[K:] - cs[:-K]) / K))
    return np.pad(r, (K // 2, len(x) - len(r) - K // 2), mode='edge')
def pick_loop(x, F0, d, sign):
    """the d-second window nearest pitch F0 that is steady and clear, on a rising (sign +1, on-load) or falling (sign -1,
    off-load) stretch of the recording. Returns the segment and a score."""
    t, f, c = track(x, F0 * .72, F0 * 1.38); H = .01; W = int(d / H); rms = runrms(x, d); top = np.percentile(rms, 98)
    fs = np.convolve(np.pad(f, 15, mode='edge'), np.ones(31) / 31, 'valid'); S = 35  # slope over +-.35 s
    sl = np.zeros_like(fs); sl[S:-S] = (fs[2 * S:] - fs[:-2 * S]) / fs[S:-S] / (2 * S * H)
    best_s, best_i = 1e9, -1
    for i in range(S, len(f) - W - S, 4):
        seg = f[i:i + W]; tt = np.arange(W); p = np.polyfit(tt, seg, 1); jit = np.std(seg - np.polyval(p, tt)) / np.mean(seg)
        cl = np.mean(c[i:i + W]); lv = rms[min(len(rms) - 1, int(t[i + W // 2] * SR))] / top; m = np.mean(sl[i:i + W])
        if lv < (.3 if sign > 0 else .06): continue
        if sign > 0 and m < .08: continue
        if sign < 0 and (m > -.05 or lv > .75): continue
        s = abs(np.log(np.median(seg) / F0)) * 4 + jit * 40 + (1 - cl) * 1.5 - (lv * .6 if sign > 0 else 0)
        if s < best_s: best_s, best_i = s, i
    if best_i < 0: return None, 9
    a = int((t[best_i] - .04) * SR); return x[max(0, a):max(0, a) + int(d * SR)], best_s
def flatten(x, lo, hi):
    t, f, _ = track(x, lo, hi); f = np.convolve(np.pad(f, 3, mode='edge'), np.ones(7) / 7, 'valid'); F = float(np.median(f))
    fs = np.interp(np.arange(len(x)) / SR, t, f); pos, out = 0.0, []
    while pos < len(x) - 2:
        i = int(pos); fr = pos - i; out.append(x[i] * (1 - fr) + x[i + 1] * fr); pos += F / fs[i]
    return np.array(out), F
def loopify(y, F, xf=.05):
    per = SR / F; n = int(len(y) - xf * SR); n = int(round(int(n / per) * per)); X = int(xf * SR)
    body = y[:n].copy(); tail = y[n:n + X]; w = np.linspace(0, np.pi / 2, X); body[:X] = body[:X] * np.sin(w) + tail * np.cos(w); return body
def lev(y, r=.3): y = y - y.mean(); return np.clip(y * r / (np.sqrt(np.mean(y ** 2)) + 1e-9), -.98, .98)
def peakn(y, p=.9): y = y - y.mean(); return y * p / (np.max(np.abs(y)) + 1e-9)
def wav(path, y):
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -.98, .98) * 32767).astype(np.int16).tobytes()); w.close()
def mp3(path, y, br='80k'):
    subprocess.run([FF, '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', br, path], input=(np.clip(y, -.98, .98) * 32767).astype(np.int16).tobytes(), check=True)
def fade(y, a=.003, b=.08):
    y = y.copy(); A, B = max(1, int(a * SR)), max(1, int(b * SR)); y[:A] *= np.linspace(0, 1, A); y[-B:] *= np.linspace(1, 0, B) ** 2; return y
def env(x, w=.01): k = max(1, int(w * SR)); return np.convolve(np.abs(x), np.ones(k) / k, 'same')
def onsets(x, n, minsep=.35, w=.01):
    """the n strongest attacks: points where the 10 ms envelope jumps the most over the 30 ms before it"""
    e = env(x, w); k = int(.03 * SR); jump = np.zeros_like(e); jump[k:] = e[k:] - e[:-k]
    cand = np.argsort(jump)[::-1]; out = []
    for i in cand:
        if jump[i] <= 0 or len(out) >= n: break
        if all(abs(i - j) > minsep * SR for j in out): out.append(int(i))
    # step back to the start of the attack
    return sorted(max(0, i - int(.012 * SR)) for i in out)
def cut(x, i, d, pre=.005, a=.002, b=.12): s = max(0, i - int(pre * SR)); return fade(x[s:s + int(d * SR)], a, b)
def mix(*parts):
    n = max(len(p) + int(o * SR) for p, o, g in parts); y = np.zeros(n)
    for p, o, g in parts: s = int(o * SR); y[s:s + len(p)] += p * g
    return y

RV = 'Racing and Vehicles/'; ID = 'Impacts and Destruction/'
PP = RV + 'Pole Position - '
# engine classes: source file, cylinders (to label loops by rpm: firing note = rpm * cyl / 120), optional crop (start, length s)
ENG = {
    'i4':  [('Audi Q2', RV + 'Dramatic Cat - Audi Q2/VEHCar_Audi Q2 ONBOARD Driving Sequence With Revs Up And Down EXHAUST RIGHT_DRCA_AUQ2_MKH8040.wav', 3, None),
            ('Renault R4', RV + 'Justsoundeffects - Renault R4/VEHCar_Renault R4 GTL Drive Various Speed Gear Down Exterior_JSE_RR4_Engine Compartment Mic_Mono.wav', 4, None)],
    'i4t': [('Citroen DS3 WRC', PP + 'Citroen DS3 WRC 2012/Citroen DS3 WRC - t3 - ONBRD - RAMPS - Drive Stop - EXHAUST - MKH8040.wav', 4, (0, 300)),
            ('Peugeot 205 T16', PP + 'Peugeot 205 T 16 GrB Evo 2 P200 1985/Peugeot 205 - t2 - ONBRD - RAMPS - Start Drive Off - ENGINE - Center - MKH8020.wav', 4, (0, 300))],
    'i6':  [('Audi Quattro', PP + 'Audi Ur-Quattro 1983/Audi Quattro - t4 - ONBRD - GEARSHIFTS - Drive - ENGINE - Center - MKH8020.wav', 5, None),
            ('Audi Quattro Steady', PP + 'Audi Ur-Quattro 1983/Audi Quattro - t6 - ONBRD - STEADY RPMS - Start Drive - INTERIOR - Front - DPA4061.wav', 5, None)],
    'v8':  [('Corvette Z06', 'To Sort/sd-eng-corvette-z06.opus', 8, None),
            ('1967 Corvette', RV + 'Bryan Gold - 1967 Corvette Convertible Work-Up/VEHCar_1967 Corvette OnBoard-Group F  Intake MIC, Start Hot Lap 03_GoldSND_M1C 101419_aaOVP3tvPKSk.wav', 8, (0, 240))],
    'v8x': [('Ferrari 458', PP + 'Ferrari 458 2013/Ferrari 458 Straight Pipes - t5 - ONBRD - RAMPS - Drive Stop Off - EXHAUST - Left - DPA4062.wav', 8, None),
            ('McLaren 720S', PP + 'McLaren 720S Spider SSG 2019/McLaren 720S - t5 - ONBRD - RAMPS - Drive - EXHAUST - Left - BETA58.wav', 8, (0, 300))],
    'v10': [('Porsche Carrera GT', PP + 'Porsche Carrera GT 2005/Porsche, Carrera, GT, t9, Onbrd, Fast, Drive, Various, Engine, VP88.wav', 10, None)],
}
# the source that goes in the game per class (Jacob's audition picks, Dec 20 2026); the others are audition only
PICK = {'i4': 1, 'i4t': 1, 'v8x': 1}
ON_RPM, OFF_RPM = [1100, 2300, 3800, 5600, 7400], [1300, 3000, 5200]
def build_engine(rel, cyl, crop):
    x = filt(L(rel, **({'t0': crop[0], 'dur': crop[1]} if crop else {})), 30, 'highpass'); idx = {'on': [], 'off': []}; parts = []; pos = 0; info = []
    for band, rpms, sign, d in [('on', ON_RPM, 1, .55), ('off', OFF_RPM, -1, .6)]:
        for rpm in rpms:
            F0 = rpm * cyl / 120; seg, sc = pick_loop(x, F0, d, sign)
            if seg is None or sc > 3: info.append('%s%d:-' % (band, rpm)); continue
            y, F = flatten(seg, F0 * .72, F0 * 1.38); lab = int(round(F * 120 / cyl))
            if idx[band] and lab < idx[band][-1][2] * 1.2: info.append('%s%d:dup' % (band, rpm)); continue
            y = lev(loopify(y, F)); idx[band].append([pos, len(y), lab]); parts.append(y); pos += len(y); info.append('%s%d:%d(%.1f)' % (band, rpm, lab, sc))
    return np.concatenate(parts) if parts else None, idx, info
def render_sweep(buf, idx, top, dur=7.0):
    """audition clip: rev from idle to near the top on load, then lift and coast back down, crossfading the loops like the game"""
    n = int(dur * SR); tt = np.arange(n) / SR; up = tt < dur * .55
    rpm = np.where(up, 1000 + (top - 1000) * np.clip(tt / (dur * .55), 0, 1) ** 1.3, top - (top - 1000) * np.clip((tt - dur * .55) / (dur * .45), 0, 1) ** .8)
    load = np.where(up, 1.0, 0.0); load = np.convolve(np.pad(load, 800, mode='edge'), np.ones(1601) / 1601, 'valid')
    out = np.zeros(n)
    for band, w in [('on', load), ('off', 1 - load)]:
        L_ = idx[band] or idx['on']; labs = np.array([l[2] for l in L_]); lr = np.log(np.clip(rpm, labs[0], labs[-1]))
        for j, (st, ln, lab) in enumerate(L_):
            loop = buf[st:st + ln]
            if len(L_) == 1: g = np.ones(n)
            else:
                g = np.zeros(n); ll = np.log(labs)
                if j > 0: m = (lr >= ll[j - 1]) & (lr <= ll[j]); g[m] = np.sin((lr[m] - ll[j - 1]) / (ll[j] - ll[j - 1]) * np.pi / 2)
                if j < len(L_) - 1: m = (lr >= ll[j]) & (lr <= ll[j + 1]); g[m] = np.cos((lr[m] - ll[j]) / (ll[j + 1] - ll[j]) * np.pi / 2)
                if j == 0: g[lr <= ll[0]] = 1
                if j == len(L_) - 1: g[lr >= ll[-1]] = 1
            ph = np.cumsum(rpm / lab) % ln; i0 = ph.astype(int); fr = ph - i0; s = loop[i0] * (1 - fr) + loop[(i0 + 1) % ln] * fr
            out += s * g * w * (1 if band == 'on' else .55)
    return fade(lev(out, .25), .05, .3)
ENG2 = {}; REPORT = []
for cls, srcs in ENG.items():
    if ONLY and cls not in ONLY: continue
    for k, (name, rel, cyl, crop) in enumerate(srcs):
        buf, idx, info = build_engine(rel, cyl, crop); REPORT.append('%s %s: %s' % (cls, name, ' '.join(info))); print(REPORT[-1], file=sys.stderr, flush=True)
        if buf is None: continue
        top = {'i4': 6000, 'i4t': 7200, 'i6': 6500, 'v8': 6000, 'v8x': 8000, 'v10': 8000}[cls]
        mp3(os.path.join(AUD, 'eng_%s_%d.mp3' % (cls, k)), render_sweep(buf, idx, top), '96k')
        if k == PICK.get(cls, 0): wav(os.path.join(OUT, 'e_%s.wav' % cls), buf); ENG2[cls] = idx
XS = {}
def save(name, y, r=.9): mp3(os.path.join(OUT, 'x_%s.mp3' % name), peakn(y, r)); XS.setdefault(name.rsplit('_', 1)[0], 0); XS[name.rsplit('_', 1)[0]] += 1
if not ONLY or 'x' in ONLY:
    # ---- gear changes: the Quattro's gear stick clunking through the gate (recorded at the engine mic)
    gs = filt(L(PP + 'Audi Ur-Quattro 1983/Audi Quattro - t12 - VAR SFX - Gear Stick Dry Movement - ENGINE - Center - MKH8020.wav'), 60, 'highpass')
    for k, i in enumerate(onsets(gs, 6, .5)): save('gear_%d' % k, cut(gs, i, .32, .01, .002, .15), .8)
    # ---- upshift: the engine note cutting out and the next gear biting, from onboard and pass-by gearshift recordings
    def upshifts(rel, n, crop=None, dip=.45, need=.45):
        x = filt(L(rel, **({'t0': crop[0], 'dur': crop[1]} if crop else {})), 40, 'highpass'); r = runrms(x, .03); top = np.percentile(r, 97); out = []; H = int(.01 * SR)
        i = int(.2 * SR)
        while i < len(x) - int(.6 * SR) and len(out) < n * 4:
            a, b = r[i - int(.1 * SR)], r[i + int(.08 * SR)]; back = r[i + int(.3 * SR)]
            if a > need * top and b < a * dip and back > a * .6: out.append((a / b, i)); i += int(1.5 * SR)
            else: i += H
        out = sorted(out, reverse=True)[:n]; return [cut(x, j - int(.12 * SR), .55, 0, .02, .2) for _, j in sorted(out, key=lambda q: q[1])]
    for k, y in enumerate(upshifts(PP + 'Audi Ur-Quattro 1983/Audi Quattro - t4 - ONBRD - GEARSHIFTS - Drive - ENGINE - Center - MKH8020.wav', 4, None, .7, .3)): save('upq_%d' % k, y, .7)
    for k, y in enumerate(upshifts(PP + 'Citroen DS3 WRC 2012/Citroen DS3 WRC - t1 - EXT - GEARSHIFTS - By Up Stop Off - EXTERIOR 3 - Mix.wav', 3)): save('upr_%d' % k, y, .7)
    for k, y in enumerate(upshifts(PP + 'Ferrari 458 2013/Ferrari 458 Straight Pipes - t4 - EXT - GEARSHIFTS - By - ORTF - MKH8040.wav', 3, None, .6, .35)): save('upf_%d' % k, y, .7)
    # ---- crashes, graded by weight
    MH = ID + 'Pole Position - The Metal Hit Sweeteners Library/'; TM = ID + 'Mechanical Wave - Torturing Metal/'
    barrel = filt(L(MH + 'Oil Barrel - HIT - Hammer - Take 2.wav'), 50, 'highpass'); iron = filt(L(MH + 'Iron - Thick - HIT - Hammer.wav'), 50, 'highpass')
    box = filt(L(MH + 'Toolbox - DROP.wav'), 50, 'highpass'); pipe = filt(L(ID + 'Pole Position - The Plastic Textures Library/Flexible Sewer Pipe Big - Broken - DROP - Thump - Mono.wav'), 30, 'highpass')
    mimp = L(TM + 'METLImpt_Metal Impact-03_MWSFX_TM.wav'); rattle = L(TM + 'METLCrsh_Drop Fall Metal Rattle Scrap Debris_06_MWSFX_TM.wav')
    rpg = L(ID + 'Pole Position - The Warfare 2 Library/RPG - FIRING AND IMPACT - Through Car Roof Hit Metal - XY - MKH8040.wav')
    car = L(ID + 'DavidDumais - Explosion SFX Pack/DESTRCrsh_Designed Car Explosion With Metal Breaking And Glass Shattering  06_DDUMAIS_NONE.wav')
    glass = L(ID + 'Mechanical Wave - Glass/GLASBrk_Glass Break Hit_04_MWSFX_GL.wav')
    bo, po, io, xo = onsets(barrel, 8, .6), onsets(pipe, 6, .8), onsets(iron, 6, .6), onsets(box, 6, .8)
    # light dent: hollow barrel-panel thump over a dull body thump
    for k in range(4): save('dent_%d' % k, mix((cut(filt(barrel, 2500, 'lowpass'), bo[k], .45), 0, 1), (cut(pipe, po[k % len(po)], .4), .004, .8)), .75)
    # heavy hit: the barrel's body with the iron hammer's bite and a toolbox clatter behind
    for k in range(4): save('hit_%d' % k, mix((cut(barrel, bo[(k + 4) % len(bo)], .6), 0, 1), (cut(iron, io[k % len(io)], .4), .002, .45), (cut(pipe, po[(k + 2) % len(po)], .5), 0, .9), (cut(box, xo[k % len(xo)], .7), .05, .35)), .85)
    # metal crunch: real car-body impacts (RPG round through a car roof, the car destruction's metal break) over metal impact and debris
    ri = onsets(rpg, 2, .8)[-1]; ci = onsets(filt(car, 300, 'highpass'), 3, .4)
    crunch_src = [cut(rpg, ri, 1.0, .01, .002, .4), cut(filt(car, 120, 'highpass'), ci[0], 1.1, .01, .002, .5), cut(mimp, onsets(mimp, 1)[0], 1.2, .01, .002, .5), cut(filt(car, 120, 'highpass'), ci[-1], 1.0, .01, .002, .5)]
    for k, y in enumerate(crunch_src): save('crunch_%d' % k, mix((y, 0, 1), (cut(pipe, po[k % len(po)], .5), 0, .7), (cut(box, xo[(k + 3) % len(xo)], .7), .08, .3)), .9)
    # debris tails: scrap rattling down, toolbox contents spilling
    save('debris_0', fade(rattle, .002, .2), .6)
    for k in range(2): save('debris_%d' % (k + 1), cut(box, xo[(k + 1) % len(xo)], 1.0, .01, .002, .4), .55)
    # glass: the break hit, and the glass shatter inside the car destruction recording
    gi = onsets(glass, 2, .3); save('glass_0', cut(glass, gi[0], 1.2, .01, .002, .4), .8)
    gl = filt(car, 2500, 'highpass', 4); save('glass_1', cut(gl, onsets(gl, 2, .5)[-1], 1.2, .01, .002, .5), .7)
    if len(gi) > 1: save('glass_2', cut(glass, gi[1], .9, .01, .002, .4), .75)
print(json.dumps({'ENG2': ENG2, 'XS': XS}))
with open(os.path.join(AUD, 'report.txt'), 'a') as f: f.write('\n'.join(REPORT) + '\n')

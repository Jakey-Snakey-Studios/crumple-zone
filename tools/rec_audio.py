# Crumple Zone recorded engine and driving sounds: replaces the engines rendered in code from firing pulses, the
# EV motor whine and turbo whistle made with oscillators, and the filtered white-noise beds (skid, wind, road, scrape).
#   uv run --with numpy --with scipy --with imageio-ffmpeg python tools/rec_audio.py "<Game Assets/Audio>" <scrap-dome/eng.wav>
# Writes assets/snd/eng_i4.wav, eng_i6.wav, eng_v8.wav, eng_v10.wav (a low and a high loop each), eng_ev.wav (one motor loop),
# drive.wav (looped beds), blowoff.mp3 and press.mp3, and prints the index to paste into index.html (ENGI, DRVI).
import sys, os, json, subprocess, wave, numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt
try: import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError: FF = 'ffmpeg'
LIB, SDENG = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'assets', 'snd')
SR = 32000
def load(p, sr=SR):
    r = subprocess.run([FF, '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(float)
def L(rel, sr=SR): return load(os.path.join(LIB, rel), sr)
def filt(x, f, kind): return sosfiltfilt(butter(2, f, kind, fs=SR, output='sos'), x)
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
def best(x, lo, hi, d, target):
    # the d-second window whose pitch is closest to target, smooth (low jitter once the ramp is taken out) and clear
    t, f, c = track(x, lo, hi); H = .01; W = int(d / H); best_s, best_i = 1e9, 0
    K = int(d * SR); cs = np.concatenate([[0], np.cumsum(x ** 2)]); rms = np.sqrt(np.maximum(0, (cs[K:] - cs[:-K]) / K)); rms = np.pad(rms, (K // 2, len(x) - len(rms) - K // 2), mode='edge')  # running sum, not a giant convolution
    for i in range(0, len(f) - W, 5):
        seg = f[i:i + W]; tt = np.arange(W); p = np.polyfit(tt, seg, 1); jit = np.std(seg - np.polyval(p, tt)) / np.mean(seg)
        drift = abs(p[0] * W) / np.mean(seg); cl = np.mean(c[i:i + W]); lv = rms[min(len(rms) - 1, int(t[i + W // 2] * SR))]
        if lv < .2 * rms.max(): continue
        s = abs(np.log(np.median(seg) / target)) * 3 + jit * 40 + drift * 2 + (1 - cl)
        if s < best_s: best_s, best_i = s, i
    a = int((t[best_i] - .04) * SR); return x[max(0, a):max(0, a) + int(d * SR)]
def flatten(x, lo, hi):
    t, f, _ = track(x, lo, hi); f = np.convolve(np.pad(f, 3, mode='edge'), np.ones(7) / 7, 'valid'); F = float(np.median(f))
    fs = np.interp(np.arange(len(x)) / SR, t, f); pos, out = 0.0, []
    while pos < len(x) - 2:
        i = int(pos); fr = pos - i; out.append(x[i] * (1 - fr) + x[i + 1] * fr); pos += F / fs[i]
    return np.array(out), F
def loopify(y, F, xf=.04):
    per = SR / F; n = int(len(y) - xf * SR); n = int(round(int(n / per) * per)); X = int(xf * SR)
    body = y[:n].copy(); tail = y[n:n + X]; w = np.linspace(0, np.pi / 2, X); body[:X] = body[:X] * np.sin(w) + tail * np.cos(w); return body
def loopbed(x, d, xf=.15):
    w = int(.05 * SR); X = int(xf * SR); n = min(int(d * SR), len(x) - X - w - 1)  # short recordings loop what they have
    sc = [np.std(np.abs(x[i:i + n])) / (np.mean(np.abs(x[i:i + n])) + 1e-9) for i in range(0, len(x) - n - X, w)]
    a = int(np.argmin(sc)) * w; seg = x[a:a + n + X]; t = np.linspace(0, 1, X); out = seg[:n].copy()
    out[:X] = seg[n:n + X] * np.sqrt(1 - t) + seg[:X] * np.sqrt(t); return out
def lev(y, r=.3): y = y - y.mean(); return np.clip(y * r / (np.sqrt(np.mean(y ** 2)) + 1e-9), -.98, .98)
def wav(name, y, sr=SR):
    w = wave.open(os.path.join(OUT, name), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
def mp3(name, y):
    subprocess.run([FF, '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '96k', os.path.join(OUT, name)], input=(np.clip(y, -.98, .98) * 32767).astype(np.int16).tobytes(), check=True)
def pk(x, d, lead=.1, fa=.003, fb=.08):
    e = np.convolve(np.abs(x), np.ones(int(.01 * SR)) / int(.01 * SR), 'same'); i = int(np.argmax(e)); a = max(0, min(len(x) - int(d * SR), i - int(d * SR * lead)))
    y = x[a:a + int(d * SR)].copy(); A, B = int(fa * SR), int(fb * SR); y[:A] *= np.linspace(0, 1, A); y[-B:] *= np.linspace(1, 0, B) ** 2; return y

RV = 'Racing and Vehicles/'
ENGI = {}
# ---- petrol engines: a low and a high loop each; label = RPM at which the loop plays at its own pitch (firing note * 120 / cylinders)
SRC = {
    'i4': (RV + 'Pole Position - Citroen DS3 WRC 2012/Citroen DS3 WRC - t3 - ONBRD - RAMPS - Drive Stop - EXHAUST - MKH8040.wav', 4),
    'i6': (RV + 'Pole Position - Audi Ur-Quattro 1983/Audi Quattro - t6 - ONBRD - STEADY RPMS - Start Drive - INTERIOR - Front - DPA4061.wav', 5),
    'v10': (RV + 'Pole Position - Porsche Carrera GT 2005/Porsche, Carrera, GT, t9, Onbrd, Fast, Drive, Various, Engine, VP88.wav', 10),
}
for kind, (rel, cyl) in SRC.items():
    x = filt(L(rel), 25, 'highpass'); parts = []; idx = {}; pos = 0
    for band, rpm, d in [('lo', 1300, .9), ('hi', 4500, .6)]:
        F0 = rpm * cyl / 120; seg = best(x, F0 * .7, F0 * 1.4, d, F0); y, F = flatten(seg, F0 * .7, F0 * 1.4); y = lev(loopify(y, F))
        idx[band] = [pos, len(y), int(round(F * 120 / cyl))]; parts.append(y); pos += len(y)
    wav('eng_%s.wav' % kind, np.concatenate(parts)); ENGI[kind] = idx; print('done', kind, idx, file=sys.stderr, flush=True)
# ---- V8: the recorded Corvette Z06 loops already built for Scrap Dome (scrap-dome/src/eng_rec.py, CC BY 3.0)
SDI = {'low': [174060, 70894, 1062], 'top': [358058, 33047, 5174]}
z = load(SDENG, 44100); parts = []; idx = {}; pos = 0
for band, k in [('lo', 'low'), ('hi', 'top')]:
    o, n, rpm = SDI[k]; y = z[o:o + n]
    r = subprocess.run([FF, '-v', 'error', '-f', 'f32le', '-ar', '44100', '-ac', '1', '-i', '-', '-ar', str(SR), '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True)
    y = lev(np.frombuffer(r.stdout, np.float32).astype(float)); idx[band] = [pos, len(y), rpm]; parts.append(y); pos += len(y)
wav('eng_v8.wav', np.concatenate(parts)); ENGI['v8'] = idx
# ---- EV: the Ford Puma Rally1 driving on its electric motor; one loop, label = its whine note in Hz
x = filt(L(RV + 'Pole Position - Ford Puma Hybrid Rally1 2022/Ford Puma WRC - t6 - ONBRD - RAMPS - EV - Start Drive Stop x3 - ENGINE - Mix.wav'), 120, 'highpass')
seg = best(x, 180, 400, 1.0, 262); y, F = flatten(seg, 180, 400); y = lev(loopify(y, F)); wav('eng_ev.wav', y); ENGI['ev'] = {'lo': [0, len(y), round(F, 1)]}
# ---- beds: tyre squeal, wind, road rumble, metal scrape (looped)
SQ = L(RV + 'Freesound CC0/chrysler-tire-squeal-02_audible-edge_71737.mp3')
beds = {
    'sk': lev(loopbed(filt(SQ, 400, 'highpass'), 1.2), .3),
    'wi': lev(loopbed(filt(L('Anime, Arcade and UI/344 Audio - Elemental Palette Designed Vol. 1/WINDDsgn_Wind, Rush, Whoosh, Long x5 01_344 Audio_Elemental Palette Designed Vol 1.wav'), 1500, 'lowpass'), 2.0), .3),
    'rd': lev(loopbed(filt(L(RV + 'Justsoundeffects - Renault R4/VEHTire_Renault R4 GTL Drive and Roll Fast Across Street Speed Bumps Exterior_JSE_RR4_Wheel Mic_Mono.wav'), 500, 'lowpass'), 1.5), .3),
    'sc': lev(loopbed(L('Impacts and Destruction/Mechanical Wave - Torturing Metal/METLFric_Screeching Metal Rub-11_MWSFX_TM.wav'), 1.0), .3),
}
DRVI = {}; parts = []; pos = 0
for k, y in beds.items(): DRVI[k] = [round(pos / SR, 5), round(len(y) / SR, 5)]; parts.append(y); pos += len(y)
wav('drive.wav', np.concatenate(parts))
# ---- one-shots: turbo blow-off and the crusher press starting up
mp3('blowoff.mp3', lev(pk(filt(L(RV + 'Freesound CC0/turbo-spooling-and-blow-off_EwanPenman11_659544.mp3'), 900, 'highpass'), .7, .15), .25))
mp3('press.mp3', lev(pk(L('Mechanical and Steampunk/BluezoneCorp - Steampunk Machines/Bluezone_BC0305_steampunk_machine_mechanical_sequence_start_stop_025.wav'), 2.6, .05, .01, .4), .25))
print(json.dumps({'ENGI': ENGI, 'DRVI': DRVI}))

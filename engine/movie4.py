"""MOVIE EDIT engine v4 - built from refs F24-F31 (Desmond, Dec 6 night). What changed from v3:
- SQUARE 1080x1080/30, face-centred crop, bright sharp grade. No letterbox, hook bar, B&W, flashes or whips.
- MUSIC FROM SECOND 0 under the voice; the drop lands on the first ending shot. Levels set by measurement.
- CAPTIONS timed from the VOICE (whisper words), never from .srt files (they run 2-5 s late).
- ENDING: one shot per beat, each eases in from soft focus, pushes in, eases out soft + darker. RIFE slow motion.
  Every ending shot must match the character's face at start, middle and end or the render stops.
- voices=[(t, clip, gain)]: a meme's VOICE only, over our picture (ref F24).
cfg: name, src, parts=[(a,b)], caps=[(t,end,'text *key*')] film time, song, drop, shots=[(video,t)], who=(video,[t]), beats, voices"""
import cv2, os, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import findface as ff

# GPU encode (Dec 13): Intel HD 520 Quick Sync via VAAPI is ~7x faster than libx264 on this laptop; falls back to the CPU elsewhere
_GPU = os.path.exists('/dev/dri/renderD128') and os.environ.get('NO_GPU') != '1'
def venc(q=17):
    return (['-vaapi_device', '/dev/dri/renderD128', '-vf', 'format=nv12,hwupload', '-c:v', 'h264_vaapi', '-qp', str(q + 1)] if _GPU
            else ['-c:v', 'libx264', '-crf', str(q), '-preset', 'medium', '-pix_fmt', 'yuv420p'])

N, FPS, SR = 1080, 30, 48000
FONT = '/home/dex/Downloads/video editing/work/dex-edits/fonts/Anton.ttf'


def clip(v, t, d, w=1280, h=720, fps=None):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-t', f'{d:.3f}', '-i', v, '-vf', (f'fps={fps},' if fps else '') + f'scale={w}:{h}:flags=lanczos',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, h, w, 3)


def cuts_in(fr):
    s = np.stack([cv2.resize(f, (96, 54), interpolation=cv2.INTER_AREA) for f in fr]).astype(np.int16)
    return [i + 1 for i, d in enumerate(np.abs(np.diff(s, axis=0)).mean(axis=(1, 2, 3))) if d > 18]


def face(fr, refs=None):                      # (cx, cy, h) of the wanted / biggest face, 0..1
    im = cv2.cvtColor(cv2.resize(fr, (ff.W0, ff.H0)), cv2.COLOR_RGB2BGR); fs = ff.faces(im)
    if refs is not None: fs = [f for f in fs if f[3] > 60 and ff.same(ff.feat(im, f), refs) > 0.33]
    if not fs: return None
    f = max(fs, key=lambda f: f[2] * f[3]); return ((f[0] + f[2] / 2) / ff.W0, (f[1] + f[3] / 2) / ff.H0, f[3] / ff.H0)


def gamma_for(fr, box=None):                  # lift dark film footage so the FACE sits at a normal brightness
    g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY); h, w = g.shape
    if box: x, y, s = box; g = g[int(max(0, y - s / 2) * h):int((y + s / 2) * h) + 1, int(max(0, x - s / 3) * w):int((x + s / 3) * w) + 1]
    m = max(8.0, float(np.percentile(g, 60))) / 255; return float(np.clip(np.log(0.50) / np.log(m), 0.50, 1.0))


def grade(f, gam):
    f = cv2.bilateralFilter(f, 5, 18, 5)
    x = (np.arange(256) / 255.0) ** gam; x = x + 0.10 * (x - 0.5) * (1 - np.abs(2 * x - 1)) * 2 - 0.012
    f = cv2.LUT(f, np.clip(x * 255, 0, 255).astype(np.uint8)); hsv = cv2.cvtColor(f, cv2.COLOR_RGB2HSV)
    hsv[..., 1] = np.clip(hsv[..., 1].astype(np.float32) * 1.18, 0, 255).astype(np.uint8); f = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    return cv2.addWeighted(f, 1.55, cv2.GaussianBlur(f, (0, 0), 1.6), -0.55, 0)


SAFE = [0.0, 1.0]                             # cfg safe=(top, bottom): never show above/below this (black bars, the film's own burned-in subtitles)


def square(f, cx, cy, side, zoom=1.0):        # side = crop height as a share of the frame height
    h, w = f.shape[:2]; a, b = SAFE; s = min(min(side, b - a) / zoom, b - a) * h; x = np.clip(cx * w, s / 2, w - s / 2); y = np.clip(cy * h, a * h + s / 2, b * h - s / 2)
    M = np.float32([[N / s, 0, -(x - s / 2) * N / s], [0, N / s, -(y - s / 2) * N / s]])
    return cv2.warpAffine(f, M, (N, N), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def caption(text, cache={}):
    if text in cache: return cache[text]
    import re
    f = ImageFont.truetype(FONT, 64); parts = [p for p in re.split(r'(\*[^*]+\*)', text.upper()) if p]; tw = f.getlength(text.upper().replace('*', ''))
    img = Image.new('RGBA', (N, N), (0, 0, 0, 0)); sh = img.copy(); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh); x = (N - tw) / 2; y = 860
    for p in parts:
        s = p.strip('*'); c = (255, 214, 40) if p[0] == '*' else (255, 255, 255)
        ds.text((x, y + 4), s, font=f, fill=(0, 0, 0, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255)); d.text((x, y), s, font=f, fill=c + (255,), stroke_width=2, stroke_fill=(0, 0, 0, 255)); x += f.getlength(s)
    cache[text] = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), img); return cache[text]


def audio(path, t=0, d=None):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}'] + (['-t', f'{d:.3f}'] if d else []) + ['-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def level(y, db):                             # RMS of the loud half -> db
    r = np.sqrt((y[:len(y) // 4800 * 4800].reshape(-1, 4800, 2) ** 2).mean(axis=(1, 2)) + 1e-9); r = np.sort(r)[len(r) // 2:].mean(); return y * (10 ** (db / 20) / r)


def beat_len(song, drop, dur=14):             # tempo whose grid, starting ON the drop, lands on the loudest hits
    import librosa
    y, sr = librosa.load(song, sr=22050, offset=drop, duration=dur); r = np.sqrt(np.convolve(y ** 2, np.ones(441) / 441, 'same'))[::110]; on = np.maximum(0, np.diff(r, prepend=0)); hz = sr / 110
    on = np.convolve(on, np.ones(5), 'same'); best = max(np.arange(0.44, 0.82, 0.001), key=lambda p: np.mean([on[int(k * p * hz)] for k in range(int((dur - .5) / p))])); return float(best)


def title_bar(text):                          # white bar, black caps; slides in from the left, then out to the right
    f = ImageFont.truetype(FONT, 58); w = int(f.getlength(text)) + 70; im = Image.new('RGBA', (w, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 95], 16, fill=(255, 255, 255, 255)); d.text((w / 2, 48), text, font=f, anchor='mm', fill=(0, 0, 0, 255)); return im


def title_x(t, w, t0=0.15, hold=3.2, move=0.45):
    x = (N - w) / 2; u = min(1, max(0, (t - t0) / move)); v = min(1, max(0, (t - t0 - move - hold) / move))
    return None if t < t0 or v >= 1 else x - (x + w) * (1 - u) ** 3 + (N - x) * v ** 3


def render(c, out):
    S = os.path.join(os.path.dirname(out), '..', 'tmp_' + c['name']); os.makedirs(S, exist_ok=True); body = os.path.join(S, 'body.mp4')
    import librosa
    SAFE[:] = c.get('safe', (0.0, 1.0)); refs = []
    for t in c['who'][1]:
        im = ff.grab(c['who'][0], t); fs = sorted(ff.faces(im), key=lambda f: -f[2] * f[3]); refs += [ff.feat(im, fs[0])]
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{N}x{N}', '-r', str(FPS), '-i', '-', *venc(16), body], stdin=subprocess.PIPE)
    wm = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(wm).text((N - 170, 985), 'FEJI', font=ImageFont.truetype(FONT, 34), fill=(255, 255, 255, 120))

    bar = title_bar(c['title'].upper()) if c.get('title') else None; cnt = [0]

    def put(f, cap=None):
        im = Image.fromarray(f).convert('RGBA'); im.alpha_composite(wm); x = title_x(cnt[0] / FPS, bar.width) if bar else None; cnt[0] += 1
        if x is not None: im.paste(bar, (int(x), 70), bar)
        if cap: im.alpha_composite(caption(cap))
        enc.stdin.write(np.asarray(im.convert('RGB')).tobytes())
    ts, vo = 0, []
    for a, b, *fx_ in c['parts']:                                    # (a, b) or (a, b, cx): cx = fixed centre, to keep two people in frame
        n = round((b - a) * FPS); fr = clip(c['src'], a, b - a + 0.1, fps=FPS)[:n]; n = len(fr); cc = [0] + cuts_in(fr) + [n]
        for x, y in zip(cc, cc[1:]):
            bx = (fx_[0], 0.45, 0.3) if fx_ else face(fr[(x + y) // 2]) or face(fr[x]) or (0.5, 0.42, 0.3); g = c.get('wide_gamma', 0.66) if fx_ else gamma_for(fr[(x + y) // 2], bx)
            for j in range(x, y):
                t = a + j / FPS; cap = next((k[2] for k in c['caps'] if k[0] <= t < k[1]), None)
                put(grade(square(fr[j], bx[0], bx[1] + 0.06, 0.96, 1 + 0.05 * (j - x) / max(1, y - x)), g), cap)
        y = audio(c['src'], a, n / FPS); y = level(y, -15) if c.get('part_level') else y; e = 600; y[:e] *= np.linspace(0, 1, e)[:, None]; y[-e:] *= np.linspace(1, 0, e)[:, None]
        z = np.zeros((round((ts + n) / FPS * SR) - round(ts / FPS * SR), 2), np.float32); z[:min(len(z), len(y))] = y[:len(z)]; vo.append(z); ts += n; del fr
    # ---- ending
    import fx_path  # noqa: F401  (adds the dex-edits engine)
    import fx
    per = c.get('per') or beat_len(c['song'], c['drop']); step = per * c.get('beats', 1)
    print(f'beat {per:.3f}s, shot {step:.3f}s', flush=True); ne = 0
    sp = 0.5 * 23.976 / FPS; H = set(c.get('hold', [])); need = int((round(step * FPS * (2 if H else 1)) + 1) * sp) + 3; good = []     # hold = shots kept for 2 beats
    for v, t in c['shots']:                                          # keep only windows with no cut and the RIGHT face throughout
        t1 = max(0, t - 1.0); fr = clip(v, t1, 3.2); cc = set(cuts_in(fr)); ok = None
        for o in sorted(range(0, len(fr) - need, 2), key=lambda o: abs(o - 26)):
            if any(k in cc for k in range(o + 1, o + need)): continue
            bb = [face(fr[o + k], refs) for k in (1, need // 2, need - 1)]
            if all(bb): ok = (o, bb); break
        if ok: good.append((v, t1, *ok))
        else: print(f'SKIPPED {os.path.basename(v)[14:19]} {t}: not the character the whole way', flush=True)
    assert len(good) >= 8, 'too few good ending shots'
    for i, (v, t1, o, bb) in enumerate(good):
        last = i == len(good) - 1; bt = getattr(render, '_b', 0) if i else 0; bt += 2 if i in H else 1; render._b = bt; n = round(bt * step * FPS) - ne; hold = round(step * FPS) if last else 0; nd = max(need, int((n + hold) * sp) + 3)
        fr = clip(v, t1, 3.2); cc = [k for k in cuts_in(fr) if k > o]; lim = min([len(fr)] + cc) - o; nd = min(nd, lim); fr = fr[o:o + nd]; n += min(hold, max(0, int((nd - 3) / sp) - n)); ok = 1; t = t1 + 1
        side = float(np.clip(bb[1][2] * 2.3, 0.72, 0.97)); g = gamma_for(fr[len(fr) // 2], bb[1])
        for j in range(n):
            p = j * sp; k = min(int(p), len(fr) - 2); q = p - k; f = fr[k] if q < 0.04 else fx.tween(fr[k], fr[k + 1], q); u = j / n
            cx, cy = bb[0][0] + (bb[2][0] - bb[0][0]) * u, bb[0][1] + (bb[2][1] - bb[0][1]) * u
            zin = 1 - (1 - min(1, u / 0.55)) ** 3; zout = max(0, (u - 0.72) / 0.28) ** 2; f = grade(square(f, cx, cy + 0.05, side, 0.97 + 0.13 * zin - 0.06 * zout), g)
            sig = [26, 13, 5, 1.6][j] if j < 4 else ([15, 6, 1.8][n - 1 - j] if n - 1 - j < 3 and not last else 0); lum = [.72, .88, .97][j] if j < 3 else ([.62, .82, .94][n - 1 - j] if n - 1 - j < 3 else 1)
            if sig: f = cv2.GaussianBlur(f, (0, 0), sig)
            put((f * lum).astype(np.uint8) if lum < 1 else f)
        ne += n; print('shot', i, os.path.basename(v)[14:19], round(t1 + o / 23.976, 2), flush=True)
    nc = round(0.9 * FPS); fnt = ImageFont.truetype(FONT, 92)
    for j in range(nc):
        im = Image.new('RGB', (N, N)); ImageDraw.Draw(im).text((N / 2, N / 2), 'FEJI EDITS', font=fnt, anchor='mm', fill=(min(255, j * 45),) * 3); enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait()
    np.savez(os.path.join(S, 'st.npz'), voice=np.concatenate(vo), ts=ts, ne=ne, nc=nc); sound(c, out)


def sound(c, out):                            # re-run alone to change music / levels without touching the picture
    S = os.path.join(os.path.dirname(out), '..', 'tmp_' + c['name']); body = os.path.join(S, 'body.mp4'); z = np.load(os.path.join(S, 'st.npz')); ts, ne, nc = (int(z[k]) for k in ('ts', 'ne', 'nc')); vo = [z['voice']]
    T = ts / FPS; tot = (ts + ne + nc) / FPS; L = round(tot * SR); voice = level(np.concatenate(vo), -15); mix = np.zeros((L, 2), np.float32); mix[:len(voice)] += voice[:L]
    s0 = c['drop'] - T; assert s0 >= 0, f'the song has only {c["drop"]:.1f}s before its drop, scene is {T:.1f}s'
    m = audio(c['song'], s0, tot); m = np.pad(m, ((0, max(0, L - len(m))), (0, 0)))[:L]; d = round(T * SR); bed, hot = level(m[:d], -24), level(m[d:], -8.5)
    bed[:2400] *= np.linspace(0, 1, 2400)[:, None]; mix[:d] += bed; mix[d:] += hot
    for t, p, g in c.get('voices', []): z = level(audio(p), -13) * g; i = round(t * SR); mix[i:i + len(z)] += z[:L - i]
    k = round(0.7 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]; mix = np.where(np.abs(mix) > .7, np.sign(mix) * (.7 + .27 * np.tanh((np.abs(mix) - .7) / .27)), mix).astype(np.float32)
    wav = os.path.join(S, 'mix.f32'); mix.tofile(wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', body, '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', out], check=True)
    print(out, f'scene {T:.1f}s + ending {ne / FPS:.1f}s = {tot:.1f}s', flush=True)

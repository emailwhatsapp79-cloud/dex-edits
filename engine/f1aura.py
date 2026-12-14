"""F1 AURA engine (Dec 12) - copied from @f1edits.ae (488k-2.1M): music only, no commentary captions, square, cuts on the beat,
zoom punch on every cut, white flash + shake on the drop, big glitch words, contrast/teal grade, slow-motion last shot, glowing logo.
cfg: name, src, song, drop (song time of the drop), pre (seconds of video before the drop), beat (s),
     shots=[dict(t=start, beats=n, x=0..1 crop centre, word='MAX', slow=False)]  - the shot at index `drop_at` starts ON the drop."""
import os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# GPU encode (Dec 13): Intel HD 520 Quick Sync via VAAPI is ~7x faster than libx264 on this laptop; falls back to the CPU elsewhere
_GPU = os.path.exists('/dev/dri/renderD128') and os.environ.get('NO_GPU') != '1'
def venc(q=17):
    return (['-vaapi_device', '/dev/dri/renderD128', '-vf', 'format=nv12,hwupload', '-c:v', 'h264_vaapi', '-qp', str(q + 1)] if _GPU
            else ['-c:v', 'libx264', '-crf', str(q), '-preset', 'medium', '-pix_fmt', 'yuv420p'])

N, FPS, SR = 1080, 30, 48000
ANTON = '/home/dex/Downloads/video editing/work/dex-edits/fonts/Anton.ttf'


def frames(src, t, d, fps=FPS):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-t', f'{d + 0.1:.3f}', '-i', src, '-vf', f'fps={fps},scale=1920:1080',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 1080, 1920, 3)


def square(f, x, zoom=1.0):
    s = 1080 / zoom; cx = np.clip(x * 1920, s / 2, 1920 - s / 2); cy = 540
    M = np.float32([[N / s, 0, -(cx - s / 2) * N / s], [0, N / s, -(cy - s / 2) * N / s]])
    return cv2.warpAffine(f, M, (N, N), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


VIG = None
def grade(f):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:N, 0:N]; r = np.sqrt((xx - N / 2) ** 2 + (yy - N / 2) ** 2) / (N * 0.72); VIG = np.clip(1.08 - 0.55 * r ** 2, 0.45, 1)[..., None].astype(np.float32)
    x = f.astype(np.float32) / 255; x = np.clip((x - 0.5) * 1.18 + 0.5, 0, 1)                 # contrast
    l = x.mean(axis=2, keepdims=True); x = l + (x - l) * 1.12                                    # a bit more colour
    x += (1 - l) * np.array([-0.025, 0.01, 0.035]) + l * np.array([0.025, 0.005, -0.02])          # teal shadows, warm highlights
    x = np.clip(x * VIG, 0, 1) * 255; x = x.astype(np.uint8)
    return cv2.addWeighted(x, 1.45, cv2.GaussianBlur(x, (0, 0), 1.4), -0.45, 0)


def word_layer(w, size=150, y=0.24):
    f = ImageFont.truetype(ANTON, size); im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((N / 2, N * y), w, font=f, anchor='mm', fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return np.asarray(im).astype(np.float32) / 255


def put_word(f, L, k):                          # k = frames since the word appeared: RGB split + jitter for 5 frames, then steady
    a = L[..., 3:4]; out = f.astype(np.float32)
    if k < 5:
        o = [14, 9, 6, 3, 1][k]; j = np.random.randint(-6, 7)
        r = np.roll(a, (j, o), (0, 1)); b = np.roll(a, (-j, -o), (0, 1))
        out[..., 0:1] = out[..., 0:1] * (1 - r) + 255 * r; out[..., 2:3] = out[..., 2:3] * (1 - b) + 255 * b
        out = out * (1 - a * 0.85) + 255 * a * 0.85
    else:
        out = out * (1 - a) + 255 * a
    return np.clip(out, 0, 255).astype(np.uint8)


def logo(text='DEX EDITS', col=(255, 50, 50), dur=2.0):
    n = round(dur * FPS); fnt = ImageFont.truetype(ANTON, 120)
    b = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(b).text((N / 2, N / 2), text, font=fnt, anchor='mm', fill=col + (255,))
    g1, g2 = b.filter(ImageFilter.GaussianBlur(24)), b.filter(ImageFilter.GaussianBlur(6))
    c = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(c).text((N / 2, N / 2), text, font=fnt, anchor='mm', fill=(255, 240, 240, 255))
    out = []
    for j in range(n):
        u = j / n; s = 1.25 - 0.25 * (1 - (1 - min(1, u / 0.3)) ** 3); a = min(1, u / 0.12) * min(1, (1 - u) / 0.15)
        im = Image.new('RGBA', (N, N), (0, 0, 0, 255))
        for L in (g1, g1, g1, g2, c):
            z = L.resize((int(N * s), int(N * s)), Image.BICUBIC); im.alpha_composite(z, ((N - z.width) // 2, (N - z.height) // 2))
        f = (np.asarray(im.convert('RGB')).astype(np.float32) * a).astype(np.uint8)
        if 0.3 < u < 0.4: f = np.roll(f, int(10 * np.sin(u * 120)), axis=1)
        out.append(f)
    return out


def audio(path, t, d):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-t', f'{d:.3f}', '-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def render(c, out):
    os.makedirs(os.path.dirname(out), exist_ok=True); body = out[:-4] + '_body.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{N}x{N}', '-r', str(FPS), '-i', '-', *venc(16), body], stdin=subprocess.PIPE)
    wm = np.zeros((N, N, 4), np.float32); im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(im).text((N - 140, 1010), 'DEX', font=ImageFont.truetype(ANTON, 30), fill=(255, 255, 255, 120)); wm = np.asarray(im).astype(np.float32) / 255
    beat = c['beat']; total = 0; di = c.get('drop_at', 1)
    for i, s in enumerate(c['shots']):
        n = round(c['pre'] * FPS) if i == 0 else (round(s['beats'] * beat * FPS) if 'beats' in s else round(s['dur'] * FPS))
        slow = s.get('slow', 1); fr = frames(c['src'], s['t'], n / FPS / slow + 0.2, fps=FPS * slow)[:n]
        L = word_layer(s['word'], s.get('size', 150), s.get('y', 0.24)) if s.get('word') else None; wd = round(s.get('word_at', 0) * FPS); we = wd + round(s.get('word_dur', 1.0) * FPS)
        last = i == len(c['shots']) - 1
        for j in range(len(fr)):
            u = j / max(1, len(fr) - 1)
            z = 1.0 + (0.14 if i == di else 0.09) * (1 - min(1, j / 7)) ** 2 + s.get('push', 0.04) * u   # punch in on the cut, slow push after
            f = grade(square(fr[j], s.get('x', 0.5), z))
            if i == di and j < 10: sh = int((10 - j) * 1.6); f = np.roll(f, (np.random.randint(-sh, sh + 1), np.random.randint(-sh, sh + 1)), (0, 1))
            if L is not None and wd <= j < we: f = put_word(f, L, j - wd)
            if i == di and j < 4: f = (f.astype(np.float32) * (j / 4) + 255 * (1 - j / 4)).astype(np.uint8)       # white flash on the drop
            elif j < 2 and i > 0: f = np.clip(f.astype(np.float32) * 1.25, 0, 255).astype(np.uint8)              # tiny flash on each cut
            if last and j >= len(fr) - 15: f = (f * ((len(fr) - j) / 15)).astype(np.uint8)
            f = (f.astype(np.float32) * (1 - wm[..., 3:4]) + 255 * wm[..., 3:4]).astype(np.uint8)
            enc.stdin.write(f.tobytes())
        total += len(fr); print('shot', i, s['t'], len(fr), flush=True); del fr
    lg = logo(c.get('logo', 'DEX EDITS'))
    for f in lg: enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait()
    tot = (total + len(lg)) / FPS; s0 = c['drop'] - c['pre']; m = audio(c['song'], s0, tot)
    m = np.pad(m, ((0, max(0, round(tot * SR) - len(m))), (0, 0)))[:round(tot * SR)]
    r = np.sqrt((m ** 2).mean()) + 1e-9; m *= 0.18 / r; k = round(1.2 * SR); m[-k:] *= np.linspace(1, 0, k)[:, None]; m[:600] *= np.linspace(0, 1, 600)[:, None]
    wav = out[:-4] + '.f32'; m.astype(np.float32).tofile(wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', body, '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-af', 'alimiter=limit=0.89:level=false', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(wav); os.remove(body); print(out, f'{tot:.1f}s', flush=True)

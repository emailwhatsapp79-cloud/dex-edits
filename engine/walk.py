"""WALK edits (Desmond, Dec 17 - copy of @hamiltonedit44's 'X's walk 😍' series, 117k-231k views each).
One driver per post, square, 14 s, on the SAME sound as the references (walk_sound_44hamilton.wav, 112 BPM, beat 0.535 s):
  0-4.0 s  calm intro: a normal clip of the driver (gala / interview / paddock), gentle push-in, no effects.
  4.0-14 s the walk: the driver walking toward the camera, slowed, a new clip every 4 beats with a motion-blur whip + flash,
           a zoom pulse on every beat, now and then a colour tint flash. Small DEX watermark, NO end card (Dec 15).
cfg: name, intro=(src, t, x), walk=[(src, t, x[, speed]) ...]  x = crop centre 0..1 (None = find the face)."""
import os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

_GPU = os.path.exists('/dev/dri/renderD128') and os.environ.get('NO_GPU') != '1'
N, FPS, SR = 1080, 30, 48000
HERE = os.path.dirname(os.path.abspath(__file__))
SONG = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'dex-edits-assets', 'songs', 'trend', 'walk_sound_44hamilton.wav')
ANTON = os.path.join(os.path.dirname(HERE), 'fonts', 'Anton.ttf')
BEAT, WALK_AT, END = 0.5355, 4.0, 14.0
CASC = None   # headless cv2 build has no Haar cascades: pass x for every clip


LOOK = 'eq=contrast=1.10:saturation=1.28:gamma=1.04,vibrance=intensity=0.25,cas=0.75'   # Dec 17: the '4K look' (look.py bright + CAS)


def venc(q=16):
    return (['-vaapi_device', '/dev/dri/renderD128', '-vf', LOOK + ',format=nv12,hwupload', '-c:v', 'h264_vaapi', '-qp', str(q + 1)] if _GPU
            else ['-vf', LOOK, '-c:v', 'libx264', '-crf', str(q), '-preset', 'medium', '-pix_fmt', 'yuv420p'])


def frames(src, t, n, speed=1.0):
    """n output frames from t at `speed`. Slow motion only from 50/60 fps sources (real frames, no blending - EDITING_RULES §0)."""
    if speed < 1 and src_fps(src) < 48: speed = 1.0
    vf = f'scale=-2:1080,setpts=PTS/{speed},fps={FPS}'
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-t', f'{n / FPS * speed + 0.3:.3f}', '-i', src, '-vf', vf,
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    W = probe_w(src); fr = np.frombuffer(b, np.uint8); fr = fr[:len(fr) // (1080 * W * 3) * 1080 * W * 3].reshape(-1, 1080, W, 3)
    if len(fr) < n: fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr[:n]


def src_fps(src):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src],
                       capture_output=True, text=True).stdout.strip(); a, b = r.split('/'); return float(a) / float(b)


_W = {}
def probe_w(src):
    if src not in _W:
        w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src],
                                       capture_output=True, text=True).stdout.strip().split(','))
        _W[src] = int(round(w * 1080 / h / 2) * 2)
    return _W[src]


def face_x(f):
    if CASC is None: return None
    g = cv2.cvtColor(cv2.resize(f, (f.shape[1] // 3, 360)), cv2.COLOR_RGB2GRAY)
    fs = CASC.detectMultiScale(g, 1.1, 5, minSize=(18, 18))
    if len(fs) == 0: return None
    x, y, w, h = max(fs, key=lambda r: r[2] * r[3]); return (x + w / 2) / g.shape[1]


def square(f, x, zoom=1.0, y=0.5):
    H, W = f.shape[:2]; s = H / zoom; cx = np.clip(x * W, s / 2, W - s / 2); cy = np.clip(y * H, s / 2, H - s / 2)
    M = np.float32([[N / s, 0, -(cx - s / 2) * N / s], [0, N / s, -(cy - s / 2) * N / s]])
    return cv2.warpAffine(f, M, (N, N), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)


def grade(f, amt=0.25):
    x = f.astype(np.float32); x = (x - 128) * 1.06 + 126
    b = cv2.GaussianBlur(x, (0, 0), 1.2); x = x + amt * (x - b)                             # light sharpen before the encoder's CAS
    hi = np.clip(x - 170, 0, 255); x = x + 0.35 * cv2.GaussianBlur(hi, (0, 0), 18)          # glow (bloom) on the highlights
    return np.clip(x * VIG, 0, 255).astype(np.uint8)


def rgb_split(f, k):
    """chromatic aberration: red right, blue left by k*14 px."""
    d = int(round(k * 14))
    if d < 1: return f
    o = f.copy(); o[:, d:, 0] = f[:, :-d, 0]; o[:, :-d, 2] = f[:, d:, 2]; return o


def leak(f, u, warm=True):
    """light leak sweeping left to right (u 0..1)."""
    cx = -0.3 + 1.6 * u; g = np.exp(-(((xx / N) - cx) ** 2) / 0.04)[..., None].astype(np.float32) * np.sin(np.pi * u)
    col = np.array((255, 150, 60) if warm else (120, 90, 255), np.float32)
    return np.clip(f.astype(np.float32) + g * col * 0.55, 0, 255).astype(np.uint8)


yy, xx = np.mgrid[0:N, 0:N]; VIG = (1 - 0.35 * (((xx - N / 2) / (N / 2)) ** 2 + ((yy - N / 2) / (N / 2)) ** 2) / 2)[..., None].astype(np.float32)
TINTS = [np.array(c, np.float32) for c in ((150, 90, 255), (60, 200, 255), (255, 170, 80))]


def whip(f, k):
    """horizontal motion blur, strength k (0..1)."""
    L = max(1, int(k * 90)); ker = np.zeros((1, L), np.float32); ker[0] = 1 / L
    return cv2.filter2D(f, -1, ker, borderType=cv2.BORDER_REFLECT)


def render(c, out):
    os.makedirs(os.path.dirname(out), exist_ok=True); body = out[:-4] + '_body.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{N}x{N}', '-r', str(FPS), '-i', '-', *venc(16), body], stdin=subprocess.PIPE)
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(im).text((N - 140 - 20 * (len(c.get('mark', 'DEX')) - 3), 1010), c.get('mark', 'DEX'), font=ImageFont.truetype(ANTON, 30), fill=(255, 255, 255, 120))
    wm = np.asarray(im).astype(np.float32)[..., 3:4] / 255
    bts = c.get('beats', [4, 4, 4, 4])                                                   # beats per walk clip (last clip runs to the end)
    cuts = [0.0, WALK_AT]
    for k in bts: cuts.append(cuts[-1] + k * BEAT)
    cuts.append(END)                                                                       # default: 4.0, 6.14, 8.28, 10.42, 12.56, 14.0
    clips = [c['intro']] + list(c['walk'])
    assert len(clips) == len(cuts) - 1, f'need 1 intro + {len(cuts) - 2} walk clips'
    rng = np.random.default_rng(7)
    beats = [WALK_AT + BEAT * i for i in range(int((END - WALK_AT) / BEAT) + 1)]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        src, t, x, *sp = clips[i]; n = round(b * FPS) - round(a * FPS); speed = sp[0] if sp else (1.0 if i == 0 else 0.5)
        fr = frames(src, t, n, speed)
        xs = x if x is not None else (face_x(fr[n // 2]) or face_x(fr[0]) or 0.5)
        for j in range(n):
            tt = a + j / FPS; u = j / max(1, n - 1)
            if i == 0: z = 1.0 + 0.05 * u                                                        # calm intro: slow push only
            else:
                db = min(abs(tt - bt) for bt in beats if bt <= tt + 1e-6) if any(bt <= tt + 1e-6 for bt in beats) else 9
                z = 1.0 + 0.04 * u + 0.05 * max(0, 1 - db / 0.18)                               # zoom pulse on every beat
            f = grade(square(fr[j], xs, z, 0.45 if i == 0 else 0.0))   # walk clips: keep the head (top-anchored crop)
            if i > 0:
                k_in = max(0, 1 - j / 5); k_out = max(0, 1 - (n - 1 - j) / 4) if i < len(clips) - 1 else 0
                k = max(k_in, k_out)
                if k > 0: f = whip(f, k); f = np.clip(f.astype(np.float32) * (1 + 0.5 * k), 0, 255).astype(np.uint8)   # whip + flash on the cut
                if j < 6: sh = int((6 - j) * 3); f = np.roll(f, (rng.integers(-sh, sh + 1), rng.integers(-sh, sh + 1)), (0, 1))   # shake in
                pulse = max(0, 1 - db / 0.12)
                f = rgb_split(f, max(k_in, pulse * 0.8))                                           # colour split on cuts + beats
                if pulse > 0: f = np.clip(f.astype(np.float32) * (1 + 0.14 * pulse), 0, 255).astype(np.uint8)   # beat flash
                if i % 2 == 1 and j < 10: f = leak(f, j / 10, warm=(i % 4 == 1))                   # light leak on every other cut
                if i % 2 == 0 and 0.45 < u < 0.58:                                                # one colour tint flash per other clip
                    T = TINTS[(i // 2) % 3]; f = np.clip(f.astype(np.float32) * 0.55 + T * 0.45, 0, 255).astype(np.uint8)
            elif n - j <= 4: f = whip(f, (5 - (n - j)) / 4)                                        # intro whips out into the walk
            if i == len(clips) - 1 and n - j <= 10: f = (f * ((n - j) / 10)).astype(np.uint8)       # last half-second fades with the song
            f = (f.astype(np.float32) * (1 - wm) + 255 * wm).astype(np.uint8)
            enc.stdin.write(f.tobytes())
        print('clip', i, os.path.basename(src)[:30], t, n, 'x', round(xs, 2), flush=True); del fr
    enc.stdin.close(); enc.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', body, '-guess_layout_max', '0', '-i', SONG, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-ac', '2', '-t', f'{END:.2f}', '-movflags', '+faststart', out], check=True)
    os.remove(body); print(out, flush=True)

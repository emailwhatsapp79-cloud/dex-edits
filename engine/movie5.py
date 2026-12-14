"""MOVIE EDIT engine v5 - copied from what growing Mentalist accounts do (research Dec 12, @red_aeditz 1.9M on our Red John scene).
- The scene in story order, starting on its first line; its OWN sound (no song under the talking).
- Small glowing captions low in the middle, key words *like this* in colour; '~text' = a stage direction in asterisks.
- The ending is the CONSEQUENCE (more parts, any episode), a soft fade, then a 2 s glowing FEJI EDITS logo. No aura montage.
- No title bar on the picture: the post title names the power move.
cfg: name, src, parts=[(a, b) | (src, a, b) | (a, b, cx)], caps=[(a, b, 'text *key*') | (a, b, 'text', src)], logo=(r, g, b)"""
import os, subprocess, re, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import movie4 as m4

# GPU encode (Dec 13): Intel HD 520 Quick Sync via VAAPI is ~7x faster than libx264 on this laptop; falls back to the CPU elsewhere
_GPU = os.path.exists('/dev/dri/renderD128') and os.environ.get('NO_GPU') != '1'
def venc(q=17):
    return (['-vaapi_device', '/dev/dri/renderD128', '-vf', 'format=nv12,hwupload', '-c:v', 'h264_vaapi', '-qp', str(q + 1)] if _GPU
            else ['-c:v', 'libx264', '-crf', str(q), '-preset', 'medium', '-pix_fmt', 'yuv420p'])

N, FPS, SR = m4.N, m4.FPS, m4.SR
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
LOGO = m4.FONT
KEYC = [(255, 214, 40), (90, 205, 255), (255, 72, 72), (120, 255, 150)]
CAP_Y = 735                                      # caption baseline; configs can lower it (e.g. onto a dark band)


def caption(text, cache={}):
    if text in cache: return cache[text]
    stage = text.startswith('~'); text = text.lstrip('~')
    f = ImageFont.truetype(FONT, 44 if stage else 50); raw = text if stage else text.upper()
    if stage: raw = '*' + raw.replace('*', '') + '*'
    words = re.findall(r'\*[^*]+\*|\S+', raw) if not stage else raw.split()
    plain = lambda w: w.strip('*') if not stage else w
    lines, cur = [], []
    for w in words:                                   # wrap at 920 px
        if cur and f.getlength(' '.join(plain(x) for x in cur + [w])) > 920: lines.append(cur); cur = []
        cur.append(w)
    lines.append(cur)
    img = Image.new('RGBA', (N, N), (0, 0, 0, 0)); glow = img.copy(); d, dg = ImageDraw.Draw(img), ImageDraw.Draw(glow); k = len(cache)
    y = CAP_Y - (len(lines) - 1) * 31
    for ln in lines:
        tw = f.getlength(' '.join(plain(x) for x in ln)); x = (N - tw) / 2
        for w in ln:
            key = w.startswith('*') and not stage; s = plain(w); c = KEYC[k % 4] if key else ((225, 225, 225) if stage else (255, 255, 255)); k += key
            dg.text((x, y), s, font=f, fill=c + (255,)); d.text((x, y), s, font=f, fill=c + (255,), stroke_width=2, stroke_fill=(0, 0, 0, 200))
            x += f.getlength(s + ' ')
        y += 62
    g = glow.filter(ImageFilter.GaussianBlur(12)); g2 = glow.filter(ImageFilter.GaussianBlur(4)); out = Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(g, g), g2), img)
    cache[text] = out; return out


def logo_frames(col=(255, 40, 40), dur=2.0):
    n = round(dur * FPS); fnt = ImageFont.truetype(LOGO, 110); out = []
    base = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(base).text((N / 2, N / 2), 'FEJI EDITS', font=fnt, anchor='mm', fill=col + (255,))
    glow = base.filter(ImageFilter.GaussianBlur(22)); glow2 = base.filter(ImageFilter.GaussianBlur(6)); core = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(core).text((N / 2, N / 2), 'FEJI EDITS', font=fnt, anchor='mm', fill=(255, 235, 235, 255))
    for j in range(n):
        u = j / n; s = 1.22 - 0.22 * (1 - (1 - min(1, u / 0.3)) ** 3); a = min(1, u / 0.15) * min(1, (1 - u) / 0.15)
        im = Image.new('RGBA', (N, N), (0, 0, 0, 255))
        for L in (glow, glow, glow, glow2, core):
            z = L.resize((int(N * s), int(N * s)), Image.BICUBIC); im.alpha_composite(z, (int((N - z.width) / 2), int((N - z.height) / 2)))
        f = np.asarray(im.convert('RGB')).astype(np.float32) * a
        if 0.3 < u < 0.42: f = np.roll(f, int(8 * np.sin(u * 90)), axis=1)      # tiny glitch shake
        out.append(f.astype(np.uint8))
    return out


def mood(f):                                     # darker, cooler, less saturated - the look of the big Mentalist accounts
    x = f.astype(np.float32); l = x.mean(axis=2, keepdims=True); x = l + (x - l) * 0.82
    sh = np.clip(1 - l / 140, 0, 1); x += sh * np.array([-6, 4, 10], np.float32); x *= 0.93
    return np.clip(x, 0, 255).astype(np.uint8)


def render(c, out):
    os.makedirs(os.path.dirname(out), exist_ok=True); m4.SAFE[:] = c.get('safe', (0.0, 1.0))
    body = out[:-4] + '_body.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{N}x{N}', '-r', str(FPS), '-i', '-', *venc(17), body], stdin=subprocess.PIPE)
    wm = Image.new('RGBA', (N, N), (0, 0, 0, 0)); ImageDraw.Draw(wm).text((N - 150, 1000), 'FEJI', font=ImageFont.truetype(LOGO, 32), fill=(255, 255, 255, 110))
    parts = [(p if isinstance(p[0], str) else (c['src'],) + tuple(p)) for p in c['parts']]
    vo, total = [], 0; last_i = len(parts) - 1
    for pi, (src, a, b, *fx_) in enumerate(parts):
        n = round((b - a) * FPS); CH = 240                                                         # load 8 s at a time (a 35 s part is ~3 GB)
        for c0 in range(0, n, CH):
            cn = min(CH, n - c0); fr = m4.clip(src, a + c0 / FPS, cn / FPS + 0.1, fps=FPS)[:cn]; cn = len(fr); cc = [0] + m4.cuts_in(fr) + [cn]
            for x, y in zip(cc, cc[1:]):
                bx = (fx_[0], 0.45, 0.3) if fx_ else m4.face(fr[(x + y) // 2]) or m4.face(fr[x]) or (0.5, 0.42, 0.3)
                g = c.get('wide_gamma', 0.66) if fx_ else m4.gamma_for(fr[(x + y) // 2], bx); g = max(g, c.get('min_gamma', 0.72))
                for j in range(x, y):
                    J = c0 + j; t = a + J / FPS; cap = next((k[2] for k in c['caps'] if k[0] <= t < k[1] and (k[3] if len(k) > 3 else c['src']) == src), None)
                    f = mood(m4.grade(m4.square(fr[j], bx[0], bx[1] + 0.06, 0.96, 1 + 0.04 * (j - x) / max(1, y - x)), g))
                    if pi == last_i and J >= n - 12: f = (f * ((n - J) / 12)).astype(np.uint8)            # soft fade into the logo
                    im = Image.fromarray(f).convert('RGBA'); im.alpha_composite(wm)
                    if cap: im.alpha_composite(caption(cap))
                    enc.stdin.write(np.asarray(im.convert('RGB')).tobytes())
            del fr
        y = m4.audio(src, a, n / FPS); y = m4.level(y, -15); e = 480; y[:e] *= np.linspace(0, 1, e)[:, None]; y[-e:] *= np.linspace(1, 0, e)[:, None]
        L = round((total + n) / FPS * SR) - round(total / FPS * SR); z = np.zeros((L, 2), np.float32); z[:min(L, len(y))] = y[:L]
        if pi == last_i: k = min(L, round(0.45 * SR)); z[-k:] *= np.linspace(1, 0, k)[:, None]
        vo.append(z); total += n
        print('part', pi, round(a, 1), round(b, 1), flush=True)
    lf = logo_frames(tuple(c.get('logo', (255, 40, 40))))
    for f in lf: enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait()
    voice = np.concatenate(vo); tot = (total + len(lf)) / FPS; Lt = round(tot * SR); mix = np.zeros((Lt, 2), np.float32); mix[:len(voice)] = voice[:Lt]
    hit = c.get('logo_sound')                                                                     # optional short sound under the logo
    if hit: s = m4.level(m4.audio(hit, 0, len(lf) / FPS), -20); i = round(total / FPS * SR); mix[i:i + len(s)] += s[:Lt - i]
    mix = np.where(np.abs(mix) > .7, np.sign(mix) * (.7 + .27 * np.tanh((np.abs(mix) - .7) / .27)), mix).astype(np.float32)
    wav = out[:-4] + '.f32'; mix.tofile(wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', body, '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-af', 'alimiter=limit=0.89:level=false', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(wav); os.remove(body); print(out, f'{tot:.1f}s', flush=True)

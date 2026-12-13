"""srt -> transcript (word@start-end lines, same format as words.py), with the subtitle offset fixed automatically.
The downloaded .srt files run 2-5 s off the voice. We find the shift that best lines the subtitle on/off pattern up with
the speech energy of the episode audio (cheap: 8 kHz mono, 0.1 s RMS), then spread each cue's words evenly over its time.
Times are approximate (cue level, not word level): good for finding scenes, re-check word times before captioning.
usage: python3 srt2tr.py <episode.mp4> <episode.srt> <out.txt>"""
import re, subprocess, sys, numpy as np

def cues(path):
    t = open(path, encoding='utf-8', errors='replace').read().replace('\r', '')
    out = []
    for b in re.split(r'\n\s*\n', t):
        m = re.search(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)', b)
        if not m: continue
        g = [int(x) for x in m.groups()]
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000; e = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        txt = ' '.join(b[m.end():].split('\n')).strip()
        txt = re.sub(r'<[^>]+>|\{[^}]+\}', '', txt); txt = re.sub(r'\([^)]*\)|\[[^\]]*\]', '', txt).strip()   # drop (siren wails) etc.
        txt = re.sub(r'^-\s*', '', txt).replace(' - ', ' ').strip()
        if txt and re.search(r'[A-Za-z]', txt): out.append((a, e, txt))
    return out

def speech(video, hop=0.1, sr=8000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vn', '-ac', '1', '-ar', str(sr), '-af', 'highpass=f=200,lowpass=f=3400',
                          '-f', 's16le', '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.int16).astype(np.float32); n = int(hop * sr); k = len(y) // n
    r = np.sqrt((y[:k * n].reshape(k, n) ** 2).mean(1) + 1e-9); r = np.log(r)
    return (r - np.median(r)) / (r.std() + 1e-9)

def best_shift(cs, sp, hop=0.1, lim=10.0):
    m = np.zeros(len(sp), np.float32)
    for a, e, _ in cs:
        i, j = int(a / hop), int(e / hop); m[max(0, i):min(len(m), j)] = 1
    m -= m.mean(); best = (-1e9, 0.0)
    for s in range(-int(lim / hop), int(lim / hop) + 1):          # shift s: true time = srt time + s*hop
        sc = float((np.roll(m, s) * sp).sum()); best = max(best, (sc, s * hop))
    return best[1]

def fit(cs, sp, hop=0.1, W=3000, lim=12.0):
    """the srt drifts (S3E23: 0 s at the start, -8.7 s at the end) -> best shift per 5-min window, then a robust line"""
    m = np.zeros(len(sp), np.float32)
    for a, e, _ in cs: m[max(0, int(a / hop)):min(len(m), int(e / hop))] = 1
    L = int(lim / hop); pts = []
    for st in range(L, len(sp) - W - L, W // 2):
        seg = sp[st:st + W]; best = max((float(((m[st - k:st - k + W] - m[st - k:st - k + W].mean()) * seg).sum()), k) for k in range(-L, L + 1))
        pts.append(((st + W / 2) * hop, best[1] * hop))
    x, y = np.array(pts).T; keep = np.ones(len(x), bool)
    for _ in range(4):
        A = np.polyfit(x[keep], y[keep], 1); keep = np.abs(np.polyval(A, x) - y) < 1.2
    return A, pts

def cap(w):
    return w.lower()

if __name__ == '__main__':
    video, srt, out = sys.argv[1:4]
    cs = cues(srt); sp = speech(video); A, _ = fit(cs, sp)
    with open(out, 'w') as f:
        for a, e, txt in cs:
            sh = lambda t: t + np.polyval(A, t); a, e = sh(a), sh(e); ws = txt.split(); d = (e - a) / len(ws)
            words = [cap(w) for w in ws]; words[0] = words[0][:1].upper() + words[0][1:]
            f.write(' '.join(f'{w}@{a + i * d:.2f}-{a + (i + 1) * d:.2f}' for i, w in enumerate(words)) + '\n')
    print(out, f'{len(cs)} cues, shift {np.polyval(A, 0):+.1f} s at start, {np.polyval(A, 2400):+.1f} s at 40 min')

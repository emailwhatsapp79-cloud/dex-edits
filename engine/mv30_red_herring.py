"""MV30 - S4E10 'red herring' (funny). Jane tells a fire station their dog can sense a killer's guilt; the dog jumps on a man,
Jane pulls a smoked kipper out of his pocket - then the man turns out to be the paramedic who saved Jane, and Jane was really
watching someone else's relief. Captions built from the whisper words (S4E10 has no audio gaps). Pieces <11 s (copyright).
TikTok: cold open on 'smoked kipper, also known as red herring'. YouTube (<=59 s): no cold open, tighter pieces."""
import re, sys, movie5
V = '/home/dex/Downloads/Movies edit/The mentalist/Season 4/The Mentalist-S4E10-720P.mp4'
TR = '/home/dex/Downloads/Movies edit/transcripts/S4E10.txt'
KEY = {'sixth': 1, 'sense.': 1, "killer's": 1, 'guilt.': 1, 'kipper,': 1, 'red': 1, 'herring.': 1, 'paramedic': 1, 'relief': 1, 'crap.': 1, 'smelled': 1}
FIX = {'Hoserheel': 'Hoser', 'Dather': 'Gather', 'May': 'Do'}
SKIP = (866.0, 871.0)                                   # 'go get the car' - not sure what he says over the dog: no caption there
def caps():
    out = []
    for line in open(TR):
        ws = [(FIX.get(w, w), float(a), float(b)) for w, a, b in re.findall(r'(\S+)@([\d.]+)-([\d.]+)', line)]
        if not ws or not (810 < ws[0][1] < 911) or SKIP[0] - 0.5 <= ws[0][1] < SKIP[1]: continue
        n = -(-len(ws) // 6); k = -(-len(ws) // n)          # balanced chunks of <= 6 words (no lone word left over)
        for i in range(0, len(ws), k):
            ch = ws[i:i + k]; t = ' '.join(('*' + w.upper() + '*') if w.lower() in KEY else w.upper() for w, _, _ in ch)
            out.append((ch[0][1], ch[-1][2] + 0.15, t.replace('DO I?', 'MAY I?')))
    out.append((866.0, 871.0, '~the dog goes straight for him'))
    return sorted(out)
TT = [(874.2, 878.4), (812.3, 823.0), (824.2, 833.0), (853.5, 863.3), (863.3, 873.0), (873.0, 880.6), (891.0, 897.0), (899.6, 910.0)]
YT = [(815.1, 823.0), (824.2, 828.7), (859.3, 863.3), (863.3, 873.0), (873.0, 880.6), (891.0, 897.0), (899.6, 910.0)]
yt = 'yt' in sys.argv
CFG = dict(name='mv30', src=V, parts=YT if yt else TT, caps=caps())
if __name__ == '__main__':
    if 'show' in sys.argv:
        for c in CFG['caps']: print(f'{c[0]:.1f}-{c[1]:.1f} {c[2]}')
        print('length', round(sum(b - a for a, b in CFG['parts']) + 2, 1)); sys.exit()
    movie5.render(CFG, f'/dev/shm/dog/out/mv30_{"yt" if yt else "tt"}.mp4')

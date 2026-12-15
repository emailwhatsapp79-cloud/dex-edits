"""MV31 - S4E15 'dinner bet' (fun). Jane reads which man had the affair; she bets him dinner she can make him confess right now,
walks over and does Jane's own trick on him - he confesses in 45 s and Jane is 'suddenly hungry'. Captions from the whisper words
(S4E15 has no audio gaps). Pieces <11 s (copyright). TikTok: cold open on the confession. YouTube (<=59 s): no cold open."""
import re, sys, movie5
V = '/home/dex/Downloads/Movies edit/The mentalist/Season 4/The Mentalist-S4E15-720P.mp4'
TR = '/home/dex/Downloads/Movies edit/transcripts/S4E15.txt'
KEY = {'dinner': 1, 'confess': 1, 'affair': 1, 'hungry.': 1, 'bet.': 1, 'anyone.': 1}
FIX = {'Bette.': 'bet.', 'Bette': 'bet'}
OWN = {1226.8: [(1226.8, 1232.4, 'SO THERE\'S THIS GREAT LITTLE PLACE DOWNTOWN...')]}   # whisper garbled this line
def caps():
    out = []
    for line in open(TR):
        ws = [(FIX.get(w, w), float(a), float(b)) for w, a, b in re.findall(r'(\S+)@([\d.]+)-([\d.]+)', line)]
        if not ws or not (1146 < ws[0][1] < 1236): continue
        k0 = round(ws[0][1], 1)
        if k0 in OWN: out += OWN[k0]; continue
        n = -(-len(ws) // 6); k = -(-len(ws) // n)
        for i in range(0, len(ws), k):
            ch = ws[i:i + k]; t = ' '.join(('*' + w.upper() + '*') if w.lower() in KEY else w.upper() for w, _, _ in ch)
            out.append((ch[0][1], ch[-1][2] + 0.15, t))
    out = [(a, b, t.replace('NO, *BET.*', 'NO *BET.*')) for a, b, t in out if not (1225 < a < 1226.5 or 1230 < a < 1232 or a > 1235)]
    return sorted(out)
TT = [(1222.0, 1224.0), (1149.6, 1157.0), (1158.4, 1166.7), (1166.8, 1174.0), (1177.6, 1186.0), (1186.0, 1195.2),
      (1195.3, 1202.2), (1203.0, 1208.6), (1216.8, 1224.0), (1225.4, 1235.2)]
YT = [(1158.4, 1166.7), (1166.8, 1174.0), (1180.3, 1186.0), (1186.0, 1195.2), (1195.3, 1202.2), (1216.8, 1224.0), (1225.4, 1235.2)]
yt = 'yt' in sys.argv
CFG = dict(name='mv31', src=V, parts=YT if yt else TT, caps=caps())
if __name__ == '__main__':
    if 'show' in sys.argv:
        for c in CFG['caps']: print(f'{c[0]:.1f}-{c[1]:.1f} {c[2]}')
        print('length', round(sum(b - a for a, b in CFG['parts']) + 2, 1)); sys.exit()
    movie5.render(CFG, f'/dev/shm/bet/out/mv31_{"yt" if yt else "tt"}.mp4')

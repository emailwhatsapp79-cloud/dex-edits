"""EC - off-season overtakes (Sat 12 Dec). python3 edit_ec_offseason_sat.py <colapinto_triple|leclerc_vegas|lindblad_start>
Source: F1 'Every 2026 Driver's Best Overtake in F1' (XIEE94Lkl_Q), whisper word times. Unbroken runs stay under ~9 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master
S = os.environ.get('SCRATCH', '/tmp'); SRC = os.environ['SRC']
T = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets', 'songs', 'trend')
V = glob.glob(os.path.join(SRC, '**', '*XIEE94Lkl_Q*.mp4'), recursive=True)[0]
F = {f'x{x}': (V, f'crop=1080:1080:{x}:0') for x in range(0, 841, 20)}
v = lambda x, a, b, words, pic=None: dict(type='voice', k=f'x{x}', a=a, b=b, words=words, **({'pic': (f'x{x}', pic)} if pic else {}))
EDITS = dict(
    colapinto_triple=dict(song='vortexsonico_hxi.mp3', drop=26.35, title="SPA 2026|COLAPINTO'S TRIPLE OVERTAKE", segs=[
        v(420, 206.7, 210.4, [(206.78, 'LOOK AT THAT, THREE WIDE!'), (208.66, 'UNBELIEVABLE!')]),
        v(300, 210.4, 216.6, [(210.48, 'COLAPINTO HAS GOT PAST'), (212.94, 'GASLY AND LAWSON'), (214.84, 'THAT WAS ABSOLUTELY EPIC')]),
        v(420, 217.6, 224.9, [(217.64, 'BRING ME A REPLAY OF THAT'), (219.6, 'THAT WENT TO ABOUT'), (221.72, '15 OUT OF 10'), (223.38, 'FOR A TRIPLE OVERTAKE')]),
        v(420, 225.5, 229.0, [(225.56, 'HERE IT IS, COLAPINTO'), (227.14, 'GASLY, THE RACING BULLS')]),
        v(420, 236.2, 240.4, [(236.2, 'LOOK AT THAT'), (236.9, 'COLAPINTO GOES THROUGH'), (238.64, 'AND TAKES THE INSIDE LINE')])],
        outro=[('x420', 209.0), ('x300', 213.5), ('x420', 238.0), ('x420', 222.0), ('x420', 209.5, 0.6)]),
    leclerc_vegas=dict(song='rave_dxrk.mp3', drop=32.02, title="LAS VEGAS|LECLERC'S LAST-LAP MOVE FOR P2", segs=[
        v(200, 393.5, 396.9, [(393.52, 'THE LAST REAL CORNER'), (395.0, 'ON THE RACETRACK')]),
        v(420, 397.4, 403.6, [(397.48, 'FLAT TO THE FLOOR'), (399.96, "LECLERC'S GOING FOR IT"), (401.12, 'TO THE INSIDE')]),
        v(200, 403.6, 406.4, [(403.68, 'WHAT A MOVE!'), (405.7, 'ABSOLUTELY BRILLIANT')]),
        v(420, 406.9, 413.0, [(406.96, 'THE LAST REAL CHANCE'), (409.54, 'TO MAKE THE PASS'), (410.78, 'CHARLES LECLERC'), (412.26, 'TAKES SECOND PLACE')]),
        v(420, 413.2, 418.5, [(413.3, 'A BOLD AND BRILLIANT MOVE'), (415.54, 'ON THE LAST LAP')]),
        v(420, 419.0, 423.0, [(419.1, "THAT'S ENTERTAINMENT"), (420.38, 'ON THE STREETS OF LAS VEGAS')])],
        outro=[('x200', 401.5), ('x420', 404.5), ('x420', 410.0), ('x420', 416.5), ('x200', 402.0, 0.6)]),
    lindblad_start=dict(song='metamorphosis_interworld.mp3', drop=54.91, title='LINDBLAD|THE ROOKIE WHO WENT ROUND NORRIS AND HAMILTON', segs=[
        v(420, 434.5, 440.0, [(434.56, 'WHAT A SUPERB GETAWAY'), (437.56, 'FOR ARVID LINDBLAD'), (439.06, "WHO'S INTO 4TH")]),
        v(420, 440.9, 444.8, [(440.98, 'UNBELIEVABLE!'), (442.48, "IF ANYONE DIDN'T KNOW HIS NAME"), (444.32, 'THEY DO NOW')]),
        v(420, 445.5, 452.6, [(445.56, 'THERE IS ARVID LINDBLAD'), (449.16, 'GOING AROUND LANDO NORRIS'), (451.66, 'AROUND LEWIS HAMILTON')]),
        v(420, 457.6, 464.4, [(457.68, "I KNOW I'M THE YOUNG KID"), (460.9, 'THE ROOKIE'), (461.88, "BUT WHEN I'M IN THE CAR"), (463.5, "I'M A FIERCE COMPETITOR")]),
        v(420, 472.2, 480.2, [(472.2, 'TALKING ABOUT LEWIS'), (473.06, 'I GREW UP WATCHING HIM ON TV'), (475.0, 'HE WAS ONE OF THE REASONS'), (476.86, 'I FELL IN LOVE WITH THE SPORT'), (478.16, 'TO BATTLE HIM WAS REALLY COOL')])],
        outro=[('x420', 449.5), ('x420', 437.5), ('x420', 451.0), ('x420', 446.5), ('x420', 450.5, 0.6)]),
)
if __name__ == '__main__':
    n = sys.argv[1]; e = EDITS[n]; L = sum(s['b'] - s['a'] for s in e['segs'])
    c = dict(name='os_' + n, files=F, song=os.path.join(T, e['song']), song_in=e['drop'] - L, title=e['title'], banner_in=0.2, segments=e['segs'] + [dict(type='outro', shots=e['outro'])])
    out, total = master.render(dict(c, fps=25), S, os.path.join(S, 'out', f'ec_{n}.mp4')); print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

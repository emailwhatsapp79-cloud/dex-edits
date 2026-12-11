"""ED - off-season (Sun 13 Dec). python3 edit_ed_offseason_sun.py <norris_monza|russell_sakhir|marquez_back>
Source: F1 'Every 2026 Driver's Best Overtake in F1' (XIEE94Lkl_Q), whisper word times. Unbroken runs stay under ~9 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master
S = os.environ.get('SCRATCH', '/tmp'); SRC = os.environ['SRC']
T = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets', 'songs', 'trend')
V = glob.glob(os.path.join(SRC, '**', '*XIEE94Lkl_Q*.mp4'), recursive=True)[0]
F = {f'x{x}': (V, f'crop=1080:1080:{x}:0') for x in range(0, 841, 20)}
M = glob.glob(os.path.join(SRC, '**', '*kPQdqLP_yzo*.mp4'), recursive=True)[0]
F.update({f'm{x}': (M, f'crop=1080:1080:{x}:0') for x in range(0, 841, 20)})
v = lambda x, a, b, words, pic=None, p='x': dict(type='voice', k=f'{p}{x}', a=a, b=b, words=words, **({'pic': (f'{p}{x}', pic)} if pic else {}))
EDITS = dict(
    norris_monza=dict(song='neon_blade_moondeity.mp3', drop=24.85, title='MONZA 2021|NORRIS ON THE GRASS, PAST LECLERC', segs=[
        v(420, 489.1, 496.1, [(489.1, 'BRILLIANT MOVE FROM LANDO NORRIS'), (491.78, "WHO'S AHEAD OF CHARLES"), (493.8, "IT'S McLAREN 1-2 AT MONZA")]),
        v(420, 497.1, 503.6, [(497.1, 'NORRIS IS COMPLETELY FEARLESS'), (499.2, 'HE WAS ON THE GRASS AT ONE POINT'), (502.16, 'ABSOLUTE ATTACK')]),
        v(420, 504.2, 509.1, [(504.2, 'McLAREN WINNING OUT'), (506.4, 'AS NORRIS GETS PAST LECLERC')]),
        v(420, 509.6, 515.5, [(509.58, 'FANS HERE WITH SIGNS'), (510.96, "'LANDO, YOU'RE IN OUR HEARTS'"), (513.12, 'THE FANS ARE LOVING THIS')])],
        outro=[('x420', 507.5), ('x420', 495.5), ('x420', 503.0), ('x420', 511.0), ('x420', 508.0, 0.6)]),
    russell_sakhir=dict(song='rave_dxrk.mp3', drop=32.02, title='SAKHIR 2020|RUSSELL\'S FIRST RACE FOR MERCEDES', segs=[
        v(200, 627.2, 632.8, [(627.24, 'THERE GOES GEORGE RUSSELL'), (629.22, 'BOTTAS GOES A LITTLE WIDE')]),
        v(420, 637.3, 640.8, [(637.3, "HE'S GOT THE INSIDE LINE"), (639.2, 'AND GOES PAST HIS TEAMMATE')]),
        v(200, 640.9, 646.9, [(640.88, 'RUSSELL OVERTAKES BOTTAS'), (644.3, 'THAT WAS COMMITTED'), (645.62, 'IT WAS BRAVE, IT WAS BRILLIANT')]),
        v(420, 647.0, 654.3, [(647.04, 'HE\'S WEARING RACING BOOTS'), (649.46, 'A SIZE TOO SMALL FOR HIM'), (651.22, 'TO SQUEEZE INTO THAT MERCEDES')]),
        v(420, 656.7, 663.3, [(656.72, 'WHEN HE MAKES UP HIS MIND'), (658.14, 'THIS IS JUST BRILLIANT'), (660.94, "HOW'S THAT FOR YOUR FIRST RACE"), (662.4, 'FOR MERCEDES?')])],
        outro=[('x420', 639.5), ('x200', 643.0), ('x420', 663.0), ('x420', 651.0), ('x420', 640.0, 0.6)]),
    marquez_back=dict(song='close_eyes_dvrst.mp3', drop=40.02, title='MOTOGP 2026|MARC MARQUEZ: CRASH, INJURY, COMEBACK', segs=[
        v(420, 129.8, 131.4, [(129.88, 'MARQUEZ HAS COME DOWN!')], p='m'),
        v(420, 157.8, 163.0, [(157.84, 'MARQUEZ HAS DUMPED IT AGAIN'), (161.1, 'INJURY PROBLEMS ONCE AGAIN')], p='m'),
        v(420, 163.9, 167.7, [(163.9, "WE'LL BE MISSING"), (164.62, 'THE REIGNING WORLD CHAMPION')], p='m'),
        v(420, 249.3, 252.2, [(249.3, 'THE BATTLE WE HAVE BEEN WAITING FOR')], p='m'),
        v(420, 253.3, 261.3, [(253.38, 'MARC MARQUEZ'), (254.38, 'HAS HAD A BLAST ONCE AGAIN'), (257.6, 'HE WINS IN HUNGARY'), (259.56, 'WHAT A RETURN TO ACTION')], p='m'),
        v(420, 268.8, 271.4, [(268.84, "HERE'S HIS MOVE ONCE AGAIN")], p='m'),
        v(420, 272.5, 278.4, [(272.52, "WE'RE LOOKING AT THE 93 MAGICIAN"), (275.88, 'BACK-TO-BACK WINS IN 2026')], p='m')],
        outro=[('m420', 252.0), ('m420', 270.5), ('m420', 258.0), ('m420', 276.0), ('m420', 271.0, 0.6)]),
)
if __name__ == '__main__':
    n = sys.argv[1]; e = EDITS[n]; L = sum(s['b'] - s['a'] for s in e['segs'])
    c = dict(name='os_' + n, files=F, song=os.path.join(T, e['song']), song_in=e['drop'] - L, title=e['title'], banner_in=0.2, segments=e['segs'] + [dict(type='outro', shots=e['outro'])])
    out, total = master.render(dict(c, fps=25), S, os.path.join(S, 'out', f'ed_{n}.mp4')); print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

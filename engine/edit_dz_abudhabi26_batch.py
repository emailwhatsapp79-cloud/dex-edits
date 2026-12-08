"""DZ - Abu Dhabi 2026 race stories (Mon 7 Dec batch). python3 edit_dz_abudhabi26_batch.py <max_antonelli|russell_dive|pit_stop|norris_200>
Source: F1 'Race Highlights | 2026 Abu Dhabi GP' (gYVEQWkpIMA), whisper word times. Unbroken runs stay under ~9 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import master
S = os.environ.get('SCRATCH', '/tmp'); SRC = os.environ['SRC']
T = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets', 'songs', 'trend')
V = glob.glob(os.path.join(SRC, '**', '*gYVEQWkpIMA*.mp4'), recursive=True)[0]
F = {f'x{x}': (V, f'crop=1080:1080:{x}:0') for x in range(300, 841, 20)}
v = lambda x, a, b, words, pic=None: dict(type='voice', k=f'x{x}', a=a, b=b, words=words, **({'pic': (f'x{x}', pic)} if pic else {}))
R = glob.glob(os.path.join(SRC, '**', '*LRkncdPXkcw].mp4'), recursive=True); R = R[0] if R else V      # 'Drivers React After The Race'
F.update({f'm{x}': (R, f'crop=1080:1080:{x}:0') for x in range(0, 841, 10)})
w = lambda x, a, b, words, pic=None: dict(type='voice', k=f'm{x}', a=a, b=b, words=words, **({'pic': pic} if pic else {}))
EDITS = dict(
    max_antonelli=dict(song='close_eyes_dvrst.mp3', drop=40.02, title='ABU DHABI GP|MAX VS ANTONELLI, 3 PASSES IN ONE LAP', segs=[
        v(620, 326.4, 332.3, [(326.48, 'MAX VERSTAPPEN TO THE INSIDE'), (327.96, 'OF KIMI ANTONELLI'), (329.74, 'VERSTAPPEN TO THIRD PLACE')]),
        v(520, 337.8, 345.0, [(337.88, 'ANTONELLI WILL WANT IT BACK'), (339.24, 'IMMEDIATELY'), (342.3, 'UP TO 200 MILES PER HOUR'), (344.1, 'AND BACK AHEAD!')]),
        v(420, 350.6, 355.95, [(350.68, 'CAN VERSTAPPEN COME BACK?'), (352.84, 'HERE WE GO'), (353.6, 'TO THE INSIDE'), (355.26, "HE'S GOT THE PLACE")]),
        v(480, 356.6, 359.8, [(356.7, 'TURN 12 BELONGS TO'), (358.86, 'MAX VERSTAPPEN')], 358.9)],
        outro=[('x500', 334.0), ('x620', 323.1), ('x480', 345.0), ('x420', 352.9), ('x440', 311.0, 0.6)]),
    russell_dive=dict(song='neon_blade_moondeity.mp3', drop=24.85, title='ABU DHABI GP|RUSSELL SENDS IT ON HADJAR', segs=[
        v(420, 150.0, 151.75, [(150.08, "HE'S CLOSING, HE'S CLOSING")]),
        v(560, 154.3, 161.95, [(154.36, 'LATE DIVE BOMB MOVE'), (155.76, 'TO THE INSIDE'), (156.78, 'LOCK UP, MAKES THE CORNER'), (158.36, 'CAN HE STAY AHEAD?'), (160.48, 'WELL OFF THE ROAD GOES HADJAR')]),
        v(480, 169.1, 172.75, [(169.16, 'NOW HE TRIES THE INSIDE LINE'), (171.1, "HADJAR WON'T GIVE IT UP")]),
        v(420, 183.95, 186.95, [(184.02, 'ROOM FOR RUSSELL THIS TIME'), (185.94, 'HE GETS THE APEX FIRST')]),
        v(640, 187.7, 191.95, [(187.76, 'HADJAR IS PASSED'), (189.1, 'BY GEORGE RUSSELL'), (190.1, 'WHO MOVES UP TO FIFTH')])],
        outro=[('x560', 161.0), ('x520', 174.0), ('x420', 183.0), ('x480', 170.0), ('x480', 190.0, 0.6)]),
    pit_stop=dict(song='rave_dxrk.mp3', drop=32.02, title='ABU DHABI GP|ONE PIT STOP CHANGED THE RACE', segs=[
        v(500, 119.7, 124.4, [(119.78, "ANTONELLI'S IN"), (120.7, "AND HADJAR'S IN JUST BEHIND"), (122.74, "IT'S GOING TO COMPROMISE HIM")]),
        v(480, 124.45, 128.95, [(124.54, 'THAT COULD CHANGE EVERYTHING'), (126.22, 'HE HAD TO WAIT'), (127.36, 'BECAUSE OF THE PIT BOXES')]),
        v(520, 136.45, 138.65, [(136.5, 'LOOK OUT THE WINDOW'), (137.48, 'WHERE IS MAX VERSTAPPEN?')], 139.6),
        v(520, 142.5, 148.4, [(142.58, "HERE'S ANTONELLI"), (143.66, 'WE WAIT FOR THE REVEAL'), (146.06, 'MAX VERSTAPPEN'), (146.98, 'GETS THE NET LEAD')])],
        outro=[('x560', 128.0), ('x560', 126.0), ('x440', 123.5), ('x620', 324.0), ('x440', 311.0, 0.6)]),
    norris_200=dict(song='vortexsonico_hxi.mp3', drop=26.35, title='ABU DHABI GP|NORRIS LOST 2 PLACES IN 2 LAPS', segs=[
        v(420, 384.6, 389.9, [(384.66, 'NORRIS NEEDS THIS BACK'), (385.78, 'HE NEEDS IT BACK NOW'), (388.44, 'CAN HE GET IT BACK?')]),
        v(440, 394.2, 399.95, [(394.26, 'AROUND THE OUTSIDE INTO TURN 9'), (396.74, 'THAT WAS LATE ON THE BRAKES'), (398.3, 'CAN NORRIS COME BACK?'), (399.6, 'NO!')]),
        v(440, 400.35, 402.5, [(400.42, 'HOW DID VERSTAPPEN'), (401.58, 'SLOW THAT DOWN?')]),
        v(480, 412.05, 418.95, [(412.1, "NORRIS CAN'T GO LATE ON THE BRAKES"), (414.28, 'ANTONELLI DOES!'), (416.24, 'A SPECTACULAR END'), (417.76, 'TO THE GRAND PRIX')])],
        outro=[('x420', 383.9), ('x480', 394.0), ('x520', 406.3), ('x480', 417.7), ('x440', 399.0, 0.6)]),
    max_russell=dict(song='rave_dxrk.mp3', drop=32.02, title='ABU DHABI GP|MAX GETS RUSSELL WITH SPARKS FLYING', segs=[
        v(440, 306.88, 308.55, [(306.93, 'TRYING TO GO THE LONG WAY ROUND')]),
        v(480, 312.15, 319.95, [(312.2, 'CAN HE USE THE POWER?'), (313.46, 'YES HE CAN!'), (314.44, 'INSIDE LINE'), (315.44, 'ANOTHER MOVE INTO TURN 12'), (318.08, 'VERSTAPPEN UP TO FOURTH')])],
        outro=[('x440', 311.0), ('x480', 313.2), ('x560', 319.0), ('x620', 324.0), ('x440', 310.9, 0.6)]),
    antonelli_onboard=dict(song='neon_blade_moondeity.mp3', drop=24.85, title='ABU DHABI GP|ONBOARD: ANTONELLI HUNTS DOWN MAX', segs=[
        v(420, 233.05, 239.0, [(233.1, "HERE'S THE CHANCE"), (234.12, 'FOR THE WORLD CHAMPION'), (235.5, 'KIMI ANTONELLI'), (236.58, 'FORCING A DEFENSIVE SHAPE'), (237.98, 'FROM MAX VERSTAPPEN')]),
        v(420, 246.1, 249.95, [(246.16, 'LOOKING FOR THIRD PLACE'), (247.88, 'THAT COULD TURN INTO VICTORY')]),
        v(420, 250.2, 256.2, [(250.26, 'AND THE MERCEDES'), (251.04, 'IS MOVING AHEAD'), (252.22, 'KIMI ANTONELLI'), (253.86, 'GETS PAST MAX VERSTAPPEN')])],
        outro=[('x480', 261.0), ('x420', 239.5), ('x520', 253.6), ('x420', 248.8), ('x480', 261.0, 0.6)]),
    max_gp=dict(song='another_love_tom_odell.mp3', drop=103.62, title='MAX AFTER ABU DHABI|HIS FINAL RACE WITH GP', segs=[
        w(720, 4.8, 7.5, [(5.24, "KNOWING THAT IT'S"), (6.3, 'MY FINAL RACE WITH GP')]),
        w(720, 13.8, 15.5, [(13.86, "I'M NORMALLY NOT EMOTIONAL")], ('m720', 24.0)),
        w(720, 20.15, 23.15, [(20.2, 'BUT I PROMISED MY FAMILY')]),
        w(720, 23.15, 25.3, [(23.2, 'I WAS GOING TO WIN THE RACE'), (24.5, 'THIS WEEKEND FOR THEM')], ('x560', 432.4)),
        w(150, 61.2, 64.6, [(61.28, 'WE NEVER GIVE UP'), (62.28, 'WE KEEP PUSHING EACH OTHER')], ('m150', 57.6)),
        w(720, 65.3, 71.05, [(65.56, 'WE END UP WINNING'), (66.62, 'OUR FIRST RACE TOGETHER'), (67.52, 'AND THE LAST ONE'), (69.42, "IT'S PERFECT"), (70.24, "IT'S A PERFECT ENDING")])],
        calm=[('m150', 60.2, 2.4), ('x300', 454.4, 2.2), ('m690', 18.2, 2.4), ('m760', 62.3, 2.2), ('m230', 14.4, 3.4)]),
)
if __name__ == '__main__':
    n = sys.argv[1]; e = EDITS[n]; L = sum(s['b'] - s['a'] for s in e['segs'])
    c = dict(name='ad26_' + n, files=F, song=os.path.join(T, e['song']), song_in=e['drop'] - L, title=e['title'], banner_in=0.2, segments=e['segs'] + [dict(type='outro', calm=True, shots=e['calm']) if 'calm' in e else dict(type='outro', shots=e['outro'])])
    out, total = master.render(dict(c, fps=25), S, os.path.join(S, 'out', f'dz_{n}.mp4')); print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

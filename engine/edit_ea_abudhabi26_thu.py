"""EA - Abu Dhabi 2026, the last unused moments (Thu 10 Dec). python3 edit_ea_abudhabi26_thu.py <gasly_lindblad|norris_defend|piastri_toast>
Same sources and helpers as edit_dz_abudhabi26_batch.py (race highlights gYVEQWkpIMA + 'Drivers React' LRkncdPXkcw), whisper word times."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edit_dz_abudhabi26_batch as dz, master
F, v, w, T, S = dz.F, dz.v, dz.w, dz.T, dz.S
EDITS = dict(
    gasly_lindblad=dict(song='close_eyes_dvrst.mp3', drop=40.02, title='ABU DHABI GP|GASLY VS LINDBLAD, WHOSE FAULT?', segs=[
        v(420, 84.4, 88.0, [(84.46, 'ANOTHER RETIREMENT'), (86.24, 'LINDBLAD, REAR AXLE BENT')]),
        v(420, 89.6, 94.0, [(89.7, 'GASLY WELL OFF THE ROAD'), (91.88, 'CONTACT!')]),
        v(420, 94.4, 101.3, [(94.52, 'OH, CLUMSY, CLUMSY'), (96.38, 'FIVE SECONDS FOR GASLY'), (98.64, 'IN HIS 200TH GRAND PRIX START')]),
        w(680, 728.0, 733.9, [(728.06, "I DON'T KNOW"), (729.6, 'I GUESS PIERRE JUST'), (730.58, 'MISREAD THE SITUATION')]),
        w(420, 734.5, 736.6, [(734.62, 'I LEFT HIM'), (735.06, 'ENOUGH ROOM')]),
        w(420, 739.8, 743.2, [(739.92, "WASN'T REALLY MUCH"), (742.52, 'I COULD HAVE DONE')])],
        outro=[('m420', 734.0), ('x420', 98.0), ('m420', 736.8), ('x420', 85.0), ('m680', 731.0, 0.6)]),
    norris_defend=dict(song='neon_blade_moondeity.mp3', drop=24.85, title="ABU DHABI GP|NORRIS COULDN'T HOLD OFF MAX", segs=[
        v(420, 372.1, 379.4, [(372.2, 'LANDO NORRIS TRYING TO'), (373.56, 'HANG ON TO SECOND PLACE'), (376.88, "I DON'T THINK LANDO IS GOING"), (378.0, 'TO BE ABLE TO DEFEND'), (379.24, "HE WON'T")]),
        v(520, 380.2, 383.8, [(380.3, 'THROUGH GOES'), (381.08, 'MAX VERSTAPPEN'), (382.46, 'UP TO SECOND PLACE')])],
        outro=[('x420', 374.0), ('x520', 381.2), ('x420', 375.0), ('x520', 382.6), ('x520', 380.6, 0.6)]),
    piastri_toast=dict(song='metamorphosis_interworld.mp3', drop=54.91, title='ABU DHABI GP|PIASTRI LOST THE WIN ONE LAP FROM HOME', segs=[
        v(480, 363.1, 369.4, [(363.18, 'THE FAVOUR IS RETURNED'), (365.2, 'OSCAR PIASTRI TAKES THE LEAD'), (367.76, 'LAP 52 OF 58')]),
        v(420, 421.4, 424.35, [(421.42, 'CAN VERSTAPPEN GET THERE?'), (423.04, 'ALL THE WAY TO THE END')]),
        v(480, 424.9, 433.0, [(424.92, 'MAX DIVING TO THE INSIDE'), (427.3, 'AND HE ELBOWS PIASTRI'), (428.66, 'OUT OF THE WAY'), (430.08, 'MAX TAKES THE LEAD')]),
        w(700, 78.2, 80.2, [(78.32, 'I WOULD HAVE LOVED'), (79.22, 'TO HANG ONTO THE WIN')]),
        w(700, 87.3, 93.4, [(87.3, 'I PROBABLY WOULD HAVE DONE'), (89.16, 'A FEW THINGS DIFFERENTLY'), (90.62, 'BUT THE NEXT LAP'), (92.44, "I'D HAVE BEEN TOAST ANYWAY")])],
        outro=[('x480', 429.0), ('x480', 431.0), ('x420', 434.0), ('x480', 433.5), ('m700', 84.0, 0.6)]),
)
if __name__ == '__main__':
    n = sys.argv[1]; e = EDITS[n]; L = sum(s['b'] - s['a'] for s in e['segs'])
    c = dict(name='ad26_' + n, files=F, song=os.path.join(T, e['song']), song_in=e['drop'] - L, title=e['title'], banner_in=0.2, segments=e['segs'] + [dict(type='outro', shots=e['outro'])])
    out, total = master.render(dict(c, fps=25), S, os.path.join(S, 'out', f'ea_{n}.mp4')); print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

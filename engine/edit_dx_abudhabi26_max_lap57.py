"""DX - F1 ABU DHABI 2026 RACE (Sun 6 Dec, fresh): Max passes Norris, dives inside Piastri on lap 57 of 58 and wins the finale -
'Grand Prix victory for GP and Max Verstappen for the last time'. Win 76.
Source: F1 'Race Highlights | 2026 Abu Dhabi GP' (gYVEQWkpIMA). Song: METAMORPHOSIS (drop on the outro)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
import master
S = os.environ.get('SCRATCH', '/tmp'); SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
V = glob.glob(os.path.join(SRC, '**', '*gYVEQWkpIMA*.mp4'), recursive=True)[0]
F = {k: (V, f'crop=1080:1080:{x}:0') for k, x in dict(r=560, h=300, t=800, s=640).items()}
CFG = dict(name='abudhabi26_max_lap57', files=F, song=os.path.join(ASSETS, 'songs', 'trend', 'metamorphosis_interworld.mp3'),
           song_in=54.91 - 26.3, title='ABU DHABI GP|MAX WON IT WITH ONE LAP TO GO', banner_in=0.2,
           segments=[dict(type='voice', k='r', a=380.1, b=384.6, words=[(380.3, 'THROUGH GOES MAX VERSTAPPEN'), (382.46, 'UP TO SECOND PLACE')]),
                     dict(type='voice', k='r', a=422.95, b=429.35, words=[(423.04, "IT'S GOING ALL THE WAY"), (424.0, 'TO THE END'), (424.92, 'VERSTAPPEN DIVING TO THE INSIDE'), (427.3, 'AND HE ELBOWS PIASTRI'), (428.66, 'OUT OF THE WAY')]),
                     dict(type='voice', k='r', a=430.05, b=434.35, pic=('r', 431.5), words=[(430.08, 'MAX VERSTAPPEN'), (431.38, 'TAKES THE LEAD'), (432.74, 'ON THE PENULTIMATE LAP')]),
                     dict(type='voice', k='r', a=440.25, b=445.95, words=[(440.32, 'IT WILL BE WIN NUMBER 76'), (442.68, 'FOR VERSTAPPEN'), (443.48, 'WHO JUST REFUSED TO LOSE')]),
                     dict(type='voice', k='r', a=448.85, b=454.25, pic=('r', 450.6), words=[(448.9, 'GRAND PRIX VICTORY'), (450.22, 'FOR GP AND MAX VERSTAPPEN'), (453.1, 'FOR THE LAST TIME')]),
                     dict(type='outro', shots=[('r', 383.7), ('t', 475.0), ('r', 434.0), ('s', 474.5), ('h', 465.1, 0.6)])])
if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dx_abudhabi26_max_lap57_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

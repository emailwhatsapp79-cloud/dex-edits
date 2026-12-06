"""DY - F1 ABU DHABI 2026 LAP 1: Hadjar starts from his first pole, Antonelli steals the lead, Hadjar dives back down the inside, then
tries around the outside - Antonelli keeps it. Source: gYVEQWkpIMA (word times from whisper). Song: VORTEXSONICO (drop on the outro)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
import master
S = os.environ.get('SCRATCH', '/tmp'); SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
V = glob.glob(os.path.join(SRC, '**', '*gYVEQWkpIMA*.mp4'), recursive=True)[0]
F = {k: (V, f'crop=1080:1080:{x}:0') for k, x in dict(a=500, b=420, c=600, e=480).items()}
CFG = dict(name='abudhabi26_lap1', files=F, song=os.path.join(ASSETS, 'songs', 'trend', 'vortexsonico_hxi.mp3'),
           song_in=26.35 - 25.3, title='ABU DHABI GP LAP 1|HADJAR VS ANTONELLI FOR THE LEAD', banner_in=0.2,
           segments=[dict(type='voice', k='a', a=2.5, b=7.9, words=[(2.58, 'AND IT IS GO!'), (4.6, 'ANTONELLI TO THE RACE LEAD!')]),
                     dict(type='voice', k='b', a=9.7, b=11.5, words=[(9.8, 'HADJAR DID NOT GET THE LAUNCH')]),
                     dict(type='voice', k='c', a=38.8, b=46.7, words=[(38.84, "HE'S TAKING IT BACK"), (40.04, "HE'S GOING TO THE INSIDE!"), (41.96, 'HADJAR WANTS HIS MOMENT!'), (43.66, 'ANTONELLI WILL NOT GIVE IT UP!'), (45.76, 'ANTONELLI HANGS ON')]),
                     dict(type='voice', k='e', a=52.45, b=55.2, pic=('e', 55.9), words=[(52.54, 'THIS IS A BRAWL!'), (53.86, 'A BRILLIANT BATTLE')]),
                     dict(type='voice', k='e', a=61.4, b=68.85, words=[(61.48, 'HADJAR TRYING TO GO'), (63.14, 'AROUND THE OUTSIDE'), (64.62, 'STILL IN THE MIX'), (66.12, "BUT IT'S KIMI ANTONELLI"), (67.52, 'WITH THE LEAD')]),
                     dict(type='outro', shots=[('c', 47.1), ('e', 56.9), ('e', 67.2), ('e', 51.0), ('c', 46.2, 0.6)])])
if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dy_abudhabi26_lap1_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

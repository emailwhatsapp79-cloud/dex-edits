"""DL - F1 (cloud, Tue 1 Dec 08:00): Hamilton after Qatar - "this last quarter it's been really painful".
Sources formula1.com Brightcove (720p -> DOWNSCALED band): ham 1883220649208688495 ('Ferrari's recent struggles really
painful'), vsc 1883212226228644984 ('Leclerc snatches a place for Hamilton on VSC restart'). Runs <8 s. Song #112."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {k: (os.path.join(SRC, f'{k}.mp4'), BAND) for k in ('ham', 'vsc')}
W0 = [(68.79, "THIS LAST QUARTER, IT'S BEEN"), (71.35, 'REALLY PAINFUL.')]
W1 = [(73.07, 'THIS WEEKEND,'), (74.45, "THE SLOWEST THAT WE'VE BEEN"), (75.77, 'ALL YEAR.')]
W2 = [(30.47, "THE VSC DIDN'T SWITCH OFF"), (31.61, 'FOR ME,'), (32.17, 'SO CARS WERE GOING'), (33.95, 'AND I WAS STILL UNDER THE VSC.')]
W3 = [(85.03, 'BUT I PRAY'), (86.11, 'THAT IS NOT THERE NEXT WEEK.')]
CFG = dict(name='qatar26_hamilton_painful', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="LEWIS HAMILTON|'REALLY PAINFUL'", banner_in=0.0,
           segments=[dict(type='voice', k='ham', a=68.7, b=72.0, words=W0),
                     dict(type='voice', k='ham', a=73.0, b=76.5, words=W1),
                     dict(type='voice', k='ham', a=30.4, b=35.25, words=W2, pic=('vsc', 4.0)),
                     dict(type='voice', k='ham', a=84.95, b=87.35, words=W3),
                     dict(type='outro', shots=[('vsc', 10.0), ('ham', 2.0), ('vsc', 1.0), ('ham', 58.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dl_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

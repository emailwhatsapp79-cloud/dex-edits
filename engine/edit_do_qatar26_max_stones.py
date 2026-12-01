"""DO - F1 (cloud, Wed 2 Dec 08:00): Max Verstappen after Qatar - stones from Hadjar's off delaminated his front wing.
Cold open on the gravel moment under "all the stones hit my car". Sources formula1.com Brightcove (720p -> DOWNSCALED band):
max 1883220055072173433 ('It definitely hurt my pace'), start 1883210402482432400 (race start). Runs <8 s. Song #112."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {k: (os.path.join(SRC, f'{k}.mp4'), BAND) for k in ('max', 'start')}
W0 = [(18.5, 'ALL THE STONES HIT MY CAR'), (19.76, 'AND IT BASICALLY DELAMINATED'), (20.96, 'HALF OF THE FRONT WING.')]
W1 = [(13.96, 'THE PROBLEM WAS'), (14.68, 'THAT ON LAP ONE'), (15.3, 'I HAD ISACK IN FRONT OF ME'), (16.62, 'GO OFF...')]
W2 = [(22.06, 'PLUS I HAD SOME HOLES'), (23.48, 'IN THE SIDEPOD.'), (24.84, 'ON AN AERO-EFFICIENT TRACK,'), (26.16, "THAT'S NOT WHAT YOU WANT.")]
W3 = [(41.96, 'P1 WAS MILES AHEAD,'), (43.92, 'EVEN COMPARED TO P2.')]
CFG = dict(name='qatar26_max_stones', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="MAX VERSTAPPEN|'ALL THE STONES HIT MY CAR'", banner_in=0.0,
           segments=[dict(type='voice', k='max', a=18.4, b=22.0, words=W0, pic=('start', 25.4)),
                     dict(type='voice', k='max', a=13.85, b=17.2, words=W1),
                     dict(type='voice', k='max', a=22.0, b=27.15, words=W2),
                     dict(type='voice', k='max', a=41.85, b=45.15, words=W3),
                     dict(type='outro', shots=[('start', 27.5), ('max', 60.0), ('start', 29.0), ('max', 5.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'do_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

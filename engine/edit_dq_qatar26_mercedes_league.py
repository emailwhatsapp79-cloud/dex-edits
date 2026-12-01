"""DQ - F1 ABU DHABI BUILD-UP (cloud, Wed 2 Dec 18:00): "Mercedes were in a different league" - Piastri and Norris on the
Mercedes pace after Qatar, ahead of the finale. Sources formula1.com Brightcove (720p -> DOWNSCALED band):
pia 1883220246049446816, lan 1883218849949000742, start 1883210402482432400, win 1883219032565753854. Runs <8 s. Song #112."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {k: (os.path.join(SRC, f'{k}.mp4'), BAND) for k in ('pia', 'lan', 'start', 'win')}
W0 = [(13.86, 'THE MERCEDES WERE'), (14.6, 'IN A DIFFERENT LEAGUE.'), (16.06, 'EVEN GEORGE WITH DAMAGE'), (17.1, 'WAS STILL QUICKER THAN US.')]
W1 = [(50.12, "I'M EXPECTING THEM"), (50.86, 'TO BE QUICK AGAIN DEFINITELY,'), (52.04, 'BUT THIS WEEKEND'), (53.24, "THEY'VE BEEN EXTREMELY FAST.")]
W2 = [(54.36, "I THINK THEY'LL STILL BE QUICK."), (55.54, "THEY'VE PRETTY MUCH BEEN"), (56.18, 'QUICKEST THE WHOLE YEAR,'), (58.26, 'AND THEY WILL BE VERY FAST'), (59.64, 'IN ABU DHABI.')]
CFG = dict(name='qatar26_mercedes_league', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="MERCEDES|'IN A DIFFERENT LEAGUE'", banner_in=0.0,
           segments=[dict(type='voice', k='pia', a=13.8, b=19.0, words=W0, pic=('start', 7.0)),
                     dict(type='voice', k='pia', a=50.05, b=55.35, words=W1),
                     dict(type='voice', k='lan', a=54.3, b=60.05, words=W2),
                     dict(type='outro', shots=[('win', 6.5), ('start', 8.5), ('win', 3.5), ('win', 7.5)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dq_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

"""DN - F1 ABU DHABI BUILD-UP (cloud, Tue 1 Dec 18:00): flashback Abu Dhabi 2025 - Piastri round the outside of title
leader Norris on lap 1 ("pass of the season"). Cold open on the move. Source formula1.com Brightcove 1850864782367296667
(2025 Abu Dhabi race highlights, 720p -> DOWNSCALED band). Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'a': (os.path.join(SRC, 'a25a.mp4'), BAND)}
W0 = [(69.66, 'THIS WOULD BE AUDACIOUS...'), (71.36, 'THAT IS ABSOLUTELY'), (72.9, 'UNBELIEVABLE!')]
W1 = [(63.14, "HE'S BROKEN THAT SLIPSTREAM"), (64.6, 'AS OSCAR CONTINUES TO WEAVE,'), (66.32, "AND OSCAR'S GOING"), (67.2, 'ON THE OUTSIDE OF LANDO.'),
      (68.32, 'CAN HE GO THE LONG WAY ROUND?')]
W2 = [(74.98, 'STILL FIGHTING'), (75.9, 'FOR THIS TITLE!'), (77.52, 'OSCAR PIASTRI'), (78.5, 'UP TO SECOND!')]
W3 = [(86.4, "WE'VE JUST SEEN"), (87.3, 'THE PASS OF THE SEASON,'), (88.4, 'SURELY.')]
CFG = dict(name='abudhabi25_piastri_outside', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title='ABU DHABI 2025|THE PASS OF THE SEASON', banner_in=0.0,
           segments=[dict(type='voice', k='a', a=69.55, b=74.4, words=W0, pic=('a', 73.3)),
                     dict(type='voice', k='a', a=63.05, b=69.45, words=W1),
                     dict(type='voice', k='a', a=74.9, b=79.6, words=W2, pic=('a', 81.0)),
                     dict(type='voice', k='a', a=86.3, b=89.1, words=W3),
                     dict(type='outro', shots=[('a', 75.0), ('a', 66.0), ('a', 84.0), ('a', 73.5)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dn_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

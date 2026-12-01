"""DU - F1 ABU DHABI WEEK (cloud, Fri 4 Dec 08:00): flashback Abu Dhabi 2025 - Lando's world champion radio
("is this the world champion hotline?" ... "I'm not crying"). Cold open on the donuts. Source formula1.com Brightcove
1850864782367296667 (2025 race highlights, 720p -> DOWNSCALED band). Runs <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'a': (os.path.join(SRC, 'a25a.mp4'), BAND)}
W0 = [(410.56, 'LANDO, THIS IS ZAK'), (411.9, 'FROM MCLAREN.'), (412.82, 'IS THIS THE WORLD CHAMPION'), (414.2, 'HOTLINE?')]
W1 = [(422.1, 'OH MY GOD,'), (424.1, "YOU MADE A KID'S DREAM"), (425.1, 'COME TRUE.')]
W2 = [(427.08, 'I LOVE YOU GUYS,'), (428.72, 'THANKS FOR EVERYTHING.'), (429.66, 'YOU DESERVE IT.')]
W3 = [(434.16, "I'M NOT CRYING.")]
CFG = dict(name='abudhabi25_lando_radio', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="LANDO NORRIS|'I'M NOT CRYING'", banner_in=0.0,
           segments=[dict(type='voice', k='a', a=410.45, b=415.1, words=W0, pic=('a', 436.9)),
                     dict(type='voice', k='a', a=421.95, b=425.75, words=W1),
                     dict(type='voice', k='a', a=426.95, b=430.6, words=W2),
                     dict(type='voice', k='a', a=434.0, b=436.4, words=W3),
                     dict(type='outro', shots=[('a', 444.5), ('a', 402.0), ('a', 438.5), ('a', 400.5)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'du_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

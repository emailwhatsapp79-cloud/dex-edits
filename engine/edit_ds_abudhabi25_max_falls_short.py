"""DS - F1 ABU DHABI BUILD-UP (cloud, Thu 3 Dec 18:00): flashback Abu Dhabi 2025 - Max wins the race but "the comeback of
all comebacks will fall short", Norris champion. Source formula1.com Brightcove 1850864782367296667 (2025 race highlights,
720p -> DOWNSCALED band). Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'a': (os.path.join(SRC, 'a25a.mp4'), BAND)}
W0 = [(352.91, 'HE CAME ROARING BACK,'), (354.87, 'BUT THE COMEBACK'), (355.73, 'OF ALL COMEBACKS'), (356.73, 'WILL FALL SHORT.')]
W1 = [(305.39, 'THE RED BULL STRATEGY'), (306.43, 'SEEMS TO BE SIMPLY'), (307.81, 'BEAT OSCAR...')]
W2 = [(309.41, 'AND HOPE THAT SOMETHING'), (310.01, 'HAPPENS TO LANDO'), (310.87, 'IN THE LAST 14 LAPS,'), (312.53, 'AND THEN MAX'), (312.99, 'WILL BE WORLD CHAMPION.')]
W3 = [(378.81, 'AND AFTER 24 ROUNDS,'), (381.0, 'LANDO NORRIS'), (382.4, 'IS THE FORMULA ONE'), (384.2, 'WORLD CHAMPION.')]
CFG = dict(name='abudhabi25_max_falls_short', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title='ABU DHABI 2025|MAX WINS, LANDO CHAMPION', banner_in=0.0,
           segments=[dict(type='voice', k='a', a=352.8, b=357.95, words=W0, pic=('a', 357.6)),
                     dict(type='voice', k='a', a=305.3, b=309.2, words=W1),
                     dict(type='voice', k='a', a=309.2, b=313.75, words=W2, pic=('a', 345.0)),
                     dict(type='voice', k='a', a=378.7, b=385.8, words=W3),
                     dict(type='outro', shots=[('a', 384.5), ('a', 389.0), ('a', 359.0), ('a', 393.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'ds_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

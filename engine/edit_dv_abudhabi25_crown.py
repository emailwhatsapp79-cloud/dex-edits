"""DV - F1 ABU DHABI WEEK (cloud, Fri 4 Dec 12:00): finale-weekend hype - one year ago, "it is time to crown a champion"
(2025 title decider start, Max chops across Lando). Source formula1.com Brightcove 1850864782367296667 (2025 race highlights,
720p -> DOWNSCALED band). Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'a': (os.path.join(SRC, 'a25a.mp4'), BAND)}
W0 = [(12.62, 'MAX VERSTAPPEN CHOPS ACROSS'), (13.76, 'LANDO NORRIS'), (14.94, 'AS THEY WHEEL INTO'), (16.18, 'THE FIRST TURN.')]
W1 = [(0.5, 'IT ALL COMES DOWN TO THIS,'), (2.38, 'GREEN FLAG AT THE BACK.'), (4.46, 'IT IS TIME'), (5.26, 'TO CROWN A CHAMPION.')]
W2 = [(9.06, 'THE TITLE DECIDER OF 2025'), (10.86, 'IS UNDERWAY.')]
W3 = [(19.38, 'LANDO NORRIS IS IN SECOND'), (20.88, 'AND CHASING YOUR RACE LEADER,'), (22.76, 'THAT IS MAX VERSTAPPEN.')]
CFG = dict(name='abudhabi25_crown', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="ABU DHABI|'TIME TO CROWN A CHAMPION'", banner_in=0.0,
           segments=[dict(type='voice', k='a', a=12.5, b=16.9, words=W0, pic=('a', 16.4)),
                     dict(type='voice', k='a', a=0.4, b=6.8, words=W1),
                     dict(type='voice', k='a', a=8.95, b=11.9, words=W2),
                     dict(type='voice', k='a', a=19.3, b=23.6, words=W3),
                     dict(type='outro', shots=[('a', 10.5), ('a', 18.0), ('a', 1.0), ('a', 21.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dv_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

"""DP - F1 ABU DHABI BUILD-UP (cloud, Wed 2 Dec 12:00): flashback Abu Dhabi 2025 - Norris passes Tsunoda with all four
wheels off? Tsunoda gets 5 s for more than one change of direction, Norris no further action. "Whose fault? 👇"
Sources formula1.com Brightcove (720p -> DOWNSCALED band): b 1850858075357532879 (Norris/Tsunoda clip),
a 1850864782367296667 (race highlights). Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'b': (os.path.join(SRC, 'a25b.mp4'), BAND), 'a': (os.path.join(SRC, 'a25a.mp4'), BAND)}
W0 = [(2.68, 'OH, NEARLY OFF THE ROAD THERE,'), (4.16, 'LANDO NORRIS,'), (4.78, 'DECISIVE MOVE TO THE INSIDE.')]
W1 = [(10.18, 'THE INCIDENT INVOLVING'), (11.14, 'YUKI TSUNODA AND LANDO NORRIS'), (12.62, 'HAS BEEN NOTED'), (12.98, 'FOR FORCING ANOTHER DRIVER'), (14.62, 'OFF THE TRACK.')]
W2 = [(15.9, 'AND LANDO NORRIS'), (17.24, 'HAS NOW BEEN NOTED'), (17.98, 'FOR LEAVING THE TRACK'), (18.76, 'AND GAINING AN ADVANTAGE.')]
W3 = [(234.74, "IT'S A FIVE SECOND PENALTY"), (236.3, 'FOR YUKI TSUNODA'), (237.32, 'FOR MORE THAN ONE'), (238.2, 'CHANGE OF DIRECTION.')]
W4 = [(246.78, 'NORRIS AND TSUNODA:'), (248.4, 'NO FURTHER ACTION.')]
CFG = dict(name='abudhabi25_norris_tsunoda', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title='ABU DHABI 2025|FOUR WHEELS OFF?', banner_in=0.0,
           segments=[dict(type='voice', k='b', a=2.6, b=6.3, words=W0),
                     dict(type='voice', k='b', a=10.1, b=15.35, words=W1),
                     dict(type='voice', k='b', a=15.8, b=19.6, words=W2),
                     dict(type='voice', k='a', a=234.65, b=239.1, words=W3, pic=('a', 235.4)),
                     dict(type='voice', k='a', a=246.7, b=249.7, words=W4)])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    CFG['segments'].append(dict(type='outro', shots=[('b', 4.0), ('b', 13.0), ('a', 250.0)]))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dp_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

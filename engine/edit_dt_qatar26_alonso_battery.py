"""DT - F1 (cloud, Thu 3 Dec 12:00): Fernando Alonso after his Qatar DNF - "they told me to jump out of the car without touching
the car". Sources formula1.com Brightcove (720p -> DOWNSCALED band): alo 1883220818715597731 ('Alonso reveals issue that
forced his DNF'), start 1883210402482432400. Runs <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {k: (os.path.join(SRC, f'{k}.mp4'), BAND) for k in ('alo', 'start')}
W0 = [(33.4, 'THEY TOLD ME TO JUMP OUT'), (34.56, 'OF THE CAR'), (35.04, 'WITHOUT TOUCHING THE CAR,'), (36.36, 'SO I GUESS SOMETHING ELECTRICAL.')]
W1 = [(30.02, 'POWER UNIT ISSUE,'), (31.66, 'I THINK SOMETHING'), (32.42, 'ON THE BATTERY.')]
W2 = [(13.44, 'WE CANNOT OBVIOUSLY'), (14.3, 'COMPETE WITH ANYONE.'), (15.5, 'AS SOON AS WE GET'), (16.32, 'TO THE BACK OF THOSE CARS...')]
W3 = [(18.68, 'WE LOSE SECONDS'), (19.88, 'ON THE STRAIGHTS,'), (20.72, "SO IT'S IMPOSSIBLE TO OVERTAKE.")]
W4 = [(48.0, 'ONE MORE RACE TO GO,'), (48.82, "LET'S SEE WHAT WE CAN DO.")]
CFG = dict(name='qatar26_alonso_battery', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="FERNANDO ALONSO|'JUMP OUT, DON'T TOUCH IT'", banner_in=0.0,
           segments=[dict(type='voice', k='alo', a=33.3, b=37.4, words=W0),
                     dict(type='voice', k='alo', a=29.95, b=33.05, words=W1),
                     dict(type='voice', k='alo', a=13.35, b=18.5, words=W2),
                     dict(type='voice', k='alo', a=18.5, b=21.85, words=W3, pic=('start', 15.5)),
                     dict(type='voice', k='alo', a=47.9, b=49.6, words=W4),
                     dict(type='outro', shots=[('alo', 8.0), ('start', 18.0), ('alo', 55.0), ('start', 13.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dt_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

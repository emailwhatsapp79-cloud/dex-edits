"""DM - F1 ABU DHABI BUILD-UP (cloud, Tue 1 Dec 12:00): flashback to Abu Dhabi 2021 - one lap for the title.
Cold open on the Turn 5 lunge, then the set-up ("one lap of racing to decide the championship"), Lewis down the outside,
"started with controversy, ended with controversy". Source formula1.com Brightcove 1718951895219638541 (2021 last lap,
720p -> DOWNSCALED band). Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'l': (os.path.join(SRC, 'a21l.mp4'), BAND)}
W0 = [(60.46, 'IS VERSTAPPEN FAR ENOUGH BACK?'), (62.16, "HE'S GOING TO MAKE THE LUNGE"), (62.82, 'DOWN THE INSIDE.')]
W1 = [(22.12, "WE'RE GOING TO HAVE"), (23.2, 'ONE LAP OF RACING'), (24.6, 'TO DECIDE THE CHAMPIONSHIP'), (26.4, 'IN 2021.')]
W2 = [(79.95, "NOW HE'S GOING TO GO"), (80.83, 'DOWN THE OUTSIDE.'), (82.33, 'IF VERSTAPPEN KEEPS IT TIGHT...'), (84.43, "BUT HE HASN'T.")]
W3 = [(87.21, 'THIS RACE THAT STARTED'), (88.61, 'WITH CONTROVERSY'), (89.43, 'HAS ENDED WITH CONTROVERSY.')]
CFG = dict(name='abudhabi21_last_lap', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title='ABU DHABI 2021|ONE LAP FOR THE TITLE', banner_in=0.0,
           segments=[dict(type='voice', k='l', a=60.4, b=64.9, words=W0),
                     dict(type='voice', k='l', a=22.0, b=27.5, words=W1),
                     dict(type='voice', k='l', a=79.85, b=85.0, words=W2),
                     dict(type='voice', k='l', a=87.1, b=90.6, words=W3),
                     dict(type='outro', shots=[('l', 276.0), ('l', 85.5), ('l', 66.0), ('l', 288.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dm_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

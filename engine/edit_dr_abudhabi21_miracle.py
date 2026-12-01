"""DR - F1 ABU DHABI BUILD-UP (cloud, Thu 3 Dec 08:00): flashback Abu Dhabi 2021 - "we need a miracle... the miracle arrived".
Horner celebrating vs Toto head in hands. Radio parts of the source (~220-258 s) have burned-in captions - not used.
Source formula1.com Brightcove 1718951895219638541 (2021 last lap, 720p -> DOWNSCALED band). Runs <8 s. Song #112."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'l': (os.path.join(SRC, 'a21l.mp4'), BAND)}
W0 = [(201.82, 'I NEED, WE NEED A MIRACLE,'), (205.1, 'SAID CHRISTIAN HORNER.'), (206.68, 'THE MIRACLE ARRIVED.')]
W1 = [(209.1, 'NICHOLAS LATIFI CRASHED.'), (210.56, 'THE SAFETY CAR CAME OUT.')]
W2 = [(215.8, 'VERSTAPPEN PITTED'), (216.88, 'FOR FRESHER TYRES,'), (218.72, 'AND IN THE COURSE'), (219.72, 'OF ONE RACING LAP,'), (220.82, 'TOOK THE LEAD AND KEPT IT.')]
W3 = [(283.84, 'AT THE MERCEDES GARAGE'), (284.94, 'THEY ARE SHELL-SHOCKED.'), (286.22, 'TOTO WOLFF HAS JUST'), (287.64, 'DROPPED HIS HEAD.')]
CFG = dict(name='abudhabi21_miracle', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="ABU DHABI 2021|'THE MIRACLE ARRIVED'", banner_in=0.0,
           segments=[dict(type='voice', k='l', a=201.75, b=207.45, words=W0, pic=('l', 271.9)),
                     dict(type='voice', k='l', a=209.0, b=212.0, words=W1),
                     dict(type='voice', k='l', a=215.7, b=222.05, words=W2),
                     dict(type='voice', k='l', a=283.75, b=288.5, words=W3, pic=('l', 193.0)),
                     dict(type='outro', shots=[('l', 275.0), ('l', 200.0), ('l', 210.0), ('l', 195.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dr_{CFG["name"]}_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

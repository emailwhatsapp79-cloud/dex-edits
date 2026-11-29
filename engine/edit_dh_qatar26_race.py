"""DH - F1 QATAR 2026 RACE (cloud session, Sun 29 Nov night, posted directly).
Story: Russell led from pole, but Mercedes could not clear debris from the car at his pit stop -> the stop took ages and
handed the win to Antonelli, his 10th victory of 2026.
  cold open: "And there goes race victory for George Russell." (picture: pit lane / Toto)
  build:     "Oh, he's taking ages. He's taking absolutely ages and they can't get it."
  payoff:    "It's a perfect 10 victories in 2026 for Antonelli." / "Kimi Antonelli wins the Qatar Grand Prix."
Radio parts of win.mp4 (after ~9 s) carry F1's burned-in captions -> not used. Every run <8 s (Content ID).
Sources: formula1.com Brightcove 1883214287264318543 (pit.mp4, 'Russell loses the lead as Mercedes fail to clear debris
at pit stop') + 1883219032565753854 (win.mp4, 'Antonelli crosses the line to take his 10th victory'), 1280x720 ->
DOWNSCALED 16:9 band. Song #112 (instrumental). Usage: SRC=<folder> SCRATCH=<dir> python3 <this>"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'p': (os.path.join(SRC, 'pit.mp4'), BAND), 'w': (os.path.join(SRC, 'win.mp4'), BAND)}
W0 = [(21.50, 'AND THERE GOES'), (22.15, 'RACE VICTORY'), (23.55, 'FOR GEORGE RUSSELL.')]
W1 = [(15.35, "OH, HE'S TAKING AGES."), (16.70, "HE'S TAKING ABSOLUTELY AGES"), (18.15, "AND THEY CAN'T GET IT.")]
W2 = [(0.0, "IT'S A PERFECT 10"), (2.55, 'VICTORIES IN 2026'), (4.85, 'FOR ANTONELLI.')]
W3 = [(6.30, 'KIMI ANTONELLI'), (6.90, 'WINS THE QATAR GRAND PRIX.')]
CFG = dict(name='qatar26_race', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="QATAR GP|RUSSELL'S WIN LOST IN THE PITS", banner_in=0.0,
           segments=[dict(type='voice', k='p', a=21.45, b=24.45, words=W0, pic=('p', 19.4)),
                     dict(type='voice', k='p', a=15.3, b=19.5, words=W1),
                     dict(type='voice', k='w', a=0.0, b=5.95, words=W2, pic=('w', 3.0)),
                     dict(type='voice', k='w', a=6.25, b=9.15, words=W3, pic=('w', 0.2)),
                     dict(type='outro', shots=[('p', 25.5), ('p', 3.5), ('w', 7.0), ('p', 27.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dh_qatar26_race_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

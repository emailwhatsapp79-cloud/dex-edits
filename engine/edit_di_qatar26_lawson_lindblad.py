"""DI - F1 QATAR 2026 RACE, 2nd story (cloud, Mon 30 Nov 08:00): Racing Bulls team-mates Lindblad and Lawson collide on lap 1.
  cold open: "Oh, that's going to be close to contact when he rejoins. Oh, it's absolute mania for the Racing Bulls."
  Lindblad:  "Let's say it was a bit rude to say the least."
  Lawson:    "I had a good start, had a good turn one, and to be honest I thought I was ahead."
             "But obviously it's unfortunate, and apologies to end this race like that."
Sources (formula1.com Brightcove, 1280x720 -> DOWNSCALED band): start.mp4 1883210402482432400 (race start),
lind.mp4 1883214442665561640, law.mp4 1883217668097660762. Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'s': (os.path.join(SRC, 'start.mp4'), BAND), 'l': (os.path.join(SRC, 'lind.mp4'), BAND),
         'w': (os.path.join(SRC, 'law.mp4'), BAND)}
W0 = [(24.10, "OH, THAT'S GOING TO BE"), (25.10, 'CLOSE TO CONTACT...'), (27.12, "IT'S ABSOLUTE MANIA"), (28.30, 'FOR THE RACING BULLS.')]
W1 = [(23.14, "LET'S SAY"), (25.36, 'IT WAS A BIT RUDE'), (25.82, 'TO SAY THE LEAST.')]
W2 = [(10.18, 'I HAD A GOOD START,'), (11.24, 'HAD A GOOD TURN ONE,'), (12.24, 'AND TO BE HONEST,'), (13.60, 'I THOUGHT I WAS AHEAD.')]
W3 = [(31.84, 'BUT OBVIOUSLY'), (32.66, "IT'S UNFORTUNATE,"), (34.00, 'AND APOLOGIES'), (34.54, 'TO END THIS RACE LIKE THAT.')]
CFG = dict(name='qatar26_lawson_lindblad', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title='QATAR GP|TEAM-MATES CLASH ON LAP 1', banner_in=0.0,
           segments=[dict(type='voice', k='s', a=24.0, b=29.65, words=W0, pic=('s', 20.6)),
                     dict(type='voice', k='l', a=23.05, b=26.5, words=W1),
                     dict(type='voice', k='w', a=10.1, b=14.5, words=W2),
                     dict(type='voice', k='w', a=31.75, b=36.45, words=W3),
                     dict(type='outro', shots=[('s', 25.5), ('s', 27.5), ('l', 26.6), ('w', 36.5)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'di_qatar26_lawson_lindblad_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

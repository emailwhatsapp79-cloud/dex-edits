"""DK - F1 QATAR 2026, 4th story (cloud, Mon 30 Nov 18:00): George Russell after losing the win to debris at his stop.
  cold open: "This season's just been atrocious in every regard."
  "Canada, leading the race and breaking down, or a safety car in Japan when I was leading... here obviously, today, leading"
  "...off the pace, to have had the debris or the car break down, not when I'm leading"
  "Hopefully that means next year I've got lots of good luck."
Sources formula1.com Brightcove (720p -> DOWNSCALED band): geo 1883220784705841136 ('Bad luck in Qatar sums up this
season'), pit 1883214287264318543 (the stop). Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {k: (os.path.join(SRC, f'{k}.mp4'), BAND) for k in ('geo', 'pit')}
W0 = [(61.56, "THIS SEASON'S JUST BEEN"), (63.00, 'ATROCIOUS IN EVERY REGARD.')]
W1 = [(76.98, 'CANADA, LEADING THE RACE'), (78.18, 'AND BREAKING DOWN,'), (78.96, 'OR A SAFETY CAR IN JAPAN'), (80.56, 'WHEN I WAS LEADING...')]
W2 = [(82.16, 'HERE TODAY,'), (82.84, 'LEADING.')]
W3 = [(88.38, 'OFF THE PACE,'), (89.68, 'TO HAVE HAD THE DEBRIS'), (91.36, 'OR THE CAR BREAK DOWN,'), (92.84, "NOT WHEN I'M LEADING.")]
W4 = [(96.31, 'HOPEFULLY THAT MEANS'), (97.01, "NEXT YEAR I'VE GOT"), (97.63, 'LOTS OF GOOD LUCK.')]
CFG = dict(name='qatar26_russell_atrocious', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title="QATAR GP|RUSSELL: 'ATROCIOUS SEASON'", banner_in=0.0,
           segments=[dict(type='voice', k='geo', a=61.45, b=64.3, words=W0),
                     dict(type='voice', k='geo', a=76.9, b=81.3, words=W1),
                     dict(type='voice', k='geo', a=82.05, b=83.4, words=W2, pic=('pit', 15.0)),
                     dict(type='voice', k='geo', a=88.3, b=93.55, words=W3),
                     dict(type='voice', k='geo', a=96.2, b=98.4, words=W4),
                     dict(type='outro', shots=[('pit', 17.0), ('pit', 25.5), ('geo', 47.5), ('pit', 20.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dk_qatar26_russell_atrocious_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

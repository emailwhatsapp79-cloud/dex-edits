"""DJ - F1 QATAR 2026 RACE, 3rd story (cloud, Mon 30 Nov 12:00): Antonelli offered to let Russell by for the win.
  radio (audio only - the radio video has F1's burned-in captions, so the picture comes from clean clips):
    Kimi: "Let me know if you want me to let him by at the end."
    Team: "We've looked at the situation. At the moment George is a bit too far behind, so we'll just hold position."
    Kimi: "Are you sure you don't want me to do anything?"
  Kimi after: "I was also willing to give the position because I know the situation very well."
Sources formula1.com Brightcove (720p -> DOWNSCALED band): radio 1883225349457061873, kimi 1883220627565088933,
start 1883210402482432400, win 1883219032565753854. Every run <8 s. Song #112 (instrumental)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {k: (os.path.join(SRC, f'{k}.mp4'), BAND) for k in ('radio', 'kimi', 'start', 'win')}
W0 = [(0.0, 'LET ME KNOW IF YOU WANT ME'), (1.38, 'TO LET HIM BY AT THE END.')]
W1 = [(7.08, "WE'VE LOOKED AT THE SITUATION."), (8.38, 'AT THE MOMENT GEORGE'), (9.24, 'IS A BIT TOO FAR BEHIND,'),
      (10.42, "SO WE'LL JUST HOLD POSITION.")]
W2 = [(18.44, "ARE YOU SURE YOU DON'T"), (19.38, 'WANT ME TO DO ANYTHING?')]
W3 = [(36.36, 'I WAS ALSO WILLING'), (37.24, 'TO GIVE THE POSITION'), (39.08, 'BECAUSE I KNOW'), (40.76, 'THE SITUATION VERY WELL.')]
CFG = dict(name='qatar26_kimi_offer', files=FILES, song=os.path.join(ASSETS, 'songs', '112_brutus_instrumental_the_buttress.mp3'),
           song_in=0.0, title='QATAR GP|KIMI OFFERED GEORGE THE WIN', banner_in=0.0,
           segments=[dict(type='voice', k='radio', a=0.0, b=2.9, words=W0, pic=('win', 6.0)),
                     dict(type='voice', k='radio', a=7.0, b=12.0 + 0.9, words=W1, pic=('win', 3.0)),
                     dict(type='voice', k='radio', a=18.4, b=20.1, words=W2, pic=('start', 7.5)),
                     dict(type='voice', k='kimi', a=36.3, b=41.95, words=W3),
                     dict(type='outro', shots=[('win', 8.0), ('start', 9.5), ('kimi', 44.0), ('win', 4.5)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dj_qatar26_kimi_offer_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

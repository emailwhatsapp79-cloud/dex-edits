"""DE - F1 QATAR 2026 QUALIFYING (for Sun 29 Nov 08:00, made by the CLOUD session on Sat night).
Story: one week after crashing out of the Vegas fight, George Russell takes pole in Qatar, a tenth clear of Antonelli.
  1 "George Russell, it is a sixth pole position of the year."   (picture: Russell climbing out, waving)
  2 "What a bounce back for Russell, a dominant qualifying, you have to say, a tenth margin over Antonelli." (picture: the car)
The radio part of the source has F1's own burned-in captions, so it is not used. Runs are short (<8 s, Content ID).
Source: formula1.com '2026 Qatar GP Qualifying: Russell seals pole position' (Brightcove 1883132371857384368), 1280x720 ->
DOWNSCALED 16:9 band (no upscale). Song #163 (clean). Usage: SRC=<folder with pole.mp4> SCRATCH=<dir> python3 <this>"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
BAND = 'scale=1080:608:flags=lanczos,pad=1080:1080:0:236'
FILES = {'p': (os.path.join(SRC, 'pole.mp4'), BAND)}
W1 = [(0.0, 'GEORGE RUSSELL,'), (1.50, 'IT IS A SIXTH POLE POSITION'), (3.04, 'OF THE YEAR.')]
W2 = [(15.38, 'WHAT A BOUNCE BACK FOR RUSSELL,'), (17.84, 'A DOMINANT QUALIFYING,'), (19.20, 'YOU HAVE TO SAY,'),
      (19.76, 'A TENTH MARGIN OVER ANTONELLI.')]
CFG = dict(name='qatar26_russell_pole', files=FILES, song=os.path.join(ASSETS, 'songs', '163_look_at_me_now_zess_j5ytee_chillznyc.mp3'),
           song_in=0.0, title='QATAR GP|RUSSELL ON POLE', banner_in=0.0,
           segments=[dict(type='voice', k='p', a=0.0, b=3.75, words=W1, pic=('p', 15.4)),
                     dict(type='voice', k='p', a=15.3, b=21.0, words=W2, pic=('p', 0.0)),
                     dict(type='outro', shots=[('p', 3.3), ('p', 8.3), ('p', 4.2), ('p', 19.4)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'de_qatar26_russell_pole_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

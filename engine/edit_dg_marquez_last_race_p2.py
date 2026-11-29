"""DG - MotoGP VALENCIA 2026 RACE: Marc Marquez's last race - P2 (Raul Fernandez wins, Acosta P3). Made by the CLOUD session
(Sun 29 Nov, for 18:00). The race footage is VideoPass-only, so the story is told with Marc's own words before the race:
  1 "You cannot imagine, because even I cannot predict the future. I never imagined the end of my career in this way."
  2 "I just want to enjoy every single lap,"
Banner + caption carry the result. Source: motogp.com free 'Rider parade: Marc the rider finishes today...' (1269095), 1080p.
Song #163 (clean). Usage: SRC=<folder with parade.mp4> SCRATCH=<dir> python3 <this>"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
C = 'crop=1080:1080:420:0'
FILES = {'d': (os.path.join(SRC, 'parade.mp4'), C)}
W1 = [(1866.80, 'YOU CANNOT IMAGINE,'), (1868.74, 'BECAUSE EVEN I'), (1869.74, 'CANNOT PREDICT THE FUTURE.'),
      (1871.60, 'I NEVER IMAGINED'), (1873.22, 'THE END OF MY CAREER'), (1874.40, 'IN THIS WAY.')]
W2 = [(1879.18, 'I JUST WANT TO ENJOY'), (1880.38, 'EVERY SINGLE LAP.')]
CFG = dict(name='marquez_last_race_p2', files=FILES, song=os.path.join(ASSETS, 'songs', '163_look_at_me_now_zess_j5ytee_chillznyc.mp3'),
           song_in=8.0, title="MARC'S LAST RACE|P2 TO SIGN OFF", banner_in=0.0,
           segments=[dict(type='voice', k='d', a=1866.7, b=1875.1, words=W1),
                     dict(type='voice', k='d', a=1879.1, b=1881.45, words=W2),
                     dict(type='outro', shots=[('d', 680.0), ('d', 640.0), ('d', 735.0), ('d', 1885.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dg_marquez_p2_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

"""DF - MotoGP VALENCIA 2026: Marc Marquez's LAST RACE is today (Sun 29 Nov 12:00 build-up, made by the CLOUD session).
  1 "This is it. Enjoy this folks. Enjoy this moment."   (his final qualifying lap; picture: the farewell livery reveal)
  2 "Over the line he goes, of course he does, of course he does. Marc Marquez delivers another showstopper."  (P2, front row)
Outro: the Ducati crew's farewell signs ("Thank you for NEVER giving up", "The GOAT on and off the track"), card.
Sources (motogp.com, free, 1080p): 'Last 5 mins: the ceremonial last send' (1268946) = l, 'See the final livery of Marc
Marquez's MotoGP career' (1269084) = v. Runs < 8 s (Content ID). Song #05 Montagem Kali.
Usage: SRC=<folder with last5.mp4 + livery.mp4> SCRATCH=<dir> python3 <this>"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
C = 'crop=1080:1080:420:0'
FILES = {'l': (os.path.join(SRC, 'last5.mp4'), C), 'v': (os.path.join(SRC, 'livery.mp4'), C)}
W1 = [(30.89, 'THIS IS IT.'), (33.49, 'ENJOY THIS FOLKS.'), (35.27, 'ENJOY THIS MOMENT.')]
W2 = [(113.71, 'OVER THE LINE HE GOES,'), (114.55, 'OF COURSE HE DOES,'), (115.39, 'OF COURSE HE DOES.'),
      (117.07, 'MARC MARQUEZ DELIVERS'), (118.49, 'ANOTHER SHOWSTOPPER.')]
CFG = dict(name='marquez_last_race', files=FILES, song=os.environ.get('SONG', os.path.join(ASSETS, 'songs', '05_montagem_kali_slowed.mp3')),
           song_in=0.0, title="MARC'S LAST RACE|TODAY, VALENCIA", banner_in=0.0,
           segments=[dict(type='voice', k='l', a=30.8, b=36.45, words=W1, pic=('v', 0.5)),
                     dict(type='voice', k='l', a=113.6, b=119.95, words=W2),
                     dict(type='outro', shots=[('v', 53.0), ('v', 76.0), ('v', 16.0), ('v', 88.0)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'df_marquez_last_race_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

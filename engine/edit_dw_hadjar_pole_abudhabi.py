"""DW - F1 ABU DHABI 2026 QUALIFYING (Sat 5 Dec, fresh): Isaac Hadjar takes his first ever F1 pole in the season finale,
a tenth ahead of Antonelli - the 110th polesitter in F1 history. Full moment (Desmond: don't skip the action): the last
laps, Antonelli across the line, the Red Bull garage erupting, Hadjar's onboard, his 'Yes mate, P1' radio.
Source: F1 'Qualifying Highlights | 2026 Abu Dhabi GP' (slwwnfLeQyM). Song: Can I Ride (SIDEPIECE)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
import master

S = os.environ.get('SCRATCH', '/tmp')
SRC = os.environ['SRC']
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'dex-edits-assets')
src = lambda vid: glob.glob(os.path.join(SRC, '**', f'*{vid}*.mp4'), recursive=True)[0]
FILES = {'q': (src('slwwnfLeQyM'), 'crop=1080:1080:420:0')}
CFG = dict(name='hadjar_pole_abudhabi', files=FILES, song=os.path.join(ASSETS, 'songs', 'trend', 'can_i_ride_sidepiece.mp3'),
           song_in=40.0, title="ABU DHABI QUALIFYING|HADJAR'S FIRST EVER POLE", banner_in=0.2,
           segments=[dict(type='voice', k='q', a=392.1, b=394.65, words=[(392.22, 'WILL IT BE HADJAR?'), (393.66, 'WILL IT BE ANTONELLI?')]),
                     dict(type='voice', k='q', a=394.95, b=401.85, words=[(395.00, 'THE ANSWER IS COMING UP'), (397.44, 'HE MISSES OUT'), (398.10, 'BY A TENTH OF A SECOND'), (399.60, 'AND FOR THE FIRST TIME')]),
                     dict(type='voice', k='q', a=401.85, b=406.25, pic=('q', 405.4), words=[(401.90, 'IN FORMULA ONE'), (403.02, 'HADJAR TAKES POLE POSITION!')]),
                     dict(type='voice', k='q', a=419.4, b=422.6, words=[(419.48, 'YES, MATE! P1!'), (421.44, 'COME ON!')]),
                     dict(type='outro', shots=[('q', 400.5), ('q', 413.0), ('q', 402.5), ('q', 417.5), ('q', 421.0, 0.6)])])

if __name__ == '__main__':
    fps = int(os.environ.get('DEX_FPS', 25))
    out, total = master.render(dict(CFG, fps=fps), S, os.path.join(S, 'out', f'dw_hadjar_pole_abudhabi_{fps}.mp4'))
    print(out, f'total {total:.1f}s', flush=True)
    import look; look.yt1440(out, out.replace('.mp4', '_yt1440.mp4'))

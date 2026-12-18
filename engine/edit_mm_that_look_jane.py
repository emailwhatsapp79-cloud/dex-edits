"""Movie channel - copy of nelo.edits 'His aura' (THAT LOOK:): one dialogue scene with the label 'THAT LOOK:' (scene sound),
then the song drops and Jane moments cut on every 2nd beat. Square 1080, dark cinematic grade, FEJI mark, no end card."""
import subprocess, librosa, numpy as np
T = '/home/dex/Downloads/Movies edit/The mentalist/Season %d/The Mentalist-S%dE%d-720P.mp4'
def ep(s, e): return T % (s, s, e)
SONG = '/home/dex/Downloads/video editing/work/dex-edits-assets/songs/trend/his_aura_nelo.wav'
FONT = '/home/dex/Downloads/video editing/work/dex-edits/fonts/Archivo.ttf'
ANTON = '/home/dex/Downloads/video editing/work/dex-edits/fonts/Anton.ttf'
SCENE = (ep(4, 15), 2426.4, 2439.3, 0.5)          # 'Do you miss me?' ... 'I will find you. It's only a matter of time.'
DROP = 10.5                                         # song: beat drop in the reference
MONT = [(ep(5, 1), 97.5, .5), (ep(5, 5), 98.2, .6), (ep(5, 1), 133.4, .42), (ep(5, 2), 210.5, .4), (ep(5, 1), 285.0, .36),
        (ep(5, 1), 141.0, .4), (ep(5, 2), 280.0, .5), (ep(5, 2), 263.0, .47), (ep(5, 2), 304.0, .5), (ep(5, 5), 102.5, .6),
        (ep(5, 1), 144.6, .62), (ep(5, 2), 94.2, .4), (ep(5, 1), 292.0, .35), (ep(5, 2), 300.5, .5), (ep(5, 2), 270.0, .5),
        (ep(5, 2), 278.0, .45), (ep(5, 2), 275.0, .5), (ep(5, 5), 104.0, .45), (ep(5, 1), 97.5, .5), (ep(5, 1), 320.0, .3)]
G = "eq=contrast=1.12:saturation=0.85:gamma=0.97,unsharp=5:5:0.6,vignette=PI/5"
def sq(x): return f"crop=720:720:'max(0,min(iw-720,{x}*iw-360))':0,scale=1080:1080:flags=lanczos"
def build(out):
    y, sr = librosa.load(SONG, sr=22050); _, b = librosa.beat.beat_track(y=y, sr=sr); bt = librosa.frames_to_time(b, sr=sr)
    end = len(y) / sr; cuts = [DROP] + [t for t in bt[::2] if t > DROP + 0.4 and t < end - 0.3] + [end]
    durs = np.diff(cuts); n = min(len(durs), len(MONT)); durs = list(durs[:n]); durs[-1] += end - sum(durs) - DROP
    src, a, b2, x = SCENE; inputs = ['-ss', str(a), '-t', str(b2 - a), '-i', src]; fc = []
    lab = f"drawtext=fontfile='{FONT}':text='THAT LOOK\\:':fontsize=40:fontcolor=white:borderw=2:bordercolor=black@0.6:x=(w-tw)/2:y=(h-th)/2"
    fc.append(f"[0:v]{sq(x)},fps=30,setsar=1,{G},{lab}[v0]")
    for i, ((s, t, xx), d) in enumerate(zip(MONT, durs), 1):
        inputs += ['-ss', f'{t:.2f}', '-t', f'{d:.3f}', '-i', s]
        fc.append(f"[{i}:v]{sq(xx)},fps=30,setsar=1,trim=duration={d:.3f},setpts=PTS-STARTPTS,{G},"
                  f"eq=brightness='0.12*max(0,1-t/0.12)'[v{i}]")      # small flash on every cut
    k = n + 1; inputs += ['-ss', str(DROP), '-guess_layout_max', '0', '-i', SONG]
    fc.append(''.join(f'[v{i}]' for i in range(k)) + f"concat=n={k}:v=1:a=0,drawtext=fontfile='{ANTON}':text='FEJI':fontsize=30:fontcolor=white@0.47:x=w-150:y=1010[v]")
    fc.append(f"[0:a]aformat=channel_layouts=stereo,aresample=44100,afade=t=out:st={b2 - a - 0.25}:d=0.25[a0];[{k}:a]aformat=channel_layouts=stereo,aresample=44100[a1];[a0][a1]concat=n=2:v=0:a=1,loudnorm=I=-12:TP=-1[a]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)
    print(out, n, 'clips')
if __name__ == '__main__': build('/dev/shm/walk/out/that_look_jane.mp4')

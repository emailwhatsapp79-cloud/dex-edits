"""EJ - MEME CONTRAST (copy of @sunflowerkissedbyedits 'the Ferraris fighting each other / meanwhile the McLarens', same sound
IMITADORA FUNK slowed, 18.3 s). 16:9 footage small in a black 9:16 frame, dark washed grade, one tiny lowercase caption per half.
Part 1 (0-6.7 s): the two Mercedes banging wheels, Sakhir 2020. Part 2 (6.7-18.3 s): the McLarens side by side, Monza 2024."""
import subprocess, glob, os
V = glob.glob('/home/dex/Downloads/video editing/work/src_offseason/*XIEE94Lkl_Q*.mp4')[0]
SONG = '/home/dex/Downloads/video editing/work/dex-edits-assets/songs/trend/imitadora_funk_slowed.wav'
FONT = '/home/dex/Downloads/video editing/work/dex-edits/fonts/Archivo.ttf'
P1 = [(641.3, 644.7), (632.0, 635.3)]                                   # 6.7 s
P2 = [(594.5, 597.8), (604.0, 609.8), (610.0, 612.5)]                   # 11.6 s
CAP = [(0, 6.7, 'the mercedes fighting each other'), (6.7, 18.3, 'meanwhile the mclarens')]
def build(out):
    parts = P1 + P2; fc = []
    for i, (a, b) in enumerate(parts): fc.append(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale=1080:-2:flags=lanczos[v{i}]')
    fc.append(''.join(f'[v{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=1:a=0[c]')
    g = "eq=contrast=0.92:brightness=-0.04:saturation=0.72:gamma=0.95,unsharp=5:5:0.5"
    txt = ','.join(f"drawtext=fontfile='{FONT}':text='{t}':fontsize=30:fontcolor=white@0.92:x=(w-tw)/2:y=(h-th)/2+20:enable='between(t,{a},{b})'" for a, b, t in CAP)
    fc.append(f'[c]{g},pad=1080:1920:0:(1920-ih)/2:black,{txt},drawtext=fontfile=\'{FONT}\':text=\'DEX\':fontsize=26:fontcolor=white@0.45:x=w-90:y=(h+608)/2-40[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-guess_layout_max', '0', '-i', SONG, '-filter_complex', ';'.join(fc), '-map', '[o]', '-map', '1:a',
                    '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ac', '2', '-t', '18.3', '-movflags', '+faststart', out], check=True)
    print(out)
if __name__ == '__main__': os.makedirs('/dev/shm/meme', exist_ok=True); build('/dev/shm/meme/meme_teammates.mp4')

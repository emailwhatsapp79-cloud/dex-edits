"""EG - Lewis Hamilton, Bahrain 2018: from P9 on the grid, through the sparks, three cars in one move (Tue 15 Dec 18:00).
f1aura engine, Metamorphosis (Interworld). Source: 'Every Driver's Best Overtake' (XIEE94Lkl_Q) 299-333. Every shot <=4 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f1aura
SRC = '/home/dex/Downloads/video editing/work/src_offseason'; V = glob.glob(SRC + '/*XIEE94Lkl_Q*.mp4')[0]
T = '/home/dex/Downloads/video editing/work/dex-edits-assets/songs/trend/metamorphosis_interworld.mp3'
CFG = dict(name='eg_hamilton_bahrain18', src=V, song=T, drop=10.90, pre=2.5, beat=0.696, drop_at=1, shots=[
    dict(t=304.0, x=0.5, word='BAHRAIN', size=170, push=0.08, word_dur=1.6),        # sparks off the cars into turn 1 - hook
    dict(t=317.6, beats=5, x=0.5, word='HAMILTON', size=170),                        # DROP: his onboard, sparks flying
    dict(t=307.0, beats=4, x=0.3, word='3 CARS', size=190),                          # three wide, he goes through
    dict(t=312.3, beats=4, x=0.5),                                                   # the chase through turn 4
    dict(t=320.2, beats=4, x=0.5, word='P9 TO P3', size=160),                        # onboard, past the Force India
    dict(t=309.6, beats=6, x=0.25, slow=2, push=0.07)])                               # slow-motion exit, fade, logo
if __name__ == '__main__': f1aura.render(CFG, '/dev/shm/ham/out/eg_hamilton_bahrain18.mp4')

"""EE - Max Verstappen, Brazil 2016 in the rain (Sun 13 Dec, replaces an old-style Sunday post). f1aura engine, Montagem Diosa slowed.
Source: 'Every Driver's Best Overtake' (XIEE94Lkl_Q) 716-754. Every shot <=4 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f1aura
SRC = '/home/dex/Downloads/video editing/work/src_offseason'; V = glob.glob(SRC + '/*XIEE94Lkl_Q*.mp4')[0]
T = '/home/dex/Downloads/video editing/work/dex-edits-assets/songs/trend/montagem_diosa_slowed.mp3'
B = 0.627
CFG = dict(name='ee_max_brazil16', src=V, song=T, drop=40.15, pre=2.5, beat=B, drop_at=1, shots=[
    dict(t=718.2, x=0.45, word='BRAZIL 2016', size=130, push=0.08, word_dur=1.6),                 # the car snaps sideways - hook, before the drop
    dict(t=722.0, beats=6, x=0.5, word='MAX', size=210),                          # DROP: around the outside of Rosberg
    dict(t=727.6, beats=4, x=0.5, word='FULL WET', size=150),                      # onboard in the spray
    dict(t=736.0, beats=2, x=0.55),                                                # one aerial pass
    dict(t=740.2, beats=4, x=0.5, word='NO FEAR', size=150),
    dict(t=749.6, beats=4, x=0.45, word='19 YEARS OLD', size=130),
    dict(t=731.0, beats=6, x=0.5, slow=2, push=0.07)])                             # slow-motion onboard, fade, logo
if __name__ == '__main__': f1aura.render(CFG, '/dev/shm/max/out/ee_max_brazil16.mp4')

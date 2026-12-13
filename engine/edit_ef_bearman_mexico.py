"""EF - Oliver Bearman, Mexico 2025: rookie Haas fights Max and the big names up to P4 (Mon 14 Dec 18:00). f1aura engine, Murder In My Mind (Kordhell).
Source: 'Every Driver's Best Overtake' (XIEE94Lkl_Q) 106-160. Every shot <=4 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f1aura
SRC = '/home/dex/Downloads/video editing/work/src_offseason'; V = glob.glob(SRC + '/*XIEE94Lkl_Q*.mp4')[0]
T = '/home/dex/Downloads/video editing/work/dex-edits-assets/songs/trend/murder_in_my_mind_kordhell.mp3'
CFG = dict(name='ef_bearman_mexico', src=V, song=T, drop=17.0, pre=2.5, beat=0.5, drop_at=1, shots=[
    dict(t=110.4, x=0.45, word='MEXICO', size=150, push=0.08, word_dur=1.6),        # Haas wheel to wheel with the Red Bull - hook
    dict(t=124.0, beats=6, x=0.5, word='ROOKIE', size=200),                          # DROP: Bearman onboard, chaos ahead
    dict(t=142.0, beats=6, x=0.5, word='VS MAX', size=170),                          # Max onboard, stuck behind the Haas
    dict(t=137.4, beats=4, x=0.5),                                                   # aerial, the pack
    dict(t=128.0, beats=4, x=0.5, word='P4', size=220),                              # Bearman onboard, clear road
    dict(t=153.4, beats=4, x=0.8, word='SUPER SCARED', size=120, y=0.18),           # his grin after the race
    dict(t=133.4, beats=6, x=0.5, slow=2, push=0.07)])                               # slow-motion onboard, fade, logo
if __name__ == '__main__': f1aura.render(CFG, '/dev/shm/bear/out/ef_bearman_mexico.mp4')

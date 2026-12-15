"""EH - Alex Albon, Canada 2024: Williams in the wet, blind in the spray, passing cars he can barely see (Thu 17 Dec 18:00).
f1aura engine, Neon Blade (MoonDeity). Source: 'Every Driver's Best Overtake' (XIEE94Lkl_Q) 17-44. Every shot <=4 s (Content ID)."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f1aura
SRC = '/home/dex/Downloads/video editing/work/src_offseason'; V = glob.glob(SRC + '/*XIEE94Lkl_Q*.mp4')[0]
T = '/home/dex/Downloads/video editing/work/dex-edits-assets/songs/trend/neon_blade_moondeity.mp3'
CFG = dict(name='eh_albon_canada24', src=V, song=T, drop=24.85, pre=2.5, beat=0.627, drop_at=1, shots=[
    dict(t=32.3, x=0.5, word='ZERO VISIBILITY', size=120, push=0.08, word_dur=1.8),   # hook: red rain light in the spray
    dict(t=17.2, beats=5, x=0.5, word='ALBON', size=180),                             # DROP: aerial, Williams in the wet
    dict(t=22.4, beats=4, x=0.45, word='CANADA', size=170),                           # aerial down the straight
    dict(t=33.0, beats=4, x=0.5, word='BLIND', size=190),                             # onboard, past the car he can't see
    dict(t=37.2, beats=6, x=0.5, word='SEND IT', size=180),                           # onboard pass on the left
    dict(t=26.0, beats=6, x=0.5, slow=2, push=0.07)])                                  # slow aerial through the hairpin, logo
if __name__ == '__main__': f1aura.render(CFG, '/dev/shm/alb/out/eh_albon_canada24.mp4')

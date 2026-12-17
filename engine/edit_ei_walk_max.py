"""EI - WALK series #1: Max Verstappen (copy of @hamiltonedit44 'X's walk', same sound). Source: F1 Chequered Flag, Abu Dhabi 2026
raceday arrivals (3GjP6kExKKk). Intro: Max smiling at the end-of-season team photo; walk: Max arriving with Kelly Piquet."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import walk
S = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*3GjP6kExKKk*.mp4')[0]
CFG = dict(name='walk_max', intro=(S, 398.0, 0.33), beats=[4, 4, 3, 4],
           walk=[(S, 70.6, 0.72), (S, 72.8, 0.60), (S, 79.55, 0.60), (S, 84.3, 0.68), (S, 86.45, 0.68)])
if __name__ == '__main__': walk.render(CFG, '/dev/shm/walk/out/walk_max.mp4')

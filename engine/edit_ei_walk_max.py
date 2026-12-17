"""EI - WALK series #1: Max Verstappen (copy of @hamiltonedit44 'X's walk', same sound). Source: F1 Chequered Flag, Abu Dhabi 2026
raceday arrivals (3GjP6kExKKk). Intro: Max smiling at the end-of-season team photo; walk: Max arriving with Kelly Piquet."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import walk
S = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*3GjP6kExKKk*.mp4')[0]     # Abu Dhabi 2026 arrivals
G = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*1FhbdkqOGyg*.mp4')[0]     # Singapore 2026 arrivals
# v2 (Desmond: more effects, 4K look, different moments not one walk): intro = Max on stage in Singapore; walk = arriving with
# Kelly (Abu Dhabi), smiling at the camera, laughing at his team's birthday cake, close walk-in, walking with the team.
CFG = dict(name='walk_max', intro=(G, 405.5, 0.60), beats=[4, 3, 4, 4],
           walk=[(S, 70.6, 0.72), (G, 100.1, 0.55), (G, 208.0, 0.50), (S, 84.3, 0.68), (G, 107.2, 0.36)])
if __name__ == '__main__': walk.render(CFG, '/dev/shm/walk/out/walk_max.mp4')

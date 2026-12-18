"""Walk series #2: Charles Leclerc (walk.py, same sound/structure as the hamiltonedit44 refs). Mexico + Singapore 2026 arrivals."""
import glob, walk
M = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*JfRRv-Qwm9Q*.mp4')[0]   # Mexico
G = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*1FhbdkqOGyg*.mp4')[0]   # Singapore
CFG = dict(name='walk_leclerc', intro=(G, 196.0, 0.38), beats=[4, 4, 3, 4],
           walk=[(M, 31.0, 0.42), (M, 34.0, 0.40), (M, 38.6, 0.55), (M, 55.0, 0.50), (G, 85.2, 0.42)])
if __name__ == '__main__': walk.render(CFG, '/dev/shm/walk/out/walk_leclerc.mp4')

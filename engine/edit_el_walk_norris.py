"""Walk series #3: Lando Norris (walk.py). Abu Dhabi + Singapore 2026 arrivals."""
import glob, walk
A = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*3GjP6kExKKk*.mp4')[0]
G = glob.glob('/home/dex/Downloads/video editing/work/src_walk/*1FhbdkqOGyg*.mp4')[0]
CFG = dict(name='walk_norris', intro=(A, 178.0, 0.47), beats=[4, 4, 4, 3],
           walk=[(G, 130.8, 0.45), (G, 133.6, 0.45), (G, 136.6, 0.48), (G, 140.2, 0.42), (A, 169.2, 0.58)])
if __name__ == '__main__': walk.render(CFG, '/dev/shm/walk/out/walk_norris.mp4')

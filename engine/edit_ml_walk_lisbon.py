"""Movie channel walk series #2: Lisbon (walk.py, same sound/structure; Desmond Dec 18: rotate Jane, Lisbon, Cho...)."""
import walk
M = '/home/dex/Downloads/Movies edit/The mentalist/Season 5/The Mentalist-S5E%d-720P.mp4'
CFG = dict(name='walk_lisbon', mark='FEJI', intro=(M % 5, 108.3, 0.34), beats=[2, 3, 5, 3],
           walk=[(M % 4, 102.65, 0.42), (M % 1, 121.2, 0.58), (M % 4, 233.0, 0.36), (M % 4, 258.9, 0.45), (M % 6, 123.3, 0.32)])
if __name__ == '__main__': walk.render(CFG, '/dev/shm/walk/out/walk_lisbon.mp4')

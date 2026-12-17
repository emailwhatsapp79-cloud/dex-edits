"""Movie channel walk edit: 'Patrick Jane's walk' - same walk sound/structure as the hamiltonedit44 refs (walk.py)."""
import walk
M = '/home/dex/Downloads/Movies edit/The mentalist/Season 5/The Mentalist-S5E%d-720P.mp4'
E1, E2 = M % 1, M % 2
CFG = dict(name='walk_jane', mark='FEJI', intro=(E1, 97.0, 0.50), beats=[4, 4, 2, 3],
           walk=[(E1, 132.6, 0.42), (E1, 140.4, 0.40), (E1, 144.45, 0.62), (E1, 239.4, 0.36), (E2, 93.8, 0.40)])
if __name__ == '__main__': walk.render(CFG, '/dev/shm/walk/out/walk_jane.mp4')

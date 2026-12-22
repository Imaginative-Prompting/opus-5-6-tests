import numpy as np, film, cam, xform as X
from anim import cont
def bake(foc=None):
    f = np.arange(-3, film.NF+4); tau = film.story(f/film.FPS); P, fw, lens, d, roll = cam.path(tau); np.savez('work/cam.npz', f=f, P=P, Q=cont(X.quat(cam.matrix(P, fw, roll))), lens=lens, fd=d if foc is None else foc, fw=fw); return P
if __name__ == '__main__': bake(); print('camera baked')

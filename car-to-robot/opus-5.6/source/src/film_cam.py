import numpy as np
def get(fr):
    z = np.load('work/cam.npz'); i = np.searchsorted(z['f'], fr).clip(0, len(z['f'])-1); return z['P'][i], z['Q'][i], z['lens'][i], z['fd'][i]

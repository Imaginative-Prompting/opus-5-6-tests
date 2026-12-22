import numba as nb, numpy as np, time
print('threads', nb.get_num_threads())
@nb.njit(parallel=True, fastmath=True)
def k(x):
    s=np.zeros(x.shape[0])
    for i in nb.prange(x.shape[0]):
        a=0.0
        for j in range(200):
            a+=np.sqrt((x[i,0]-j*0.1)**2+(x[i,1])**2+x[i,2]**2)
        s[i]=a
    return s
x=np.random.rand(200000,3)
k(x[:10]); t=time.time()
for _ in range(20): k(x)
print('20 x 200k x 200', time.time()-t)

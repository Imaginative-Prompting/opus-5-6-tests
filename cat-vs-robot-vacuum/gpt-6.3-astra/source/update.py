from render import *
# Incremental render list for last polish pass
if __name__=='__main__':
    jobs=[frame for frame in range(total) if fromframe(frame)[0] in (0,2,4,10,11,12,13,14,15,19,21,24,26,27,28,29,32) or active(fromframe(frame)[0],fromframe(frame)[2])]
    print('Rendering',len(jobs),'frames',flush=True)
    batch(jobs,'frames',1920,1.5,13)

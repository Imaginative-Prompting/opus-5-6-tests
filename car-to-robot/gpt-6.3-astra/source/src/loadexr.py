import os, sys
sys.path.insert(0,os.path.join(os.getcwd(),'render/libs'))
import numpy as np
import OpenEXR
def readexr(path):
    parts=OpenEXR.File(path).parts
    if len(parts)==1:return next(iter(parts[0].channels.values())).pixels[:,:,2::-1].astype('f'),None
    data={p.name().split('.')[-1]: next(iter(p.channels.values())).pixels for p in parts}
    return np.ascontiguousarray(data['Combined'][:,:,2::-1],np.float32),data['Depth'].astype(np.float32)

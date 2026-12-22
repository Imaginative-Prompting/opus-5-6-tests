import os,sys
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2 as cv,numpy as np
def tone(a):
    a=a.clip(0,64)
    color=(a*(a*2.51+.03))/(a*(2.43*a+.59)+.14)
    return (color.clip(0,1)**.4545*255).astype(np.uint8)
if __name__=='__main__':
    for file in sys.argv[1:]:
        a=cv.imread(file,-1)
        cv.imwrite(file+'.jpg',tone(a),[cv.IMWRITE_JPEG_QUALITY,95])

# Look at a zoomed crop of a reference photo with a pixel grid (for measuring only).
import sys, cv2, numpy as np
def zoom(photo, x0,y0,x1,y1, step=20, W=1500, out='tests/z.png', pts=None, contrast=1.0):
    im=cv2.imread(f'reference/{photo}.jpg'); c=im[y0:y1,x0:x1]
    s=W/(x1-x0); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    c=np.clip(c.astype(float)*contrast,0,255).astype(np.uint8)
    o=c.copy()
    for x in range((x0//step+1)*step,x1,step):
        X=int((x-x0)*s); big=(x%(step*5)==0)
        cv2.line(o,(X,0),(X,c.shape[0]),(255,255,0) if big else (200,200,200),1)
    for y in range((y0//step+1)*step,y1,step):
        Y=int((y-y0)*s); big=(y%(step*5)==0)
        cv2.line(o,(0,Y),(c.shape[1],Y),(255,255,0) if big else (200,200,200),1)
    c=cv2.addWeighted(o,0.45,c,0.55,0)
    for x in range((x0//step+1)*step,x1,step):
        X=int((x-x0)*s)
        if (x//step)%2==0: cv2.putText(c,str(x),(X+2,12),cv2.FONT_HERSHEY_SIMPLEX,0.42,(0,255,255),1,cv2.LINE_AA)
    for y in range((y0//step+1)*step,y1,step):
        Y=int((y-y0)*s)
        cv2.putText(c,str(y),(2,Y-2),cv2.FONT_HERSHEY_SIMPLEX,0.42,(0,255,255),1,cv2.LINE_AA)
    if pts:
        for k,(x,y) in pts.items():
            X,Y=int((x-x0)*s),int((y-y0)*s)
            if 0<=X<c.shape[1] and 0<=Y<c.shape[0]:
                cv2.circle(c,(X,Y),4,(0,0,255),-1,cv2.LINE_AA); cv2.circle(c,(X,Y),5,(255,255,255),1,cv2.LINE_AA)
                cv2.putText(c,k,(X+6,Y-4),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,255,0),1,cv2.LINE_AA)
    cv2.imwrite(out,c)
if __name__=='__main__':
    a=sys.argv; zoom(a[1],*[int(v) for v in a[2:6]],step=int(a[6]),W=int(a[7]),out=a[8],contrast=float(a[9]) if len(a)>9 else 1.0)

import cv2, sys,glob,math,numpy as np
col,w,rows=map(int,sys.argv[1:4]); filenames=sorted(glob.glob(sys.argv[4]))
if len(sys.argv)>5:filenames=filenames[slice(*map(int,sys.argv[5:]))]
h=round(w*9/16)
for ii in range(math.ceil(len(filenames)/(col*rows))):
    imgs=np.zeros((rows*h,col*w,3),'uint8')
    for i,fn in enumerate(filenames[ii*col*rows:(ii+1)*col*rows]):
        x=i%col*w;y=i//col*h
        a=cv2.resize(cv2.imread(fn),(w,h),interpolation=cv2.INTER_AREA)
        cv2.putText(a,fn.split('/')[-1].split('.')[0],(5,16),cv2.FONT_HERSHEY_SIMPLEX,.44,(239,239,239))
        imgs[y:y+h,x:x+w]=a
    cv2.imwrite('test/g%d.png'%ii,imgs)

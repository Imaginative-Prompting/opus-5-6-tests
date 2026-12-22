import cv2,numpy as np,sys,glob
def sheet(files,ncols,w,path):
 imgs=[]
 for f in files:
  im=cv2.imread(f)
  if im is None:continue
  im=cv2.resize(im,(w,round(w*9/16)),interpolation=cv2.INTER_AREA)
  cv2.putText(im,f.split('/')[-1][:-4],(10,25),cv2.FONT_HERSHEY_DUPLEX,.52,(255,255,255))
  imgs.append(im)
 while len(imgs)%ncols:imgs.append(imgs[-1]*0)
 cv2.imwrite(path,np.vstack([np.hstack(imgs[i:i+ncols]) for i in range(0,len(imgs),ncols)]),[1,94])
if __name__=='__main__':sheet(sorted(glob.glob('tests/t*.jpg'),key=lambda f:float(f[7:-4])),3,616,'tests/board.jpg')

import sys,os; sys.path.insert(0,'src'); import face, choreo as ch, numpy as np, look, raster, cv2
F=face.Face(); raster.camera('face-front-smiling'); ims=[]; ph='face-front-shaved-head'; look.CROP[ph+'_'] = None
for lab,c in(('open',dict(relax=.3)),('b.35',dict(blink=.35)),('b.7',dict(blink=.7)),('b1',dict(blink=1.)),('b1 sq',dict(blink=1.,squint=.65,furrow=.5,browin=.6)),('T17',ch.controls(17.))):
    look.compare(F.pose(c),F.Q,[ph],'tests/_p.png',hh=1500,gz={ph:(0,0)}); im=cv2.imread('tests/_p.png'); im=im[:,im.shape[1]//2:]; h,w=im.shape[:2]; im=im[int(h*.24):int(h*.52),int(w*.26):int(w*.80)]; cv2.putText(im,lab,(8,26),0,.8,(0,0,255),2); ims.append(im)
h=min(i.shape[0] for i in ims); w=min(i.shape[1] for i in ims); ims=[i[:h,:w] for i in ims]; cv2.imwrite('tests/eyes.png',np.vstack([np.hstack(ims[:3]),np.hstack(ims[3:])])); print(h,w)

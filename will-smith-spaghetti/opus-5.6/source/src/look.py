# Clay preview next to the reference, same solved camera.
import sys, numpy as np, cv2
sys.path.insert(0,'src'); from raster import *; from labels import P
import head as H
CROP={'face-front-smiling':(150,60,1110,1300),'face-front-shaved-head':(200,60,1130,1160),'face-three-quarter-calm':(750,40,1320,720),'face-three-quarter-looking-aside':(730,40,1290,710),'arms-raised-side':(730,10,1150,470),'profile-right-standing':(700,75,1000,400)}
def sphere(c,r,n=48):
    u=np.linspace(0,np.pi,n); v=np.linspace(0,2*np.pi,2*n); U,W=np.meshgrid(u,v,indexing='ij'); d=np.stack([np.sin(U)*np.cos(W),np.sin(U)*np.sin(W),np.cos(U)],2).reshape(-1,3)
    i,j=np.meshgrid(np.arange(n-1),np.arange(2*n-1),indexing='ij'); a=(i*2*n+j).ravel(); T=np.concatenate([np.stack([a,a+2*n,a+1],1),np.stack([a+1,a+2*n,a+2*n+1],1)]); return d*r+c,T,d
def eyes(gaze=(0,0)):
    out=[]
    for s in(-1,1):
        V,T,d=sphere(H.EYE*[s,1,1],H.ER); g=np.array([np.sin(gaze[0]),np.sin(gaze[1]),1.]); g/=np.linalg.norm(g); a=np.degrees(np.arccos(np.clip(d@g,-1,1)))
        C=np.where((a<11)[:,None],[.01,.01,.01],np.where((a<27)[:,None],[.07,.035,.02],[.75,.72,.68])); out.append((V,T,C))
    return out
def compare(V,Q,views,out,col=(.42,.25,.17),hh=720,extra=(),gz={},lines=True):
    rows=[]
    for ph in views:
        c=CROP[ph]; s=hh/(c[3]-c[1]); im=clay([(V,Q,col)]+eyes(gz.get(ph,(0,0)))+list(extra),camera(ph),c,scale=s,ss=2); ref=cv2.resize(cv2.imread(f'reference/{ph}.jpg')[c[1]:c[3],c[0]:c[2]],(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA); 
        if lines:
            o=im.copy()
            for k,q in P[ph]['curves'].items():
                q=((np.array(q,float)-c[:2])*s*8).astype(np.int32); cv2.polylines(o,[q],False,(40,40,230) if (k.startswith('sil') or k=='top') else (200,190,20),1,cv2.LINE_AA,3)
            im=np.concatenate([im,o],1)
        rows.append(np.concatenate([ref,im],1))
    w=sum(r.shape[1] for r in rows); cv2.imwrite(out,np.concatenate(rows,1))
ZOOM=dict(ze=('face-three-quarter-calm',(780,250,1110,420)),zm=('face-three-quarter-calm',(820,400,1080,640)),zr=('face-three-quarter-looking-aside',(1130,350,1270,545)),zn=('face-front-smiling',(560,600,930,860)))
VIEWS=dict(a=('face-three-quarter-calm',(-.1,0)),d=('face-three-quarter-looking-aside',(-.35,0)),b=('arms-raised-side',(.2,0)),c=('face-front-shaved-head',(0,0)),e=('profile-right-standing',(0,0)),f=('face-front-smiling',(0,0)))
if __name__=='__main__':
    d=np.load(sys.argv[1] if len(sys.argv)>1 else 'work/head_raw.npz'); V,Q=d['V'].astype(float),d['Q']
    if len(sys.argv)>2 and sys.argv[2] in ZOOM: ph,c=ZOOM[sys.argv[2]]; CROP[ph]=c; compare(V,Q,[ph],f'tests/cmp_{sys.argv[2]}.png',hh=760,gz={ph:(-.1,0)}); sys.exit()
    for v in (sys.argv[2] if len(sys.argv)>2 else 'ac'): ph,g=VIEWS[v]; compare(V,Q,[ph],f'tests/cmp_{v}.png',hh=760,gz={ph:g})

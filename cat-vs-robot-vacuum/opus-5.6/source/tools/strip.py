"""strip.py out.png cols shot[:a-b[:step]] ... [w=240] [src=comp] [crop=1.6]: dense frame strips from the preview frames (or finished pictures), for checking motion. crop= follows the cat (size in multiples of its width)"""
import sys,os,cv2,numpy as np,glob,json
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src'); a=[x for x in sys.argv[1:] if '=' not in x]; o=dict(x.split('=') for x in sys.argv[1:] if '=' in x); W=int(o.get('w',240)); src=o.get('src','prev'); cols=int(a[1]); T=[]; crop=float(o.get('crop',0))
def skin(n):
    import struct; h=open(f'data/shots/{n}/cat/skin.pc2','rb').read(32); _,_,m,_,_,k=struct.unpack('<12siiffi',h); return np.memmap(f'data/shots/{n}/cat/skin.pc2',np.float32,'r',32,(k,m,3))[:,::37]
def proj(c,P,asp=16/9):
    import comp; e,r,u,f=comp.camera(c); d=P-e; z=np.maximum(d@f,.05); return np.stack([(d@r)/z*c['lens']/18*.5+.5,.5-(d@u)/z*c['lens']/18*.5*asp],-1)
for q in a[2:]:
    n,*r=q.split(':'); d=f'data/prevframes/{n}' if src=='prev' else f'render/comp/{n}'; F=sorted(int(p.split('/f')[-1][:4]) for p in glob.glob(d+'/f????.*')); 
    if r and r[0]: x=r[0].split('-'); F=[f for f in F if int(x[0])<=f<=int(x[-1])]
    F=F[::int(r[1]) if len(r)>1 else 1]
    if crop: J=json.load(open(f'data/shots/{n}/shot.json')); B=skin(n)
    if crop:
        C=[]; S=[]
        for f in F:
            p=proj(J['cam'][f],np.array(B[f],float)); C.append((p.min(0)+p.max(0))/2); S.append((p.max(0)-p.min(0)).max())
        C=np.array(C); sz=min(1.0,max(S)*crop)
    for i,f in enumerate(F):
        p=glob.glob(f'{d}/f{f:04d}.*')[0]; m=cv2.imread(p); h,w=m.shape[:2]
        if crop: cx,cy=C[i]; hw=sz*w/2; hh=hw*9/16; x0=int(np.clip(cx*w-hw,0,w-2*hw)); y0=int(np.clip(cy*h-hh,0,h-2*hh)); m=m[y0:y0+int(2*hh),x0:x0+int(2*hw)]
        m=cv2.resize(m,(W,W*9//16),interpolation=cv2.INTER_AREA if m.shape[1]>W else cv2.INTER_CUBIC); cv2.putText(m,f'{n} {f}',(3,11),0,.36,(60,230,255),1,cv2.LINE_AA); T.append(m)
while len(T)%cols: T.append(np.zeros_like(T[0]))
cv2.imwrite(a[0],np.concatenate([np.concatenate(T[i:i+cols],1) for i in range(0,len(T),cols)],0)); print(len(T))

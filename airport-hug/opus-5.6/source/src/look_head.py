import sys,time; sys.path.insert(0,'src/lib')
import importlib, numpy as np, sdf as S, view as Vw, head as H
who=sys.argv[1] if len(sys.argv)>1 else 'NORA'; h=float(sys.argv[2]) if len(sys.argv)>2 else 0.1
out=sys.argv[3] if len(sys.argv)>3 else f'work/head_{who}.png'
mode=sys.argv[4] if len(sys.argv)>4 else 'all'
C=getattr(H,who)
t=time.time()
f=lambda p:H.head_sdf(p,C)
V,Q=S.mesh(f,(-10.5,-8.2,-15.0),(10.5,18.5,14.0),h)
print(len(V),'verts',round(time.time()-t,2))
def ball(cx,r,n=48):
    u=np.linspace(0,np.pi,n); v=np.linspace(0,2*np.pi,2*n,endpoint=False)
    P=np.array([[np.sin(a)*np.cos(b),-np.cos(a),np.sin(a)*np.sin(b)] for a in u for b in v])*r
    F=[[i*2*n+j,i*2*n+(j+1)%(2*n),(i+1)*2*n+(j+1)%(2*n),(i+1)*2*n+j] for i in range(n-1) for j in range(2*n)]
    ang=np.degrees(np.arccos(np.clip(-P[:,1]/r,-1,1)))
    col=np.where(ang[:,None]<11,[[0.02,0.02,0.02]],np.where(ang[:,None]<27,[[0.16,0.09,0.05]],[[0.82,0.80,0.78]]))
    return dict(V=P+[cx,C['eye_y'],0],F=np.array(F)[:,::-1],color=col,spec=0.8)
skin=dict(V=V,F=Q,color=H.paint(V,C),spec=0.12)
eyes=[ball(C['eye_x'],C['eye_r']),ball(-C['eye_x'],C['eye_r'])]
O=[skin]+eyes
c=(0,2,-1.2)
a=[Vw.render(O,(0,-85,-1),(0,2,-1.2),20,520,640),Vw.render(O,(-52,-66,3),(0,2,-1.2),20,520,640),Vw.render(O,(-90,2,0),(0,3.5,-1.2),20,520,640)]
b=[Vw.render(O,(0,-60,-1),(0,0,-2.6),15.5,780,780),Vw.render(O,(-36,-46,3),(0,0,-2.6),15.5,780,780)]
from PIL import Image
A=Vw.sheet(a);B=Vw.sheet(b); R=Image.new('RGB',(1560,640+780)); R.paste(A,(0,0)); R.paste(B,(0,640)); R.save(out)
print('total',round(time.time()-t,2))

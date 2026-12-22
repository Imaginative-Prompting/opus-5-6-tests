"""Shoes, scarf and roll-neck: small sculpts that ride on bones."""
import numpy as np, torch, sdf as S, rig as K, math
def shoe(who):
    """left shoe in the left foot's rest frame (world rest coords, metres later). returns V,Q,mask sole"""
    b=getattr(K,who); A=b.rest[K.JI['ftL']]; boot=who=='NORA'; k=b.k; L=(27.5 if not boot else 24.6); w=4.7 if not boot else 4.0; z0=0.0; hy=A[1]+5.6*k; ty=hy-L; cx=A[0]
    heel=2.2 if not boot else 3.4
    def f(p):
        x,y,z=p; u=(hy-y)/L; xc=cx+0.55*torch.sin(torch.clamp(u,0,1)*math.pi)*1.0+0.35*u; hw=w*(0.74+0.42*torch.clamp((u-0.22)/0.42,0,1)-0.50*torch.clamp((u-0.70)/0.32,0,1)**2)
        lift=heel*torch.clamp(1-(u-0.18)/0.42,0,1); lift=torch.where(u<0.18,torch.full_like(u,heel),lift*lift*(3-2*lift/heel)/heel) ; lift=torch.clamp(lift,0,heel); spring=1.1*torch.clamp((u-0.80)/0.2,0,1)**2; zb=lift+spring
        # upper
        top=zb+1.0+6.6*torch.clamp(1-u*1.05,0,1)**0.8+2.3
        dx=torch.abs(x-xc)-hw; body=torch.maximum(dx,torch.maximum(z-top,zb+0.6-z)); q=torch.sqrt(torch.clamp((x-xc)/hw,-3,3)**2+torch.clamp((z-(zb+0.6))/(top-zb-0.6),min=0)**2+1e-6); body=(q-1)*2.6*0.9
        body=torch.maximum(body,zb+0.5-z); ends=torch.maximum(y-(hy-0.1),(ty+0.2)-y); body=S.smax(body,ends,2.6)
        if boot: body=S.smin(body,S.capsule(p,(A[0],A[1]+0.5,A[2]-1.0),(A[0],A[1]+0.8,A[2]+8.5),5.0,5.5),1.6); body=torch.maximum(body,z-(A[2]+7.0))
        else: body=S.smin(body,S.capsule(p,(A[0],A[1]+0.6,A[2]-3.5),(A[0],A[1]+0.9,A[2]+0.6),4.3,4.4),1.4); body=torch.maximum(body,z-(A[2]+0.3))
        # sole welt and heel block
        sole=torch.maximum(torch.abs(x-xc)-(hw+0.32),torch.maximum(torch.abs(z-(zb+0.35))-0.38,torch.maximum(y-(hy+0.25),(ty-0.25)-y))); r=torch.sqrt(((x-xc)/(hw+0.32))**2+(torch.clamp((u-0.80)/0.215,min=0))**2+(torch.clamp((0.13-u)/0.14,min=0))**2+1e-6); sole=S.smax(sole,(r-1)*2.5,0.25)
        hb=torch.maximum(torch.maximum(torch.abs(x-xc)-(hw*0.99),z-(heel+0.2)),torch.maximum(y-(hy+0.1),(hy-6.8)-y)); hb=torch.maximum(hb,0.02-z); hb=S.smax(hb,(r-1)*2.5,0.25)
        d=torch.minimum(S.smin(body,sole,0.12),hb); return torch.maximum(d,0.02-z)
    h=0.24; V,Q=S.mesh_ax(f,[np.arange(cx-8,cx+9,h),np.arange(ty-1.5,hy+2,h),np.arange(-0.6,A[2]+10.5,h)],relax=1); return V,Q
def neckwear(who):
    """worn at the neck, in rest world coords: PAPA a folded wool scarf, NORA a ribbed roll-neck"""
    b=getattr(K,who); N=b.rest[K.JI['neck']]; H=b.rest[K.JI['head']]; V=[];F=[]; n=150
    if who=='NORA': prof=[(6.9,-6.5),(6.2,-3.5),(5.95,-0.5),(5.9,2.2),(6.0,4.6),(6.35,5.6),(6.85,5.3),(7.05,3.8),(7.10,1.6),(7.05,-0.2),(6.7,-0.9),(6.35,-0.5)]
    else: prof=[(8.4,-7.0),(7.7,-3.6),(7.2,-1.4),(7.5,0.6),(7.1,2.4),(6.3,3.6),(5.7,3.3),(5.6,1.5),(5.7,-2)]
    P=S.catmull([(a,z,0) for a,z in prof],7); ax=(H-N)/np.linalg.norm(H-N); r=np.random.default_rng(2); ph=r.random(8)*6.28
    for i,(rr,z,_) in enumerate(P):
        for j in range(n):
            t=2*math.pi*j/n; q=rr
            if who=='NORA': q+=0.13*math.cos(t*46); z_=z
            else:
                q+=0.42*math.sin(t*3+ph[0]+z*0.35)+0.30*math.sin(t*5+ph[1]-z*0.6)+0.16*math.sin(t*9+ph[2]+z); z_=z+0.45*math.sin(t*2+ph[3])+(-1.3*max(0,-math.cos(t-math.pi/2+math.pi/2)) if 0 else 0)
            f=0.5-0.5*math.sin(t)          # 1 at the front (-y)
            V.append(N+ax*(z_-(2.6 if who=='PAPA' else 1.2)*f*(1 if z<3 else 0.6))+np.array([math.cos(t)*q,math.sin(t)*q*1.02+0.2-0.7*f,0]))
    m=len(P)
    for i in range(m-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    return np.array(V),np.array(F)
if __name__=='__main__':
    import view as Vw
    ims=[]
    for w in ('PAPA','NORA'):
        V,Q=shoe(w); np.savez(f'work/{w}_shoe.npz',V=V,Q=Q); n=neckwear(w); np.savez(f'work/{w}_neck.npz',V=n[0],Q=n[1]); c=V.mean(0); print(w,len(V),len(n[0]))
        ims+=[Vw.render([dict(V=V,F=Q,color=(.25,.16,.11) if w=='PAPA' else (.22,.13,.09),spec=.5)],c+np.array(e),c,24,420,330,ss=2) for e in ((-60,-38,24),(62,-10,14))]; c=n[0].mean(0); ims.append(Vw.render([dict(V=n[0],F=n[1],color=(.55,.18,.16) if w=='PAPA' else (.8,.76,.68))],c+np.array((-22,-62,22)),c,24,420,330,ss=2))
    Vw.sheet(ims,3).save('work/wear.png')

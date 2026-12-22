"""The owner: coat, jeans, boots, a paper bag of groceries. Faces +x, feet at the origin. Metres."""
import numpy as np
from skimage import measure
from geo import *
def sm(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cone(P,a,b,ra,rb,s=(1,1,1)):
    s=np.array(s,float); a,b=np.array(a,float)*s,np.array(b,float)*s; Q=P*s; d=b-a; h=np.clip(((Q-a)@d)/(d@d),0,1); return np.linalg.norm(Q-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
def box3(P,c,h,r,R=np.eye(3)): q=np.abs((P-np.array(c))@R)-np.array(h)+r; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def mc(f,lo,hi,h=.0085):
    lo,hi=np.array(lo,float),np.array(hi,float); n=np.ceil((hi-lo)/h).astype(int); g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1); v,t,_,_=measure.marching_cubes(f(g).astype(np.float32),0,spacing=(h,)*3); return v+lo,t.astype(np.int64)[:,::-1]
def folds(P,a,f): return a*(np.sin(P[...,2]*f+3*np.sin(P[...,1]*9+P[...,0]*7))*np.sin(P[...,0]*f*.6+P[...,1]*f*.5+1.3))
def nz(P,f,seed=0):
    """slow, uneven bumps"""
    r=np.random.default_rng(seed); o=0
    for i in range(6): k=r.normal(0,f,3); o=o+np.sin(P[...,0]*k[0]+P[...,1]*k[1]+P[...,2]*k[2]+r.uniform(0,6.28))
    return o/6
def hand(P,w,d,up,side,curl=.35,L=.074):
    """a hand from the wrist w: pointing d, back of the hand towards up, thumb on side (+1/-1)"""
    d=np.array(d,float)/np.linalg.norm(d); up=np.array(up,float); up-=d*(up@d); up/=np.linalg.norm(up); lat=np.cross(up,d)*side; w=np.array(w,float); pc=w+d*.050; q=sm(cone(P,w-d*.02,w+d*.012,.027,.028),np.minimum.reduce([cone(P,w+d*.022+lat*v,w+d*.080+lat*v*1.05,.0145,.0125) for v in (-.028,-.010,.010,.028)]),.016)
    for v,k in ((-.030,.80),(-.0105,.95),(.010,1.0),(.0295,.92)):
        a=w+d*.080+lat*v*1.05; c1,s1=np.cos(curl),np.sin(curl); m=a+(d*c1-up*s1)*L*.52*k; e=m+(d*np.cos(curl*2.3)-up*np.sin(curl*2.3))*L*.48*k; q=sm(q,sm(cone(P,a,m,.0098,.0090),cone(P,m,e,.0090,.0074),.004),.005)
    a=w+d*.020+lat*.026; m=a+(d*.62+lat*.70-up*.28)*.040; e=m+(d*.90+lat*.22-up*.36)*.030; return sm(q,sm(cone(P,a,m,.0135,.0105),cone(P,m,e,.0105,.0085),.005),.010)
def paperbag(bc,R,hx=.080,hy=.125,z0=-.185,z1=.172,nu=420,nv=130):
    """a paper bag made of sheets: flat panels, tucked-in narrow sides, a fold where it once lay flat, sharp creases, a cut top edge"""
    L=np.array([0,2*hy,2*hy+2*hx,4*hy+2*hx,4*hy+4*hx]); u=(np.arange(nu)+.5)/nu*L[-1]; C_=np.array([[hx,-hy],[hx,hy],[-hx,hy],[-hx,-hy],[hx,-hy]]); xy=np.stack([np.interp(u,L,C_[:,0]),np.interp(u,L,C_[:,1])],1); k=np.searchsorted(L,u,'right')-1; N=np.array([[1,0],[0,1],[-1,0],[0,-1]])[k].astype(float)
    ker=np.array([1,2,3,2,1])/9; pad=lambda a: np.concatenate([a[-2:],a,a[:2]]); xy=np.stack([np.convolve(pad(xy[:,i]),ker,'valid') for i in (0,1)],1); N=np.stack([np.convolve(pad(N[:,i]),ker,'valid') for i in (0,1)],1); N/=np.linalg.norm(N,axis=1)[:,None]
    v=np.linspace(0,1,nv); z=z0+(z1-z0)*v; Q=np.stack([np.repeat(xy[:,None,0],nv,1),np.repeat(xy[:,None,1],nv,1),np.repeat(z[None],nu,0)],-1); side=(np.abs(N[:,1])>.7)[:,None]; mid=np.where(side,1-np.abs(xy[:,0])[:,None]/hx,1-np.abs(xy[:,1])[:,None]/hy)
    d=-.020*mid*side*np.clip((v-.10)/.7,0,1)[None]+.007*np.sin(np.pi*np.clip(v*1.25,0,1))[None]*np.sqrt(np.clip(mid,0,1))*(~side); d=d+.0052*np.abs(nz(Q,26,8))*np.clip(mid*5,0,1)-.0032*np.exp(-((v[None]-.47-.012*np.sin(Q[...,1]*20))/.010)**2)+.0016*np.abs(nz(Q,70,9))
    V=Q+np.stack([N[:,0][:,None]*d,N[:,1][:,None]*d,0*d],-1); tooth=np.abs((np.arange(nu)*.25)%1-.5)*2; V[:,-1,2]+=.0035*tooth; V=V.reshape(-1,3); a=np.arange(nu)[:,None]*nv+np.arange(nv-1)[None]; b=((np.arange(nu)+1)%nu)[:,None]*nv+np.arange(nv-1)[None]
    F=np.concatenate([np.stack([a,b,b+1],-1).reshape(-1,3),np.stack([a,b+1,a+1],-1).reshape(-1,3)]); c=len(V); V=np.vstack([V,[[0,0,z0]]]); i0=np.arange(nu)*nv; F=np.vstack([F,np.stack([np.full(nu,c),np.roll(i0,-1),i0],1)]); return V@R.T+np.asarray(bc),F.astype(np.int64)
def build():
    o=[]
    def jeans(P):
        d=9.; z=P[...,2]
        for s,x,kx in ((1,-.05,.0),(-1,.10,.085)): l=sm(cone(P,(0,.088*s,.92),(kx,.100*s,.50),.090,.0735),cone(P,(kx,.100*s,.50),(x-.012,.108*s,.075),.0735,.0715),.010); d=np.minimum(d,l)
        ank=np.clip((.24-z)/.13,0,1); knee=np.exp(-((z-.49)/.07)**2)*np.clip(.5-P[...,0]*8,0,1); return d+.0035*nz(P,16,2)+.0055*ank*np.sin(z*88+5*nz(P,9,3)+P[...,1]*22)*(.55+.45*nz(P,14,4))+.0045*knee*np.sin(z*75+P[...,1]*30)
    def boots(P):
        d=9.
        for s,x in ((1,-.05),(-1,.10)): q=sm(cone(P,(x-.01,.108*s,.14),(x-.02,.108*s,.05),.050,.052),cone(P,(x-.03,.108*s,.050),(x+.145,.118*s,.036),.050,.040),.03); d=np.minimum(d,np.maximum(q,.012-P[...,2]))
        return d
    def soles(P):
        d=9.
        for s,x in ((1,-.05),(-1,.10)): d=np.minimum(d,np.maximum(np.minimum(cone(P*[1,1,0],(x-.03,.108*s,0),(x+.145,.118*s,0),.053,.047),9),np.abs(P[...,2]-.010)-.010))
        return d
    def coat(P):
        t=cone(P,(0,0,.74),(0,0,1.36),.165,.155,(1.12,.86,1)); hem=np.maximum(cone(P,(0,0,.64),(0,0,1.0),.200,.150,(1.10,.90,1)),.66-P[...,2]); d=sm(t,hem,.05); d=sm(d,cone(P,(0,-.13,1.40),(0,.13,1.40),.085,.085),.07)
        for q in (((0,.20,1.40),(.0,.292,1.13),(.24,.250,1.10)),((0,-.20,1.40),(-.03,-.27,1.12),(.05,-.265,.86))): d=sm(d,sm(cone(P,q[0],q[1],.066,.056),cone(P,q[1],q[2],.056,.047),.02),.03)
        v=np.clip((.86-P[...,2])/.20,0,1); gap=np.maximum(np.abs(P[...,1]-.02)-.060*v+.012*np.clip(1-v*7,0,1),.09-P[...,0]); d=np.maximum(d,.668+.004*np.sin(P[...,1]*17+1)-P[...,2]); d=np.maximum(d,-gap); groove=np.exp(-((P[...,1]-.045-.02*v)/.0035)**2)*(P[...,0]>.05); d=d+.0035*groove+.0045*nz(P,13,5)+.002*np.sin(P[...,2]*31+4*nz(P,8,6))*np.exp(-((P[...,2]-1.02)/.16)**2)
        for s in (1,-1): pk=box3(P,(.158,.112*s,.915),(.020,.062,.022),.006,Rz(np.radians(24*s))); d=np.minimum(d,pk)
        for c,e in (((.20,.255,1.098),(.245,.249,1.10)),((.032,-.266,.905),(.043,-.265,.872))): d=sm(d,cone(P,c,e,.052,.053),.004)
        return d
    def scarf(P): r=np.hypot(P[...,0]-.01,P[...,1]*.95); return np.hypot(r-.075,(P[...,2]-1.475)*.75)-.040+folds(P,.004,80)
    def skin(P):
        d=sm(cone(P,(.01,0,1.44),(.015,0,1.60),.055,.055),cone(P,(.025,0,1.615),(.012,0,1.70),.066,.088),.03); d=sm(d,cone(P,(.095,0,1.645),(.112,0,1.628),.012,.014),.015)
        d=np.minimum(d,hand(P,(.050,-.264,.850),(.16,.02,-1),(.05,-1,0),1,.32)); d=np.minimum(d,hand(P,(.292,.243,1.10),(.62,-.80,-.02),(.80,.60,.05),-1,.30))
        return d
    def hair(P): d=cone(P,(-.018,0,1.705),(-.03,0,1.68),.103,.096); d=np.maximum(d,-(cone(P,(.115,0,1.63),(.09,0,1.60),.085,.08))); return sm(d,cone(P,(-.10,0,1.79),(-.11,0,1.80),.045,.045),.02)+.003*np.sin(P[...,1]*160+P[...,2]*30)
    R=Rz(np.radians(12))@Ry(np.radians(-6)); bc=np.array([.275,.055,1.20])
    def buttons(P): d=9.; return np.minimum.reduce([np.maximum(np.hypot(P[...,1]-.022,P[...,2]-z)-.011,np.abs(P[...,0]-x)-.006) for z,x in ((1.00,.172),(1.12,.166),(1.24,.158))])
    lo,hi=(-.32,-.40,0.),(.36,.40,1.50); o+=[(mc(jeans,(-.2,-.25,.05),(.3,.25,1.0)),'jeans'),(mc(boots,(-.2,-.22,-.01),(.32,.22,.22),.006),'boot'),(mc(soles,(-.2,-.22,-.01),(.32,.22,.03),.005),'sole'),(mc(coat,lo,(.36,.40,1.56),.0062),'coat'),(mc(scarf,(-.16,-.17,1.38),(.18,.17,1.58),.006),'scarf'),(mc(skin,(-.12,-.34,.66),(.46,.34,1.84),.005),'skin'),(mc(buttons,(.13,-.01,.97),(.20,.06,1.27),.004),'boot'),(mc(hair,(-.20,-.15,1.52),(.14,.15,1.88),.006),'hair'),(paperbag(bc,R),'kraft')]
    o.append((move(lathe(fillet([(0,0),(.022,.004),(.030,.05),(.030,.36),(.018,.42),(0,.43)],.01,4),20),bc+[-.02,.05,-.05],Rx(np.radians(-9))@Ry(np.radians(7))),'crust'))
    for i in range(5): o.append((move(tube([(0,0,0),(.004,.004*i-.008,.12),(.012*(i-2),.01*i-.02,.27)],[.009,.007,.003],8),bc+[.02+.008*i,-.055+.012*i,.02]),'stem'))
    r=np.random.default_rng(4)
    for i in range(26): a=r.uniform(0,6.28); o.append((move(sphere(.020,8,6,s=(1,.35,.7)),bc+[.035+r.normal(0,.03),-.03+r.normal(0,.035),.27+r.normal(0,.03)],Rz(a)@Ry(r.uniform(-1,1))),'leaf'))
    return o
if __name__=='__main__':
    import raster; from PIL import Image; P=build(); C=dict(jeans=(.2,.28,.42),boot=(.4,.25,.15),sole=(.15,.13,.12),coat=(.24,.29,.36),scarf=(.7,.2,.18),skin=(.85,.62,.5),hair=(.25,.15,.1),kraft=(.72,.56,.38),crust=(.8,.55,.3),stem=(.5,.7,.3),leaf=(.3,.55,.2)); M=[(v,f,C[m]) for (v,f),m in P]; print(sum(len(q[0][1]) for q in P),'tris')
    Image.fromarray(raster.grid([raster.render(M,e,(0,0,.92),fov=38,W=420,H=640) for e in ((3,0,1.0),(2.2,2,1.1),(2.6,-1.6,.4),(-2.6,-1.6,1.4))],4)).save('test/owner.png')

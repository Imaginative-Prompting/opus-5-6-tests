"""Poses the whole cat for a list of frames and writes point caches Blender can play (metres)."""
import numpy as np, struct, os, time
from catskel import *
import catrig as cr, catparts as cp
CM=0.01
class PC2:
    def __init__(s,path,n,nf,start=1): s.f=open(path,'wb'); s.f.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,n,float(start),1.0,nf)); s.n=n
    def add(s,V): assert len(V)==s.n; s.f.write(np.asarray(V,np.float32).tobytes())
    def close(s): s.f.close()
MATS=['nose','tooth','tongue','claw','pad','whisker']
class CatBake:
    def __init__(s):
        d=np.load('data/cat_surface.npz'); s.V=d['V']; s.part=d['part']; s.aux=d['aux']; s.cat=cr.Cat(); s.ns=len(s.cat.V); P=cp.build(); s.P=P; V=s.cat.V; W=s.cat.W
        q=HEAD0+(V-HEAD0)/HS-HC; h=W[:,IDX['head']]; aq=np.abs(q[:,1]); sy=np.sign(q[:,1]); G=lambda c,r: np.exp(-(((np.stack([q[:,0],aq,q[:,2]],1)-c)/r)**2).sum(1))
        s.sn=(G((3.3,.85,-1.35),1.15)[:,None]*np.stack([-.22+0*sy,.06*sy,.46+0*sy],1)+G((1.6,2.5,-.5),1.1)[:,None]*np.stack([-.1+0*sy,.22*sy,.22+0*sy],1))*h[:,None]*HS
        import catfur; N=catfur.vnormals(V,s.cat.F); tr=W[:,[IDX[f'spine{i}'] for i in (1,2,3)]].sum(1); s.br=N*(tr*np.exp(-((V[:,0]-13)/8.5)**2)*np.clip((23-V[:,2])/5,0,1))[:,None]*0.36
        s.bits=[]; F=[]; M=[]; n=0
        for k,(v,f,b,m,e) in P.items():
            if m in ('ear','lid'): continue
            s.bits.append((k,v,IDX[b],e)); F.append(f+n); M.append(np.full(len(f),MATS.index(m))); n+=len(v)
        s.wh=[]
        for sd,p,r,kind in cp.whiskers(): v,f=cp.tube(p,r,5); s.wh.append((sd,v,p,kind)); F.append(f+n); M.append(np.full(len(f),5)); n+=len(v)
        s.bF=np.concatenate(F); s.bM=np.concatenate(M); s.nb=n; s.eV,s.eF,s.eU,s.eM,s.eS=cp.eyes(); s.clawdir={}
        np.savez('data/cat_bits.npz',bF=s.bF.astype(np.int32),bM=s.bM,nb=n,eF=s.eF.astype(np.int32),eU=s.eU,eM=s.eM,ne=len(s.eV),eV=(s.eV*CM).astype(np.float32))
        s.wq=None; s.wv=None
    def pose(s,c,feet,wlag=(0,0)):
        R,T,info=cr.solve(c,feet); return s.pose_rt(c,R,T,wlag,info)
    def pose_rt(s,c,R,T,wlag=(0,0),info=None):
        g=lambda k: c[k] if k in c else cr.DEF[k]; V=s.cat.V+s.sn*g('snarl')+s.br*g('breath'); X=s.cat.deform(R,T,V); O=[X]; h=IDX['head']; hd=lambda v: (v-HEADS[h])@R[h].T+T[h]
        for sd in 'LR': i=IDX['ear'+sd]; v=s.P['ear'+sd][0]; O.append((v-HEADS[i])@R[i].T+T[i])
        for sd,sg in (('L',1),('R',-1)): sq=g('snarl'); O.append(hd(hs(cp.lid(sg,g('lidu'+sd) if 'lidu'+sd in c else g('lidu'),(g('lidl'+sd) if 'lidl'+sd in c else g('lidl'))-.15*sq))))
        B=[]
        for k,v,i,e in s.bits:
            if k.startswith('claw'): L_=g('claw'); d=v[-1]-e['base']; d=d/np.linalg.norm(d); v=v-d*(0.80*(1-L_))
            if k=='nose': v=v+np.array([-.03,0,.16])*g('snarl')
            if k=='tongue' and c.get('tong',0)>.01: f_=np.clip((v[:,0]-v[:,0].min())/np.ptp(v[:,0]),0,1)[:,None]; v=v+f_**1.5*np.array([1.75,0,-.25])*c['tong']+f_**3*np.array([0,0,-.9])*c['tong']
            B.append((v-HEADS[i])@R[i].T+T[i])
        for sd,v,p,kind in s.wh:
            sg=1 if sd=='L' else -1; a=np.radians(g('wh')+wlag[0])*(1 if kind=='pad' else .4); b=np.radians(wlag[1]); r0=p[0]; q=v-r0; f=(np.linalg.norm(q,axis=1)/4.5)[:,None]**.6; q=q*(1-f)+(q@(cr.Rz(-a*sg)@cr.Ry(-b)).T)*f if (a or b) else q
            if kind=='pad': r0=r0+np.array([-.12,.04*sg,.34])*g('snarl')
            B.append(hd(q+r0))
        E=s.eV.copy()
        for sg in (1,-1):
            c0=cp.eyecenter(sg)[0]; m=s.eS==sg; Rg=cr.Rz(np.radians(g('gx')))@cr.Ry(-np.radians(g('gy'))); E[m]=(E[m]-c0)@Rg.T+c0
        return np.concatenate(O)*CM,np.concatenate(B)*CM,hd(E)*CM,(R,T,info)
    def bake(s,frames,outdir,start=1,org=(0,0,0)):
        """frames: list of (controls, feet). positions are cm in world space; org (m) is added"""
        os.makedirs(outdir,exist_ok=True); n=len(frames); A=PC2(outdir+'/skin.pc2',len(s.V),n,start); B=PC2(outdir+'/bits.pc2',s.nb,n,start); E=PC2(outdir+'/eyes.pc2',len(s.eV),n,start); org=np.asarray(org,float); pr={k:[] for k in ('pupil','puff','puffb','shine')}; hd=[]
        from concurrent.futures import ThreadPoolExecutor
        def one(fr): c=fr[0]; return s.pose(c,fr[1],c.get('wlag',(0,0))) if len(fr)==2 else s.pose_rt(*fr)
        ex=ThreadPoolExecutor(8); 
        for fr,(x,b,e,(R,T,_)) in zip(frames,ex.map(one,frames)):
            c=fr[0]; A.add(x+org); B.add(b+org); E.add(e+org); hd.append(np.r_[T[IDX['head']]*CM+org,R[IDX['head']].ravel()])
            for k in pr: pr[k].append(c.get(k,cr.DEF.get(k,0)))
        for q in (A,B,E): q.close()
        np.savez(outdir+'/props.npz',start=start,n=n,head=np.array(hd),**{k:np.array(v,float) for k,v in pr.items()})
if __name__=='__main__':
    t=time.time(); b=CatBake(); print('init',round(time.time()-t,2)); L=cr.L; st=cr.stand()
    def fs(fx,fy,hx,hy,mt,kout): return {'LF':dict(p=L(FBALL,1)+[fx,-fy,0]),'RF':dict(p=L(FBALL,-1)+[fx,fy,0]),'LH':dict(p=L(HBALL,1)+[hx,hy,0],mt=mt,kout=kout),'RH':dict(p=L(HBALL,-1)+[hx,-hy,0],mt=mt,kout=kout)}
    sit=dict(z=6.8,pitch=47,arch=46,npitch=24,hpitch=-2,tup=-40,tcurl=30,tside=30,tscurl=190,lidu=1,lidl=1,pupil=.55); cro=dict(z=9.5,arch=22,pitch=3,npitch=-6,tup=-14,lidu=1,lidl=1,pupil=.85)
    hall=dict(z=24,arch=95,tup=118,tcurl=-70,npitch=12,hpitch=-6,hyaw=-50,nyaw=-35,jaw=30,eflatL=.9,eflatR=.9,puff=1,puffb=1,snarl=1,lidu=.9,lidl=.7,pupil=.95,claw=1,wh=-15); fh={k:dict(p=v['p']+np.array([-9 if k[1]=='F' else 4,0,0])) for k,v in st.items()}
    b.bake([(dict(lidu=.9,lidl=.9),st),(sit,fs(-11.0,.8,8.6,1.2,-72,14)),(hall,fh),(cro,fs(1,0,4.5,.4,None,12))],'data/lookdev')

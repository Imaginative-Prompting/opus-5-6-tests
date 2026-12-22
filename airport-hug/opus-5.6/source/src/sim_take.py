"""Cloth for the reunion. sim_take.py papa|nora|hug  -> work/sim/<part>_x.npy (frames, verts, 3) float32 + times
papa, nora: each alone from T0 to JOIN (run side by side); hug: all four garments together from JOIN on, starting from both ends."""
import sys,os,time; sys.path.insert(0,'src/lib')
import numpy as np, rig as K, cloth as CL, perf as PF, handplay as HP
from collections import OrderedDict
JOIN=8.90
from sim_common import HUG
def grid(a,b):
    """sample times: 48 per second, 96 through the impact"""
    T=[a]
    while T[-1]<b-1e-6: t=T[-1]; T.append(round(t+(1/96 if 9.0-1e-6<=t<10.7-1e-6 else 1/48),6))
    return np.array(T)
def garments(who,k):
    z=np.load(f'work/{who}_coat.npz'); q=np.load(f'work/{who}_pants.npz'); g=[dict(V=z['V'],F=z['F'],X0=z['X0'],body=k,bend=np.where(z['part']==1,3.0,1.0),links=z['links']),dict(V=q['V'],F=q['F'],body=k,bend=0.8)]
    near=np.where((z['part']==1)&(z['row']<=z['stand']))[0]; fall=np.where((z['part']==1)&(z['row']>z['stand']))[0]; COL_[who]=fall; k_=1 if who=='PAPA' else 166/178; zc=z['V'][:,2]; low=np.clip((112*k_-zc)/10,0,1); g[0]['thick']=np.where(z['part']==1,0.55,0.75+0.85*low); g[1]['thick']=np.full(len(q['V']),0.42); return g,np.unique(np.r_[z['neck'],near]),q['waist']
COL_={}
def pins(who,g,neck,waist,off,RP):
    b=K.PAPA if who=='PAPA' else K.NORA; R,P=RP; ch,hp=K.JI['chest'],0; r0=b.rest; return np.r_[neck+off[0],COL_[who]+off[0],waist+off[1]],np.vstack([(g[0]['V'][neck]-r0[ch])@R[ch].T+P[ch],(g[0]['V'][COL_[who]]-r0[ch])@R[ch].T+P[ch],(g[1]['V'][waist]-r0[hp])@R[hp].T+P[hp]]),np.r_[np.full(len(neck),0.35),np.full(len(COL_[who]),0.022),np.full(len(waist),0.30)]
def caps(who,k,RP,hands):
    b=K.PAPA if who=='PAPA' else K.NORA; c=[b.capsules(*RP)]
    for s in 'LR': c.append(HP.finger_caps(who,s,hands[s],RP))
    c=[np.concatenate([x[i] for x in c]) for i in range(5)]; return tuple(c)+(np.full(len(c[0]),k),)
def state(who,t):
    return PF.pose(who,t)[0]
def rest_to(b,RP,u):
    """from the garment's rest pose into the first pose of the take"""
    R,P=RP; Rl=[K.slerpR(np.eye(3),(R[K.PAR[i]].T@R[i]) if K.PAR[i]>=0 else R[i],u) for i in range(len(K.J))]; root=np.r_[P[0][:2],b.rest[0][2]*(1-u)+P[0][2]*u]; return b.fk(Rl,root)
def join(cs): return tuple(np.concatenate([c[i] for c in cs]) for i in range(6))
def stretch(C,rest):
    e=C.E[C.S>0.8]; l=np.linalg.norm(C.x[e[:,0]]-C.x[e[:,1]],axis=1)/np.maximum(np.linalg.norm(rest[e[:,0]]-rest[e[:,1]],axis=1),1e-6); return np.percentile(l,[1,50,99]).round(2)
def solo(who,t0,t1,out):
    k=0 if who=='PAPA' else 1; b=K.PAPA if k==0 else K.NORA; g,neck,waist=garments(who,k); C=CL.Cloth(g,sub=12); C.mask[:,1-k]=0; off=[r[0] for r in C.rng]; T=grid(t0,t1); H=lambda t:{s:HP.fingers(who,s,t) for s in 'LR'}; h0=H(T[0]); RP0=state(who,T[0]); u=lambda x:x*x*(3-2*x)
    prev=rest_to(b,RP0,0.0); C.x+=prev[1][0]-b.rest[0]; N=44
    for i in range(1,N+1):
        cur=rest_to(b,RP0,u(min(1,i/34))); i0,a0,w=pins(who,g,neck,waist,off,prev); _,a1,_=pins(who,g,neck,waist,off,cur); C.frame(caps(who,k,prev,h0),caps(who,k,cur,h0),1/36,(i0,a0,a1,w)); prev=cur
    X=np.zeros((len(T),C.n,3),np.float32); X[0]=C.x; hp=h0; tt=time.time()
    for i in range(1,len(T)):
        cur=state(who,T[i]); h=H(T[i]); i0,a0,w=pins(who,g,neck,waist,off,prev); _,a1,_=pins(who,g,neck,waist,off,cur); C.frame(caps(who,k,prev,hp),caps(who,k,cur,h),T[i]-T[i-1],(i0,a0,a1,w)); prev=cur; hp=h; X[i]=C.x
        if i%100==0: print(who,i,len(T),round((time.time()-tt)/i,3),'s/step',stretch(C,C.rest),'nan' if np.isnan(C.x).any() else '',flush=True)
    os.makedirs('work/sim',exist_ok=True); np.save(f'work/sim/{out}_x.npy',X); np.savez(f'work/sim/{out}_end.npz',x=C.x,v=C.v,t=T); print(who,'done',len(T),round(time.time()-tt,1),stretch(C,C.rest))
def hug(t1):
    a,b=np.load('work/sim/papa_end.npz'),np.load('work/sim/nora_end.npz'); ga,na,wa=garments('PAPA',0); gb,nb_,wb=garments('NORA',1); C=CL.Cloth(ga+gb,sub=12); C.x[:]=np.vstack([a['x'],b['x']]); C.v[:]=np.vstack([a['v'],b['v']]); off=[r[0] for r in C.rng]; T=grid(JOIN,t1); npa=len(a['x'])
    def st(t):
        A,B=state('PAPA',t),state('NORA',t); ca,cb=K.PAPA.capsules(*A),K.NORA.capsules(*B); hA={s:HP.fingers('PAPA',s,t,A,cb) for s in 'LR'}; hB={s:HP.fingers('NORA',s,t,B,ca) for s in 'LR'}; p1=pins('PAPA',ga,na,wa,off[:2],A); p2=pins('NORA',gb,nb_,wb,off[2:],B)
        return join([caps('PAPA',0,A,hA),caps('NORA',1,B,hB)]),tuple(np.concatenate([p1[i],p2[i]]) for i in range(3)),(B,hB)
    prev=st(T[0]); X=np.zeros((len(T),C.n,3),np.float32); X[0]=C.x; grips={}; tt=time.time(); coat=slice(*C.rng[0]); os.makedirs('work/sim',exist_ok=True)
    for i in range(1,len(T)):
        if os.path.exists('work/sim/STOP'): print('stopped'); return
        t=T[i]; cur=st(t); idx=[prev[1][0]];p0=[prev[1][1]];p1=[cur[1][1]];w=[prev[1][2]]
        for s,tg in (('R',10.80),('L',11.05)):
            # her fingertips take hold of his coat and carry it with them
            if t>=tg:
                padp=HP.pads('NORA',s,prev[2][1][s],prev[2][0]); padc=HP.pads('NORA',s,cur[2][1][s],cur[2][0])
                if s not in grips:
                    Xc=C.x[coat]; gi=[];gf=[];go=[]
                    for f in range(5):
                        d=np.linalg.norm(Xc-padp[f],axis=1); q=np.where(d<1.55)[0]; q=q[np.argsort(d[q])[:9]]; gi+=list(q);gf+=[f]*len(q)
                    grips[s]=(np.array(gi,int),np.array(gf,int),Xc[np.array(gi,int)]-padp[np.array(gf,int)]); print('grip',s,'holds',len(gi),'points',flush=True)
                gi,gf,go=grips[s]; idx.append(gi+C.rng[0][0]); p0.append(padp[gf]+go); p1.append(padc[gf]+go); w.append(np.full(len(gi),0.55*min(1,(t-tg)/0.12)))
        C.sub=12 if t<11.3 else 8
        C.frame(prev[0],cur[0],T[i]-T[i-1],(np.concatenate(idx),np.vstack(p0),np.vstack(p1),np.concatenate(w))); prev=cur; X[i]=C.x
        if i%60==0: print('hug',round(float(t),2),i,len(T),round((time.time()-tt)/i,3),'s/step',stretch(C,C.rest),'nan' if np.isnan(C.x).any() else '',flush=True)
        if i%200==0: np.save(f'work/sim/{HUG}_x.npy',X[:i+1]); np.save(f'work/sim/{HUG}_t.npy',T[:i+1])
    np.save(f'work/sim/{HUG}_x.npy',X); np.save(f'work/sim/{HUG}_t.npy',T); np.savez(f'work/sim/{HUG}_rng.npz',rng=np.array(C.rng)); print('done',len(T),round(time.time()-tt,1))
def legs(t1):
    """her jeans alone through the hug, picked up exactly where her solo run stopped (the joint take began one step early and her calf went through the cloth)"""
    b=np.load('work/sim/nora_end.npz'); gb,nb_,wb=garments('NORA',1); nc=len(gb[0]['V']); C=CL.Cloth([gb[1]],sub=12); C.x[:]=b['x'][nc:]; C.v[:]=b['v'][nc:]; t0=float(b['t'][-1]); T=np.r_[t0,[t for t in np.load(f'work/sim/{HUG}_t.npy') if t>t0+.004]]
    def pin(RP): R,P=RP; r0=K.NORA.rest; return wb,(gb[1]['V'][wb]-r0[0])@R[0].T+P[0],np.full(len(wb),.30)
    def st(t):
        A,B=state('PAPA',t),state('NORA',t); ca=K.PAPA.capsules(*A)+(np.zeros(1),); cb=K.NORA.capsules(*B); c=[np.concatenate([x,y]) for x,y in zip(ca[:5],cb[:5])]; return tuple(c)+(np.r_[np.zeros(len(ca[0]),int),np.ones(len(cb[0]),int)],),pin(B)
    prev=st(T[0]); X=np.zeros((len(T),C.n,3),np.float32); X[0]=C.x; tt=time.time()
    for i in range(1,len(T)):
        cur=st(T[i]); C.sub=12 if T[i]<11.3 else 8; C.frame(prev[0],cur[0],T[i]-T[i-1],(prev[1][0],prev[1][1],cur[1][1],cur[1][2])); prev=cur; X[i]=C.x
        if i%100==0: print('legs',round(float(T[i]),2),i,len(T),round((time.time()-tt)/i,3),'s/step',stretch(C,C.rest),'nan' if np.isnan(C.x).any() else '',flush=True)
    np.save('work/sim/legs_x.npy',X); np.save('work/sim/legs_t.npy',T); print('legs done',len(T),round(time.time()-tt,1))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='legs': legs(99); sys.exit()
    if m=='papa': solo('PAPA',PF.T0,JOIN,'papa')
    elif m[:5]=='papa_':          # his solo run in three stretches side by side; no shot crosses a seam
        a,b=dict(a=(0,214),b=(188,398),c=(384,471))[m[5]]; solo('PAPA',PF.T0+a/48,PF.T0+b/48,m)
    elif m=='stitch':
        X=[];Tt=[]
        for q,lo,hi in (('a',-9,3.85),('b',3.85,7.65),('c',7.65,99)): t=np.load(f'work/sim/papa_{q}_end.npz')['t']; k=(t>=lo)&(t<hi); X.append(np.load(f'work/sim/papa_{q}_x.npy')[k]); Tt.append(t[k])
        Tt=np.concatenate(Tt); np.save('work/sim/papa_x.npy',np.concatenate(X)); np.savez('work/sim/papa_end.npz',t=Tt); print('stitched',len(Tt),np.diff(Tt).min().round(4),np.diff(Tt).max().round(4))
    elif m=='nora': solo('NORA',PF.T0,JOIN,'nora')
    else: hug(float(sys.argv[2]) if len(sys.argv)>2 else PF.T1-0.06)

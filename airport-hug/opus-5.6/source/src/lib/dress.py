"""Everything one lead wears and is, at a moment of the take, in world cm."""
import numpy as np, math, os, rig as K, perf as PF, cast, people, face, hand as HD, handplay as HP, sim_common as SC, view as Vw, groom as G, trim as TM
import scipy.sparse as sp
from scipy.spatial import cKDTree
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def rmat(yaw,pitch):
    a,b=math.radians(yaw),math.radians(-pitch); return np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])@np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])
def capsurf(X,caps,idx,grow=0.0):
    """signed distance and direction to a union of capsules"""
    A,ra,B,rb=caps[:4]; best=np.full(len(X),1e9); N=np.zeros_like(X)
    for i in idx:
        ab=B[i]-A[i]; h=np.clip(((X-A[i])@ab)/(ab@ab+1e-9),0,1); v=X-A[i]-h[:,None]*ab; l=np.linalg.norm(v,axis=1)+1e-9; d=l-(ra[i]+(rb[i]-ra[i])*h)-grow; m=d<best; best[m]=d[m]; N[m]=(v/l[:,None])[m]
    return best,N
def teeth(C):
    """upper and lower rows as smooth crowns set along a dental arch, head space"""
    mz,my,mb=C['mouth_z'],C['mouth_y'],C['mouth_back']; out=[]
    for up in (1,0):
        V=[];F=[];o=0; W=[.86,.68,.78,.66,.62,.70] if up else [.54,.60,.68,.64,.62,.72]; Hh=[.98,.86,.96,.78,.70,.62] if up else [.78,.80,.86,.76,.70,.62]; aw,dp=(2.62,3.5) if up else (2.42,3.3)
        th=np.linspace(0,1.55,400); px,py=aw*np.sin(th),dp*(1-np.cos(th)); al=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(py)))]; s_=0.0
        for w,h in zip(W,Hh):
            q=float(np.interp(s_+w/2,al,th)); cx,cy=aw*math.sin(q),dp*(1-math.cos(q)); tx,ty=aw*math.cos(q),dp*math.sin(q); l=math.hypot(tx,ty); tx/=l; ty/=l
            for sd in (1,-1):
                n=9; m=9; u=np.linspace(-1,1,n); v=np.linspace(0,1,m); U,Vv=np.meshgrid(u,v); bul=(1-np.abs(U)**3.2*0.55)*(1-0.35*np.abs(2*Vv-0.8)**3); a=U*w*0.495*(1-0.10*(1-Vv)); g=0.36*bul-0.36
                X=sd*(cx+tx*a+ty*g); Y=my+0.62+cy+ty*a-tx*g+(0.10 if not up else 0); Z=(mz+0.30-h*Vv+0.05*np.abs(U)**3*(Vv>0.9)) if up else (mz-0.62+h*Vv-0.28)
                P=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(n*m).reshape(m,n); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); V.append(P);F.append((f if sd>0 else f[:,::-1])+o);o+=n*m
            s_+=w
        out.append((np.vstack(V),np.vstack(F)))
    return out
class Dress:
    def __init__(s,who,sim=True):
        s.who=who; s.b=cast.BODY[who]; s.L=people.Lead(who); s.H=HD.Hand(who); z=np.load(f'work/{who}_shoe.npz'); s.sv,s.sq=z['V'],z['Q']; z=np.load(f'work/{who}_neck.npz'); s.nv,s.nq=z['V'],z['Q']; c=np.load(f'work/{who}_coat.npz'); s.cv,s.cf=c['V'],c['F']; q=np.load(f'work/{who}_pants.npz'); s.pv,s.pf=q['V'],q['F']; s.trim=TM.Trim(who,s.cv,s.cf,c['part'],c['buttons'])
        fl=np.where((c['part']==1)&(c['row']>c['stand']))[0]; s.cfall=fl; s.cfix=s.cv[fl].copy(); near=np.where((c['part']==0)&(s.cv[:,2]>s.cv[fl][:,2].min()-10)&(np.abs(s.cv[:,0])<21))[0]; m=np.full(len(s.cv),-1); m[near]=np.arange(len(near)); f=m[s.cf]; s.cbf=f[(f>=0).all(1)]; s.cbody=near
        r=c['row'][fl]; s.cgap=0.62+0.10*(r-r.min())/max(r.max()-r.min(),1); m=np.full(len(s.cv),-1); m[fl]=np.arange(len(fl)); f=m[s.cf]; f=f[(f>=0).all(1)]; e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); A=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(fl),len(fl))).tocsr(); A.data[:]=1; s.cA=(sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A).tocsr()
        n_=np.zeros(len(fl)); ed=np.sort(e,1); u_,ct=np.unique(ed,axis=0,return_counts=True); n_[u_[ct==1].ravel()]=1; s.cin=n_<.5
        s.sims={}; s.e0=s.b.rest[K.JI['head']]+cast.EYE[who]; V=s.L.V; s.wn=ss(-13.2,-7.2,V[:,2]+0.30*(V[:,1]-1.0))[:,None]; s.T=teeth(s.L.C); Q=s.L.Q; n=len(V); Ee=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); A=sp.coo_matrix((np.ones(2*len(Ee)),(np.r_[Ee[:,0],Ee[:,1]],np.r_[Ee[:,1],Ee[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; s.A=(sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A).tocsr()
        N=s.b.rest[K.JI['neck']]; H=s.b.rest[K.JI['head']]; s.wk=ss(-3.0,6.5,(s.nv-N)@((H-N)/np.linalg.norm(H-N)))[:,None]; s.nm=(len(s.nv)//150,150)
        fn='work/pony.npz'; s.pony=np.load(fn) if who=='NORA' and os.path.exists(fn) else None
    def sim(s,t):
        p='hug' if t>=8.9 else s.who.lower()
        def neat(c):
            """before the embrace the turned-down collar keeps its tailored shape, lying on the coat"""
            w=1-float(ss(8.45,8.9,t))
            if w<=0: return c
            R,P=PF.pose(s.who,t)[0]; k=K.JI['chest']; c=np.array(c,float); X=(s.cfix-s.b.rest[k])@R[k].T+P[k]; bi=s.cbody; B=c[bi]; F=s.cbf; a,b_,d_=B[F[:,0]],B[F[:,1]],B[F[:,2]]; fn=np.cross(b_-a,d_-a); N=np.zeros_like(B); [np.add.at(N,F[:,j],fn) for j in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
            T=cKDTree(B)
            for _ in range(2):
                D,j=T.query(X,k=5); w5=1/(D+.3); w5/=w5.sum(1,keepdims=True); sd=(((X[:,None]-B[j])*N[j]).sum(2)*w5).sum(1); n_=(N[j]*w5[...,None]).sum(1); push=np.maximum(s.cgap-sd,0)*(D[:,0]<6); push=0.5*push+0.5*(s.cA@push); X=X+n_*np.maximum(push,np.maximum(s.cgap*.8-sd,0)*(D[:,0]<6))[:,None]
            for _ in range(5): X=0.45*X+0.55*np.where(s.cin[:,None],s.cA@X,X)
            c[s.cfall]=c[s.cfall]*(1-w)+X*w; return c
        def get(q,x):
            if q not in s.sims: s.sims[q]=SC.Sim(q)
            return s.sims[q].cloth(x)[s.who]
        if s.who=='PAPA' and 8.9<=t<9.12:          # his solo run hands over to the joint run in the middle of the lunge
            u=float(ss(8.9,9.12,t)); a,b=get('papa',t),get('hug',t); return tuple(x*(1-u)+y*u for x,y in zip(a,b))
        c,q_=get(p,t); return (neat(c),q_) if t<8.9 else (c,q_)
    def head(s,t,RP,partner=None,e=None):
        L=s.L; e=face.expr(s.who,t,RP) if e is None else e; o=L.eval(e); Rh,ph=cast.head_xf(s.who,*RP); R,P=RP; nk=K.JI['neck']
        w=lambda X:X@Rh.T+ph
        X=w(o['P']); Y=(L.V+s.e0-s.b.rest[nk])@R[nk].T+P[nk]; ch=K.JI['chest']; X=X*s.wn+Y*(1-s.wn); r={}
        if partner is not None:
            # the cheek gives way where it meets the partner's shoulder
            idx=[i for i,g in enumerate(partner[4]) if g in (0,7,1,2)]; d,N=capsurf(X,partner,idx,0.75); m=(d<0.9)&(s.wn[:,0]>0.5)
            if m.any():
                push=np.zeros(len(X)); push[m]=np.where(d[m]<0,-d[m],0); D=N*push[:,None]
                for _ in range(14): D=0.35*D+0.65*(s.A@D)
                D=np.where((d<0)[:,None],np.maximum(np.linalg.norm(D,axis=1),np.maximum(-d,0)*0.92)[:,None]*N,D); X=X+D; r['push']=float(push.max())
        dX=X-w(o['P']); h=L.hair
        r.update(P=X); r['brow']=w(o['brow'].reshape(-1,3)).reshape(o['brow'].shape)+dX[h['brow_vi']][:,None]
        if 'mou' in o: r['mou']=w(o['mou'].reshape(-1,3)).reshape(o['mou'].shape)+dX[h['mou_vi']][:,None]
        r['lash']=w(o['lash'].reshape(-1,3)).reshape(o['lash'].shape); r['tear']=w(o['tear']); C=L.C; r['eyes']=[(Rh@rmat(e['yaw'],e['pitch']),Rh@np.array([sd*C['eye_x'],C['eye_y'],0.0])+ph) for sd in (1,-1)]; r['Rh'],r['ph']=Rh,ph
        d_=s.drop(t,X)
        if d_ is not None: r['drop']=d_
        a=-e.get('jaw',0)*17*math.pi/180; c_,s_=math.cos(a),math.sin(a); tl=s.T[1][0].copy(); y=tl[:,1]-L.rig.T[0]; z=tl[:,2]-L.rig.T[1]; tl[:,1]=L.rig.T[0]+c_*y+s_*z; tl[:,2]=L.rig.T[1]-s_*y+c_*z; r['teeth']=np.vstack([w(s.T[0][0]),w(tl)]); r['e']=e; return r
    # ---- a tear: (start, side, seconds from lid to jaw); it swells, runs, hesitates, runs on, and leaves a wet line
    TEARS=dict(NORA=[(5.95,1,2.0),(11.35,1,2.6)],PAPA=[(5.75,1,2.3),(12.55,1,3.0)])
    PATH=dict(NORA=[(3.15,-1.02),(3.22,-1.7),(3.25,-2.9),(3.20,-4.1),(3.38,-5.5),(3.30,-6.8),(2.80,-8.0)],PAPA=[(3.35,-1.12),(3.45,-2.0),(3.55,-3.3),(3.70,-4.7),(3.95,-6.2),(3.75,-7.6),(3.1,-9.0)])
    NR,NS_=46,10
    def track(s,sd):
        """vertex weights along the path and beside it"""
        if not hasattr(s,'trk'): s.trk={}
        if sd not in s.trk:
            from scipy.interpolate import CubicSpline
            V=s.L.P0; K_=np.array(s.PATH[s.who]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K_,axis=0),axis=1))]; c=CubicSpline(u,K_); q=c(np.linspace(0,u[-1],40)); fr=np.where((V[:,1]<4.5)&(np.sign(V[:,0])==sd)&(V[:,2]<0)&(V[:,2]>-11))[0]; T=cKDTree(np.c_[np.abs(V[fr,0]),V[fr,2]]); W=[]
            for dx in (0,-.42,.42):
                ww=[]
                for x,z in q:
                    j=fr[np.array(T.query_ball_point((x+dx,z),.30))]; y=V[j,1]; j=j[y<y.min()+.35]; d=np.hypot(np.abs(V[j,0])-x-dx,V[j,2]-z); g=np.exp(-(d/.13)**2)+1e-6; ww.append((j,g/g.sum()))
                W.append(ww)
            s.trk[sd]=W
        return s.trk[sd]
    def drop(s,t,X):
        ev=[e for e in s.TEARS[s.who] if e[0]<t<e[0]+e[2]+2.2]
        if not ev: return None
        t0,sd,D=ev[0]; q=(t-t0)/D; C,A,B=[np.array([(X[j]*w[:,None]).sum(0) for j,w in ww]) for ww in s.track(sd)]
        ctr=X.mean(0); tg=np.gradient(C,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); n=np.cross(tg,B-A); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; sg=np.sign(((C-ctr)*n).sum(1).mean()); n=n*sg; al=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; L=al[-1]
        h=float(np.interp(q,[0,.22,.46,.58,.9,1.0],[.10,.035*L+.12,.46*L,.50*L,.97*L,L])); size=float(np.interp(q,[0,.22,.6,1.0,1.08],[.25,1.0,.92,.72,0.0])); wet=float(np.interp(q,[1.0,1.0+2.0/D],[1,.35]))
        v=np.linspace(0,1,s.NR); u=np.maximum(0,h+.14)*(1-(1-v)**1.0); f=lambda Y:np.stack([np.interp(u,al,Y[:,k]) for k in range(3)],1); c,m,tt=f(C),f(n),f(tg); m/=np.linalg.norm(m,axis=1,keepdims=True); tt/=np.linalg.norm(tt,axis=1,keepdims=True); b=np.cross(m,tt)
        g=np.exp(-((u-h)/.17)**2); tip=np.clip((h+.14-u)/.09,0,1)**.5; hw=(.050*np.minimum(1,u/.12+.3)*wet+.088*g*size)*tip; hh=(.010*wet+.082*g*size)*tip; ph=np.linspace(0,2*np.pi,s.NS_,endpoint=False)
        return (c[:,None]+b[:,None]*(hw[:,None]*np.cos(ph))[...,None]+m[:,None]*(hh[:,None]*np.where(np.sin(ph)>0,np.sin(ph),.45*np.sin(ph))+.004)[...,None]).reshape(-1,3)
    def drop_f(s): i=np.arange(s.NR*s.NS_).reshape(s.NR,s.NS_); return np.stack([i[:-1],np.roll(i[:-1],-1,1),np.roll(i[1:],-1,1),i[1:]],-1).reshape(-1,4)
    def teeth_f(s): return np.vstack([s.T[0][1],s.T[1][1]+len(s.T[0][0])])
    def neck(s,RP,partner=None,own=None):
        R,P=RP; a,b=K.JI['neck'],K.JI['head']; c=K.JI['chest']; r=s.b.rest; X=((s.nv-r[a])@(0.5*(R[a]+R[c])).T+P[a])*(1-s.wk)+((s.nv-r[b])@R[b].T+P[b])*s.wk
        if partner is not None:
            m,n=s.nm; D=np.zeros_like(X); idx=[i for i,g in enumerate(partner[4]) if g in (6,)]
            for _ in range(3):
                d,N=capsurf(X+D,partner,idx,0.35); D+=N*np.maximum(-d,0)[:,None]; G_=D.reshape(m,n,3); G_=0.5*G_+0.25*(np.roll(G_,1,1)+np.roll(G_,-1,1)); G_[1:-1]=0.5*G_[1:-1]+0.25*(G_[:-2]+G_[2:]); D=G_.reshape(-1,3)
            d,N=capsurf(X+D,partner,idx,0.2); X=X+D+N*np.maximum(-d,0)[:,None]
        return X
    def under(s,RP):
        """a plain pullover under the coat: the torso capsules as one tube, bent with the spine"""
        J_=K.JI
        if not hasattr(s,'un'):
            R0=np.repeat(np.eye(3)[None],len(K.J),0); C=s.b.capsules(R0,s.b.rest); idx=[i for i,g in enumerate(C[4]) if g==0]; k=s.b.k; Z=np.linspace(96*k,148*k,34); A_=np.linspace(0,2*np.pi,48,endpoint=False); rr=np.linspace(3,26,70); V=[]
            for z in Z:
                P=np.stack([np.outer(np.cos(A_),rr).ravel(),2.0+np.outer(np.sin(A_),rr).ravel(),np.full(48*70,z)],1); d,_=capsurf(P,C[:4],idx); r=np.array([rr[np.where(q<0)[0].max()] if (q<0).any() else 3.0 for q in d.reshape(48,70)]); r=0.5*r+0.25*(np.roll(r,1)+np.roll(r,-1)); V.append(np.stack([np.cos(A_)*r,2.0+np.sin(A_)*r,np.full(48,z)],1))
            s.un=np.vstack(V); i=np.arange(34*48).reshape(34,48); s.uf=np.stack([i[:-1],np.roll(i[:-1],-1,1),np.roll(i[1:],-1,1),i[1:]],-1).reshape(-1,4); b=[J_[q] for q in ('hips','sp1','sp2','chest')]; zb=np.array([s.b.rest[q][2] for q in b]); x=np.interp(s.un[:,2],[zb[0],zb[1]+4,zb[2]+4,zb[3]+2],[0,1,2,3]); s.uw=[(q,np.clip(1-np.abs(x-n),0,1)[:,None]) for n,q in enumerate(b)]
        R,P=RP; return sum(w*((s.un-s.b.rest[q])@R[q].T+P[q]) for q,w in s.uw)
    def shoe(s,RP,side):
        R,P=RP; f,t=K.JI['ft'+side],K.JI['to'+side]; V=s.sv.copy(); r=s.b.rest[K.JI['ftL']]; q=s.b.rest[K.JI['toL']]
        if side=='R': V=V*np.array([-1,1,1.0]); r=r*np.array([-1,1,1.0]); q=q*np.array([-1,1,1.0])
        A=(V-r)@R[f].T+P[f]; B=(V-q)@R[t].T+P[t]; w=ss(2.2,-2.2,s.sv[:,1]-q[1])[:,None]; return A*(1-w)+B*w
    def hands(s,t,RP,pc):
        o={}
        for sd in 'LR':
            p=HP.fingers(s.who,sd,t,RP,pc); V,_=s.H.pose(p); h=K.JI['ha'+sd]; o[sd]=s.H.world(V,sd,RP[0][h],RP[1][h],s.b,RP[0][K.JI['fa'+sd]])
        return o
    def ponytail(s,t,Rh,ph):
        if s.pony is None: return None
        T=s.pony['t']; x=np.clip(np.interp(t,T,np.arange(len(T))),0,len(T)-1.0001); i=int(x); f=x-i; c=s.pony['x'][i]*(1-f)+s.pony['x'][i+1]*f; return (c-ph)@Rh
    def all(s,t,parts=None):
        """parts: set of names wanted, None = everything"""
        want=lambda k:parts is None or k in parts; RP=PF.pose(s.who,t)[0]; q='NORA' if s.who=='PAPA' else 'PAPA'; pc=cast.BODY[q].capsules(*PF.pose(q,t)[0]) if t>9.0 else None; o=dict(RP=RP)
        if want('head'): o.update(s.head(t,RP,pc if t>9.2 else None))
        if want('hair') and s.who=='NORA':
            Rh,ph=cast.head_xf(s.who,*RP); ch=s.ponytail(t,Rh,ph)
            if ch is not None: g,_=G.ponytail(s.L.hair['tie'],ch); o['pony']=(g.reshape(-1,3)@Rh.T+ph).reshape(g.shape)
        if want('neck'): o['neck']=s.neck(RP,pc if t>9.2 else None)
        if want('hands'): o['hands']=s.hands(t,RP,pc)
        if want('under') and s.who=='PAPA': o['under']=s.under(RP)
        if want('shoes'): o['shoes']={sd:s.shoe(RP,sd) for sd in 'LR'}
        if want('cloth'):
            c,p=s.sim(t); o['coat'],o['pants']=c,p; o['trim']=s.trim.eval(np.asarray(c,float))
        return o

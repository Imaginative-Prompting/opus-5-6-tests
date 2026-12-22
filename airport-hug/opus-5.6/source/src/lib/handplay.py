"""Finger acting over the reunion: pose schedule per hand, fingertips that find the partner's surface, finger capsules for the cloth."""
import numpy as np, rig as K, hand as HD, perf as PF
P_=HD.POSES
def sched(keys,t):
    if t<=keys[0][0]: return P_[keys[0][1]]
    for (a,p),(b,q) in zip(keys[:-1],keys[1:]):
        if t<=b: return HD.mix(P_[p],P_[q],float(PF.sm((t-a)/(b-a))))
    return P_[keys[-1][1]]
KEY={('PAPA','L'):[(-99,'sign'),(8.25,'sign'),(8.45,'pinch'),(8.7,'relax'),(9.1,'flat'),(9.55,'flat'),(9.85,'press')],
     ('PAPA','R'):[(-99,'sign'),(8.20,'sign'),(8.55,'relax'),(9.0,'flat'),(9.55,'flat'),(9.8,'press'),(10.3,'press'),(11.2,'cradle')],
     ('NORA','R'):[(-99,'grip'),(6.85,'grip'),(7.15,'flat'),(7.6,'relax'),(8.6,'relax'),(9.0,'flat'),(9.8,'flat'),(10.05,'press'),(10.75,'press'),(11.35,'clutch')],
     ('NORA','L'):[(-99,'relax'),(5.2,'relax'),(6.2,'flat'),(7.2,'relax'),(8.6,'relax'),(9.0,'flat'),(9.86,'flat'),(10.1,'press'),(11.0,'press'),(11.6,'clutch')]}
def frame_of(who,side,R,P):
    b=K.PAPA if who=='PAPA' else K.NORA; sd=1 if side=='L' else -1; h=K.JI['ha'+side]; d0=b.ad*np.array([sd,1,1.0]); p0=np.array([-sd*1.0,0.0,-0.35]); p0=K.n_(p0-d0*(p0@d0)); return R[h]@K.frame(d0,p0),P[h],HD.SHAPE[who]['scale'],np.array([1,1,1.0 if sd>0 else -1.0])
def surf(X,caps,gr,sm=7.0):
    """distance of points to the partner: smooth union of the torso capsules (as the cloth sees it) and the head"""
    A,ra,B,rb,g=caps[:5]; d=None
    for i in np.where(np.isin(g,gr))[0]:
        ab=B[i]-A[i]; h=np.clip(((X-A[i])@ab)/(ab@ab+1e-9),0,1); q=np.linalg.norm(X-A[i]-h[:,None]*ab,axis=1)-(ra[i]+(rb[i]-ra[i])*h)
        if d is None: d=q
        else: k=np.maximum(sm-np.abs(sd_(d,q)),0)/sm; d=np.minimum(d,q)-k*k*sm*0.25
    return d
def sd_(a,b): return a-b
def fingers(who,side,t,pose=None,partner=None):
    """channels of one hand at time t; with the partner's capsules, flat fingers bend until the pads rest on the body"""
    p={k:(list(v) if isinstance(v,(tuple,list)) else v) for k,v in sched(KEY[(who,side)],t).items()}
    if partner is None or pose is None or t<9.25: return p
    w=float(PF.sm((t-(9.75 if who=='NORA' else 9.45))/0.35)); clutch=float(PF.sm((t-(10.75 if side=='R' else 11.0))/0.6)) if who=='NORA' else 0.0; A,o,k,m=frame_of(who,side,*pose); gr=(0,6,7) if who=='PAPA' else (0,)
    tgt=(1.35 if who=='PAPA' and side=='L' else 1.05)-0.45*clutch; cp=0.45*(1-clutch); cd=0.25*(1-clutch); B_=[]
    for f in HD.F4:
        q0=p[f]; fl=lambda a:{**p,f:(q0[0]+a,q0[1]+a*cp,q0[2]+a*cd)}
        def d(a):
            B=HD.bones(who,fl(a))[f]; X=np.array([B[0][3]+B[1][2]@np.array([0,HD.RAD[f][3]*0.9,0]),0.5*(B[0][2]+B[0][3])+B[1][2]@np.array([0,HD.RAD[f][2]*0.9,0])])*m*k@A.T+o; return surf(X,partner,gr).min()-tgt
        lo,hi=-26.0-16*clutch,34.0; dl,dh=d(lo),d(hi)
        if dl<=0: best=lo
        elif dh>=0: best=hi if clutch<0.5 else 0.0
        else:
            for _ in range(11):
                mi=0.5*(lo+hi); v=d(mi)
                if v>0: lo=mi
                else: hi=mi
            best=0.5*(lo+hi)
        B_.append(best)
    md=np.median(B_)
    for f,best in zip(HD.F4,B_): best=float(np.clip(best,md-9,md+9))*w; q0=p[f]; p[f]=[q0[0]+best,q0[1]+best*cp,q0[2]+best*cd]
    return p
def finger_caps(who,side,p,pose):
    """capsules of the five fingers in the world (group 3)"""
    A,o,k,m=frame_of(who,side,*pose); B=HD.bones(who,p); a=[];b=[];ra=[];rb=[]; ft=HD.SHAPE[who]['fat']
    for f in HD.F4+['th']:
        J=(B[f][0]*k*m)@A.T+o; r=np.array(HD.RAD[f] if f!='th' else HD.TH['r'])*ft*k
        for i in range(3): a.append(J[i]);b.append(J[i+1]);ra.append(r[i]);rb.append(r[i+1])
    return np.array(a),np.array(ra),np.array(b),np.array(rb),np.full(len(a),3)
def pads(who,side,p,pose):
    A,o,k,m=frame_of(who,side,*pose); return (HD.tips(who,p)*m)@A.T+o

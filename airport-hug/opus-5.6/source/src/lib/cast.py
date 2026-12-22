"""Ties sculpted heads to bodies and draws quick previews of posed characters."""
import numpy as np, os, rig as K, sdf as S, head as H, view as Vw
EYE=dict(PAPA=np.array([0,-7.7,7.0]),NORA=np.array([0,-7.6,6.0]))     # mid-eye point from the head joint, rest
BODY=dict(PAPA=K.PAPA,NORA=K.NORA); COL=dict(PAPA=(.30,.40,.62),NORA=(.86,.62,.16))
_lo={}
def lowhead(who):
    fn=f'work/{who}_lo.npz'
    if who not in _lo:
        if not os.path.exists(fn):
            C=getattr(H,who); V,Q=S.mesh(lambda p:H.head_sdf(p,C),(-10,-7.5,-14.5),(10,18,13.5),0.28,proj=1,relax=0); np.savez(fn,V=V,Q=Q,c=H.paint(V,C))
        z=np.load(fn); _lo[who]=(z['V'],z['Q'],z['c'])
    return _lo[who]
def head_xf(who,R,P):
    h=K.JI['head']; return R[h],P[h]+R[h]@EYE[who]
def draw(who,R,P,arms=None):
    """list of preview objects for one posed character"""
    b=BODY[who]; A,ra,B,rb,g=b.capsules(R,P); c=np.array(COL[who]); O=[]; Vs=[];Fs=[];Cs=[];o=0
    for i in range(len(A)):
        if g[i]==6: continue
        V,F=K.capmesh(A[i],ra[i],B[i],rb[i]); col=c if g[i]!=3 else np.array((.75,.5,.4)); col=col*(0.72 if g[i] in(1,2) else 1)
        Vs.append(V);Fs.append(F+o);Cs.append(np.repeat(col[None],len(V),0));o+=len(V)
    O.append(dict(V=np.vstack(Vs),F=np.vstack(Fs)[:,::-1],color=np.vstack(Cs)))
    V,Q,cc=lowhead(who); Rh,ph=head_xf(who,R,P); O.append(dict(V=V@Rh.T+ph,F=Q,color=cc)); return O

"""Reads the simulated cloth back at any time and assembles preview geometry."""
import numpy as np, perf as PF, rig as K, cast, handplay as HP, os, functools
COL=dict(PAPA=(.16,.24,.42),NORA=(.86,.58,.10)); PC=dict(PAPA=(.16,.15,.15),NORA=(.12,.15,.24))
_g={}
HUG=os.environ.get('HUG','hugb')      # which run of the joint simulation to use
def garm(who):
    if who not in _g: z=np.load(f'work/{who}_coat.npz'); q=np.load(f'work/{who}_pants.npz'); _g[who]=(z['F'],q['F'],len(z['V']),len(q['V']))
    return _g[who]
class Sim:
    def __init__(s,part):
        s.part=part; s.who=dict(papa=['PAPA'],nora=['NORA'],hug=['PAPA','NORA'])[part]; s.X=np.load(f"work/sim/{HUG if part=='hug' else part}_x.npy",mmap_mode='r'); s.t=np.load(f'work/sim/{HUG}_t.npy') if part=='hug' else np.load(f'work/sim/{part}_end.npz')['t']
    def cloth(s,t):
        x=np.clip(np.interp(t,s.t,np.arange(len(s.t))),0,len(s.X)-1); i=min(int(x),len(s.X)-2); f=x-i; X=s.X[i]*(1-f)+s.X[i+1]*f if f>1e-4 else np.array(s.X[i]); o=0; r={}
        for w in s.who: fc,fp,nc,np_=garm(w); r[w]=(X[o:o+nc],X[o+nc:o+nc+np_]); o+=nc+np_
        return r
    def preview(s,t,hands=True):
        O=[]; C=s.cloth(t); RP={w:PF.pose(w,t)[0] for w in s.who}
        for w in s.who:
            fc,fp,_,_=garm(w); R,P=RP[w]; d=cast.draw(w,R,P); O.append(d[1]); O.append(dict(V=C[w][0],F=fc,color=COL[w],spec=.04)); O.append(dict(V=C[w][1],F=fp,color=PC[w],spec=.04)); b=cast.BODY[w]
            pc=None
            if len(s.who)==2: q='NORA' if w=='PAPA' else 'PAPA'; pc=cast.BODY[q].capsules(*RP[q])
            for sd in 'LR':
                p=HP.fingers(w,sd,t,RP[w],pc); A,ra,B,rb,_=HP.finger_caps(w,sd,p,RP[w]); 
                for i in range(len(A)): V,F=K.capmesh(A[i],ra[i],B[i],rb[i],10,4); O.append(dict(V=V,F=F[:,::-1],color=(.78,.52,.42)))
            c=b.capsules(R,P)
            for i in np.where((c[4]==3)|(c[4]==7))[0]: V,F=K.capmesh(c[0][i],c[1][i],c[2][i],c[3][i]); O.append(dict(V=V,F=F[:,::-1],color=(.78,.52,.42)))
            for sd in 'LR':
                i=[k for k,x in enumerate(b.caps) if x[0]==K.JI['ft'+sd]][0]; V,F=K.capmesh(c[0][i],c[1][i],c[2][i],c[3][i]); O.append(dict(V=V,F=F[:,::-1],color=(.2,.13,.1)))
        O.append(dict(V=np.array([[-200,-250,0],[200,-250,0],[200,900,0],[-200,900,0]],float),F=np.array([[0,1,2,3]]),color=(.32,.33,.35))); return O,RP

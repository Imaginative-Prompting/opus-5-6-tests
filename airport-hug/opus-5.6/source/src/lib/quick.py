"""Fast raster picture of any baked frame through its real camera (no GPU): for judging motion, framing and cutting."""
import earfix, sleeve
FIXK=[]          # a test may set the sleeve correction itself
import numpy as np, view as Vw, shots as SH, math, cv2, os, bl_ball as BB
Z={}; P_={}
def st(w):
    if w not in Z: Z[w]={k:v for k,v in np.load(f'work/static_{w}.npz').items()}
    return Z[w]
def box(x0,x1,y0,y1,z0,z1,c,s=.05):
    V=np.array([[x,y,z] for z in (z0,z1) for y in (y0,y1) for x in (x0,x1)],float); F=np.array([[0,2,3,1],[4,5,7,6],[0,1,5,4],[2,6,7,3],[0,4,6,2],[1,3,7,5]]); return dict(V=V*100,F=F,color=c,spec=s)
def grid(x0,x1,y0,y1,z,c,n=24):
    xs,ys=np.linspace(x0,x1,n),np.linspace(y0,y1,n); V=np.array([[x,y,z] for y in ys for x in xs]); i=np.arange(n*n).reshape(n,n); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); return dict(V=V*100,F=F,color=c,spec=.1)
def hall(op):
    W=(.50,.49,.47); D=(.16,.18,.21); O=[grid(-9,13,-20,10.6,0,(.46,.45,.43),40),box(-9,-2.0,10.5,10.7,0,6,W),box(2.0,13,10.5,10.7,0,6,W),box(-2,2,10.5,10.7,2.9,6,W),box(-2.1,2.1,10.15,10.5,2.55,3.35,D),box(-2.1,-1.8,9.9,10.6,0,2.6,D),box(1.8,2.1,9.9,10.6,0,2.6,D),box(4.2,9.0,10.3,10.45,3.0,5.0,(.05,.05,.06)),box(-1.8,1.8,14.0,14.1,0,2.6,(.88,.90,.93))]
    O+=[box(-1.8*op-.0-.9*(1-op)-.9,-1.8*op-.0-.9*(1-op)+.9*(1),10.5,10.53,0,2.5,(.70,.75,.80),.4) if 0 else box(-1.75-1.75*op*.92+.0,-.01-1.75*op*.92,10.5,10.53,0,2.5,(.72,.77,.82),.4),box(.01+1.75*op*.92,1.75+1.75*op*.92,10.5,10.53,0,2.5,(.72,.77,.82),.4)]
    for y in range(-18,11,3): O.append(box(-9.05,-8.95,y-.06,y+.06,0,6,(.12,.13,.15)))
    O.append(box(-60,-59,-60,60,0,1.0,(.12,.12,.16))); O.append(box(-60.5,-60,-90,90,1.0,30,(.98,.78,.58)))
    for s in (-1,1): O.append(box(s*2.6-.03,s*2.6+.03,5,9.5,.95,1.0,(.7,.7,.72),.6)); O.append(box(s*2.6-.03,s*2.6+.03,5,9.5,.5,.54,(.7,.7,.72),.6))
    return O
def ribbon(C,wd,rs=0):
    a=C[:,:-1].reshape(-1,3); b=C[:,1:].reshape(-1,3); h=np.cross(b-a,np.random.default_rng(rs).normal(size=a.shape)); h/=np.linalg.norm(h,axis=1,keepdims=True)+1e-9; h*=wd; m=len(a); return np.vstack([a-h,a+h,b+h,b-h])*100,np.stack([np.arange(m)+j*m for j in range(4)],1)
def drawing():
    if 'tex' not in P_: t=cv2.imread('work/drawing.png')[...,::-1]/255.0; g=cv2.GaussianBlur(t,(0,0),18); uv=np.load('work/paper_static.npz')['uv']; P_['tex']=t; P_['q']=np.load('work/paper_static.npz')['q']; P_['c']=g[((1-uv[:,1])*(t.shape[0]-1)).astype(int),(uv[:,0]*(t.shape[1]-1)).astype(int)]
    return P_['q'],P_['c']
def scene(n,i,d,bg=True):
    O=[]; S=SH.SHOTS[n]; tr=lambda V,F,c,s=.05:O.append(dict(V=np.asarray(V,float)*100,F=F,color=c,spec=s))
    for w,k,cc,pc,nc in (('PAPA','P_',(.16,.24,.44),(.16,.15,.15),(.45,.10,.12)),('NORA','N_',(.88,.58,.10),(.13,.16,.26),(.8,.75,.66))):
        if k+'P' not in d: continue
        z=st(w); tr(earfix.apply(z,d[k+'P'],d[k+'Rh'],d[k+'ph']),z['Q'],np.clip(z['col'][:,:3],0,1)**.6,.1); tr(d[k+'coat'],z['coat_f'],cc); tr(d[k+'pants'],z['pants_f'],pc); tr(d[k+'neck'],z['neck_q'],nc); tr(d[k+'trim_wool'],z['trw_f'],tuple(v*1.1 for v in cc)); tr(d[k+'trim_button'],z['trb_f'],(.1,.05,.03),.5); tr(d[k+'teeth'],z['teeth_f'],(.8,.77,.7),.3)
        if k+'drop' in d: tr(d[k+'drop'],z['drop_f'],(.75,.85,.95),.9)
        if k+'under' in d and 'N_P' not in d: tr(d[k+'under'],z['under_f'],(.32,.31,.31))
        for s in 'LR': tr(sleeve.slim(z,w,s,d[k+'hands'+s],d[k+'coat']),z['hand_q'] if s=='L' else z['hand_q'][:,::-1],np.clip(z['hand_col'][:,:3],0,1)**.6,.1); tr(d[k+'shoes'+s],z['shoe_q'] if s=='L' else z['shoe_q'][:,::-1],(.25,.14,.09),.4)
        R,p=d[k+'Rh'],d[k+'ph']; hc=(.82,.81,.79) if k=='P_' else (.12,.07,.05)
        for C,wd in [(z['cap'][::9]@R.T+p,.0008)]+([(d['N_pony'][::4],.0008)] if 'N_pony' in d and k=='N_' else [])+([(d['P_mou'][::3],.0005)] if k=='P_' else [])+[(d[k+'brow'][::2],.00035)]: V,F=ribbon(C,wd); O.append(dict(V=V,F=F,color=hc,spec=.1))
        for e in (0,1): O.append(BB.ball(d[k+'eyeT'][e]*100,d[k+'eyeR'][e],z['eye'][3],w))
    if 'paper' in d: q,c=drawing(); tr(d['paper'],q,c)
    if 'caseR' in d:
        R,T=d['caseR'],d['caseT']; b=box(-.18,.18,-.12,.12,.04,.58,(.03,.16,.12),.4); b['V']=(b['V']/100@R.T+T)*100; O.append(b); 
        for x in (-.10,.10): b=box(x-.006,x+.006,-.10,-.088,.58,1.0,(.6,.6,.62),.5); b['V']=(b['V']/100@R.T+T)*100; O.append(b)
    if bg: op=float(SH.ease([(k,(v,)) for k,v in S['doors']],i/24)[0][0]) if 'doors' in S else 0.0; O+=hall(op)
    return O
def cam(n,i,d):
    S=SH.SHOTS[n]; sec=i/24
    if S['cam']=='run': y=float(d['N_ph'][1]); w=min(1,max(0,sec/S['dur'])); return np.array([3.05-0.25*w,y-0.62+0.10*w,1.30]),np.array([-.05,y-0.20,1.16]),42.0
    if S['cam']=='paper':
        if n not in P_: G=np.load(f'work/bake/{n}/{SH.nframes(n)//2+1:04d}.npz')['paper'].reshape(31,43,3); u3=lambda v:v/np.linalg.norm(v); r=u3((G[:,-1]-G[:,0]).mean(0)); u=u3((G[-1]-G[0]).mean(0)); P_[n]=(G.mean((0,1)),r,u,np.cross(r,u))
        c,r,u,q=P_[n]; w=min(1,max(0,sec/S['dur'])); w=w*w*(3-2*w); k0,k1=S['pcam'][0],S['pcam'][-1]; a=np.array(k0[1])*(1-w)+np.array(k1[1])*w; b=np.array(k0[2])*(1-w)+np.array(k1[2])*w; return c+r*a[0]+u*a[1]+q*a[2],c+r*b[0]+u*b[1],60.0
    p,t,l=SH.ease(S['cam'],sec); return p,t,float(l)
def picture(n,i,W=960,H=540,ss=1,bg=True):
    S=SH.SHOTS[n]; f=f'work/bake/{n}/{i+1:04d}.npz'; d={}
    if not FIXK: sleeve.K[0]=SH.sleeve_k(n)
    if S['who']:
        z=np.load(f); d=SH.tweak(n,i,{k:z[k] for k in z.files})
    p,t,l=cam(n,i,d); return np.asarray(Vw.render(scene(n,i,d,bg),np.asarray(p,float)*100,np.asarray(t,float)*100,2*math.degrees(math.atan(36*9/16/2/float(l))),W,H,ss=ss))

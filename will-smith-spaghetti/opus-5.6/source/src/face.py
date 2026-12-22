# Face evaluator: named controls -> deformed head mesh (mm, head space).
import numpy as np, json, os
EYE=np.array([33.8,-3.2,-6.9]); ER=12.6; HINGE=np.array([0,-17.,-74.])
def sstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def rotx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def roty(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rotz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
JAW=dict(li=1,lb=1,corner=.44,sulc=1,pog=1,ment=1,chins=1,jawm=.96,gon=.45,under=.72,under0=.72,jowl=.62,bucc=.34,mouthfl=1,mouthfl0=1,naso2=.34,naso1=.08,cheek2=.08,cheek1=.02,throat=.06)
class Face:
    def __init__(s,path='work/rig.npz'):
        d=np.load(path); s.V=d['V'].astype(np.float32); s.Q=d['Q']; s.W=d['W']; s.names=[str(n) for n in d['names']]; s.R=d['rest'].astype(float); s.sm=d['smile'].astype(float); s.ix={n:i for i,n in enumerate(s.names)}; s.N=d['Nrm']
        s.H=len(s.names); base=lambda n: n.rstrip('LR') if n[-1] in 'LR' else n
        def jw(n):
            b=base(n); 
            for k in (b,b.rstrip('0123456789')):
                if k in JAW: return JAW[k]
            return 0.
        s.jw=np.array([jw(n) for n in s.names]); s.side=np.array([1. if n[-1]=='L' else (-1. if n[-1]=='R' else 0.) for n in s.names]); s.base=[base(n) for n in s.names]
        s._lids()
        w=np.load('work/wrinkles.npz') if os.path.exists('work/wrinkles.npz') else None; s.wr=None if w is None else w['W']; s.wn=[] if w is None else [str(n) for n in w['names']]
    # --- eyelids: per-vertex elevation about the eyeball centre and a falloff from the lid margin
    def _lids(s):
        G=json.load(open('work/face3d.json'))['X']; up,lo,cr=[np.array(G[k]) for k in('c_lid_up','c_lid_lo','c_crease')]
        s.lid={}
        for sd in(1,-1):
            V=s.V; x=V[:,0]*sd; m=np.where((x>15)&(x<56)&(V[:,1]>-34)&(V[:,1]<36)&(V[:,2]>-16))[0]; p=np.stack([x[m],V[m,1],V[m,2]],1).astype(float)-EYE; X=p[:,0]+EYE[0]
            def smooth(c,k):
                gx=np.arange(c[0,0]-14,c[-1,0]+14,.25); v=c[:,k]; a0=(v[1]-v[0])/(c[1,0]-c[0,0]); a1=(v[-1]-v[-2])/(c[-1,0]-c[-2,0]); y=np.interp(gx,c[:,0],v); y=np.where(gx<c[0,0],v[0]+.5*a0*(gx-c[0,0]),np.where(gx>c[-1,0],v[-1]+.5*a1*(gx-c[-1,0]),y)); q=np.exp(-.5*(np.arange(-24,25)*.25/1.7)**2); return gx,np.convolve(np.pad(y,24,'edge'),q/q.sum(),'valid')
            def ang(c,xx,r): gx,gy=smooth(c,1); y=np.interp(xx,gx,gy)-EYE[1]; return np.arctan2(y,np.sqrt(np.maximum(r*r-(.80*(xx-EYE[0]))**2-y*y,16.)))
            r=ER+1.6; pu,pl=ang(up,X,r),ang(lo,X,r); inside=(X>up[0,0])&(X<up[-1,0]); pl=np.where(inside,pl,pu); pc=np.maximum(ang(cr,X,r),pu+.12); ph=np.arctan2(p[:,1],p[:,2]); mid=(pu+pl)/2
            t=(ph-pu)/(pc-pu); su=np.where(ph>mid,np.interp(t,[0,.35,.75,1.1,1.6,2.35],[1,.93,.66,.34,.09,0]),0.); t2=(pl-ph)/.30; sl=np.where(ph<=mid,np.interp(t2,[0,.4,1,1.7,2.6],[1,.85,.48,.14,0]),0.)
            ku=sstep(.25,1.05,t); eu=(sstep(15,19,X)*(1-ku)+sstep(14,31,X)*ku)*((1-sstep(50.5,55.5,X))*(1-ku)+(1-sstep(37,55.5,X))*ku); kl=sstep(.2,1.4,t2); edge=(sstep(15,19,X)*(1-kl)+sstep(14,29,X)*kl)*((1-sstep(50.5,55.5,X))*(1-kl)+(1-sstep(38,55.5,X))*kl); rr=np.linalg.norm(p,axis=1); edge=edge*(1-sstep(17,24,rr))*sstep(-32,-24,V[m,1]); eu=eu*(1-sstep(25,34,V[m,1])); depth=sstep(-16,-9,V[m,2])
            # opening of the eye across its width: exact at the margin, blurred away from it so the skin beside the corner follows softly
            gx=np.arange(0,70,.25); gp=np.maximum(ang(up,gx,r)-ang(lo,gx,r),0)*((gx>up[0,0])&(gx<up[-1,0])); gp=gp*sstep(up[0,0]-1.,up[0,0]+.6,gx)*(1-sstep(up[-1,0]-1.2,up[-1,0]+.5,gx)); kk=np.exp(-.5*(np.arange(-60,61)*.25/4.2)**2); gs=np.convolve(gp,kk/kk.sum(),'same'); g0,g1=np.interp(X,gx,gp*(1+1.25*((gx-EYE[0])/15.)**2)),np.interp(X,gx,gs)
            s.lid[sd]=dict(m=m,su=(su*eu*depth),sl=(sl*edge*depth),gap=g0*(1-ku)+g1*ku,gapl=g0*(1-kl)+g1*kl,p=p,pu=pu,pl=pl)
            # margin vertices, to follow how the expression has moved each lid before it is closed
            l=s.lid[sd]; l['rest_r']=rr; rm=np.abs(rr-(ER+1.5))<1.3; l['g0']=np.maximum(g0,1e-3)
            for nm,w_,pa in(('U',l['su'],pu),('L',l['sl'],pl)): q=np.where((w_>.93)&rm&(np.abs(ph-pa)<.06)&(X>21)&(X<48))[0]; q=q[np.argsort(X[q])]; l['i'+nm]=q; l['x'+nm]=X[q]; l['p'+nm]=ph[q]
    def offsets(s,c):
        # control dictionary -> handle offsets (H,3)
        g=lambda k,d=0.: c.get(k,d)
        R=s.R; O=np.zeros((s.H,3)); sd=s.side; ix=s.ix
        def put(b,v,mode='mirror',L=1.,Rr=1.):
            v=np.array(v,float)
            for i,n in enumerate(s.base):
                if n==b:
                    m=np.array([sd[i] if sd[i] else 0.,1,1]) if mode=='mirror' else np.ones(3); O[i]+=v*m*(L if sd[i]>0 else (Rr if sd[i]<0 else (L+Rr)/2))
        sl,sr=g('smileL',g('smile')),g('smileR',g('smile'))
        k=np.where(sd>0,sl,np.where(sd<0,sr,(sl+sr)/2))[:,None]; lipk=np.array([n[:2] in('ut','ui','li','lb') for n in s.base]); part=g('part',1.)   # part: how much of the smile's lip parting to keep
        sm=s.sm.copy()
        # split the measured smile: corners pull / lips part
        if part!=1.:
            for a,b in(('ui','li'),('ut','lb')):
                for i,n in enumerate(s.names):
                    if n.startswith(a): j=ix[n.replace(a,b)]; mean=(s.sm[i]+s.sm[j])/2; sm[i]=mean+(s.sm[i]-mean)*part; sm[j]=mean+(s.sm[j]-mean)*part
        O+=sm*k
        # lips closing: bring the resting gap together, and press/roll them in
        cl=g('close'); press=g('press')
        for i in range(5):
            for q in(['0'] if i==0 else [f'{i}L',f'{i}R']):
                f=.72 if i else .78; O[ix['ui'+q]]+=[0,-f*cl-.5*press,-.5*press]; O[ix['li'+q]]+=[0,f*cl+.6*press,-.6*press]; O[ix['ut'+q]]+=[0,-.25*cl-1.1*press,-.7*press]; O[ix['lb'+q]]+=[0,.2*cl+1.2*press,-.4*press]
        # pucker / funnel: lips forward and narrow
        pk=g('pucker')
        if pk:
            put('corner',(-9.0*pk,.2*pk,4.6*pk)); put('naso2',(-3.0*pk,0,1.5*pk)); put('bucc',(-2.4*pk,0,-.6*pk)); put('naso1',(-1.0*pk,-.6*pk,.4*pk))
            for a,(y,z) in dict(ut=(.6,3.2),ui=(1.0,5.0),li=(-.9,4.8),lb=(-.4,2.8)).items():
                for i in range(5):
                    fx=[0,-1.3,-2.9,-4.9,-6.8][5-i if i else 0]; q=['0'] if i==0 else [f'{i}L',f'{i}R']
                    for w in q: m=1 if w.endswith('L') else -1; O[ix[a+w]]+=np.array([fx*m if i else 0,y,z*(1-.25*(4-i)/4 if i else 1)])*pk
        # single lip moves
        ur=g('upraise'); ld=g('lowdrop')
        for i in range(5):
            w=[1,.62,.86,1,1][i] if i else 1.
            for q in(['0'] if i==0 else [f'{i}L',f'{i}R']): O[ix['ut'+q]]+=[0,2.6*ur*w,-.2*ur]; O[ix['ui'+q]]+=[0,3.4*ur*w,.3*ur]; O[ix['li'+q]]+=[0,-3.4*ld*w,.4*ld]; O[ix['lb'+q]]+=[0,-2.6*ld*w,0]
        put('phil',(0,1.6*ur,0)); put('alarbase',(0,.8*ur,0)); put('naso1',(.3*ur,1.2*ur,.6*ur)); put('sulc',(0,-1.2*ld,0))
        cw=g('wide'); put('corner',(5*cw,0,-2.2*cw)); put('naso2',(3*cw,0,-.4*cw)); cd=g('cornerdown'); put('corner',(-.4*cd,-4.2*cd,-.6*cd)); put('naso2',(0,-1.8*cd,0))
        for q,m in(('L',1),('R',-1)): O[ix['corner'+q]]+=np.array(g('corner'+q,(0,0,0)))*[m,1,1]
        # cheeks: puff with food (L/R), hollow
        for q,m in(('L',1),('R',-1)):
            b=g('bulge'+q)
            if b:
                for n,v in dict(bucc=(5.2,.6,5.0),jowl=(3.0,.6,2.6),cheek2=(2.0,.5,2.2),naso2=(1.6,0,2.6),naso1=(.5,0,1.0),corner=(.5,0,1.0)).items(): O[ix[n+q]]+=np.array(v)*[m*b,b,b]
        # brows, forehead
        for q,m in(('L',1),('R',-1)):
            bi=g('browin'+q,g('browin')); bo=g('browout'+q,g('browout')); fu=g('furrow')
            for j,(a,b) in enumerate(((1.,.0),(.72,.35),(.2,.9),(.0,.85))): O[ix[f'brow{j}{q}']]+=[m*(-[2.2,1.4,.6,.2][j]*fu),6.0*(a*bi+b*bo)-[1.6,1.1,.3,0][j]*fu,.9*fu*(j<2)-.6*(a*bi+b*bo)]
            O[ix['fore1'+q]]+=[0,2.3*bi+.8*bo,0]; O[ix['fore2'+q]]+=[0,.4*bi+1.9*bo,0]; O[ix['crease1'+q]]+=[-m*.5*fu,1.9*bi+.5*bo-.9*fu,0]; O[ix['crease2'+q]]+=[0,.2*bi+1.6*bo-.2*fu,0]
        put('glab',(0,2.2*g('browin')-1.0*g('furrow'),.5*g('furrow')),'x'); put('fore0',(0,2.0*g('browin'),0),'x'); put('nasion',(0,-.4*g('furrow'),0),'x')
        # squint / cheek raise
        sq=g('squint'); put('bag2',(0,2.0*sq,1.1*sq)); put('bag4',(-.4*sq,2.2*sq,.6*sq)); put('bag0',(0,.9*sq,.6*sq)); put('cheek1',(.2*sq,1.8*sq,1.0*sq)); put('crease2',(0,-1.4*sq,0)); put('crease1',(0,-.6*sq,0)); put('temple',(-.6*sq,.2*sq,0))
        fl=g('flare'); put('alar',(1.9*fl,.5*fl,.3*fl)); put('alarbase',(1.1*fl,.2*fl,0)); sn=g('sneer'); put('alar',(.5*sn,2.0*sn,.4*sn)); put('alartop',(.3*sn,2.0*sn,.6*sn)); put('naso1',(.4*sn,2.0*sn,1.2*sn)); put('bag0',(0,1.0*sn,.6*sn))
        # jaw: real rotation about the hinge, with side shift
        a=np.radians(g('jaw')); side=g('jawside'); fw=g('jawfwd')+.22*abs(g('jaw'))*.6
        if a or side or fw:
            T=rotx(a); mv=(R+O-HINGE)@T.T+HINGE-(R+O)+np.array([side,0,fw*.5]); O+=mv*s.jw[:,None]
            put('corner',(-.16*g('jaw'),.0,-.05*g('jaw'))); put('bucc',(-.10*g('jaw'),0,-.05*g('jaw')))
            # lips relax with the jaw: upper lip lifts a little and curls over the teeth
            put('naso2',(-.05*g('jaw'),0,0))
        cn=g('clenchL'),g('clenchR')
        if cn[0] or cn[1]: put('gon',(2.2,.2,.9),L=cn[0],Rr=cn[1]); put('jawm',(1.5,.3,.8),L=cn[0],Rr=cn[1]); put('temple',(1.1,0,.3),L=cn[0],Rr=cn[1])
        sealed=g('seal')
        if sealed:
            for i in range(5):
                for q in(['0'] if i==0 else [f'{i}L',f'{i}R']):
                    a_,b_=ix['ui'+q],ix['li'+q]; e=(R[a_]+O[a_])-(R[b_]+O[b_])-(R[a_]-R[b_]-np.array([0,(1.56 if i==0 else 1.44)+.9*(1-min(g('hold'),1.))-g('hold')*[1.,.06,.42,.80,.96][i],0])); e*=sealed; O[a_]-=.30*e; O[b_]+=.70*e; O[ix['ut'+q]]-=.17*e; O[ix['lb'+q]]+=.50*e
            e0=(O[ix['li0']][1]-O[ix['pog']][1]) if 'pog' in ix else 0.; O[ix['sulc']]+=np.array([0,.22*max(e0,0)*sealed,-.10*max(e0,0)*sealed]) if 'sulc' in ix else 0.
        th=g('swallow'); put('throat',(0,7*th,1.2*th),'x'); put('under0',(0,1.6*th,-.6*th),'x')
        for n,v in g('extra',{}).items(): O[ix[n]]+=v
        return O
    def pose(s,c,gaze=((0,0),(0,0))):
        O=s.offsets(c); V=s.V+s.W@O.astype(np.float32); 
        for sd,q,gz in((1,'L',gaze[0]),(-1,'R',gaze[1])):
            l=s.lid[sd]; m=l['m']; b=c.get('blink'+q,c.get('blink',0.)); sq=c.get('squint',0.); wd=c.get('widen',0.); yaw,pit=gz   # radians, pit up positive
            gap=l['gap']; gl=l['gapl']; relax=c.get('relax',.0); ge=gap
            if b>0:
                gx=np.arange(20.,50.,1.); e_=[]
                for nm in 'UL': q=V[m[l['i'+nm]]].astype(float)-np.array([EYE[0]*sd,EYE[1],EYE[2]]); dp=np.arctan2(q[:,1],q[:,2])-l['p'+nm]; k_=np.exp(-.5*((gx[:,None]-l['x'+nm][None])/1.8)**2)+1e-9; e_.append((k_@dp)/k_.sum(1))
                X_=V[m,0]*sd; ra=np.clip(1+np.interp(X_,gx,e_[0]-e_[1])/np.maximum(l['g0'],.12),.35,1.6); ge=gap*np.where(l['g0']>.05,ra,1.)
            du=-(b*1.06*ge)-(1-b)*(relax*.22*gap)+(1-b)*(wd*.16+np.clip(pit*(.96 if pit<0 else .62),-.52,.22))*np.clip(gap/.35,0,1); dl=(b*.065*gl+sq*.20*gl*(1-b))+(1-b)*np.clip(pit*(.42 if pit<0 else .30),-.24,.1)*np.clip(gl/.35,0,1)
            d=du*l['su']+dl*l['sl']; dV=V[m].astype(float); q0=dV-np.array([EYE[0]*sd,EYE[1],EYE[2]]); cs,sn=np.cos(d),np.sin(d); y=q0[:,1]*cs+q0[:,2]*sn; z=q0[:,2]*cs-q0[:,1]*sn; q0[:,1]=y; q0[:,2]=z
            # stay outside the ball, and let the cornea push the lid slightly
            r=np.linalg.norm(q0,axis=1); gv=np.array([np.sin(yaw)*np.cos(pit),np.sin(pit),np.cos(yaw)*np.cos(pit)]); ca=np.clip((q0@gv)/r,-1,1); push=.55*np.exp(-(np.arccos(ca)/.30)**2)*np.clip(l['su']+l['sl'],0,1)*(r<ER+4); lift=.95*sstep(.6,1.,b)*np.clip((l['su']-.45)/.4,0,1)*(r<ER+4.5); q0*=((np.maximum(r,ER+.15)+push+lift)/r)[:,None]; V[m]=(q0+np.array([EYE[0]*sd,EYE[1],EYE[2]])).astype(np.float32)
        if s.wr is not None:
            g=lambda k,d=0.: c.get(k,d); sm=np.clip((g('smileL',g('smile'))+g('smileR',g('smile')))/2,0,1.3); sq=np.clip(g('squint'),0,1.2); bi=(g('browinL',g('browin'))+g('browinR',g('browin')))/2; bo=(g('browoutL',g('browout'))+g('browoutR',g('browout')))/2; bl=c.get('blink',0.)
            amp=dict(naso=.42+1.25*sm+.7*g('sneer')+.012*abs(g('jaw')),crow=.13+.42*sm+.55*sq,under=.16+.25*sm+.42*sq,bag=.22+.35*sm+.25*sq,glab=.06+.42*max(g('furrow'),0),hood=.10,fore=.10+.62*max(.6*bi+.4*bo,0),neck=.45); a=np.array([amp.get(n,0.) for n in s.wn],np.float32); V=V+s.N*(s.wr@a)[:,None]
            for sd in(1,-1):   # creases never sink into the eyeball
                m=s.lid[sd]['m']; q=V[m]-np.array([EYE[0]*sd,EYE[1],EYE[2]]); r=np.linalg.norm(q,axis=1); k=(r<ER+.45)&(s.lid[sd]['rest_r']>ER+.45); j=m[k]; V[j]=(q[k]*((ER+.45)/r[k])[:,None]+np.array([EYE[0]*sd,EYE[1],EYE[2]])).astype(np.float32)
        return V
if __name__=='__main__':
    import sys,cv2,time; from concurrent.futures import ProcessPoolExecutor
    sys.path.insert(0,'src'); import look; F=Face(); t=time.time(); V=F.pose(dict(smile=1)); print('pose eval %.3f s, weight range %.2f %.2f'%(time.time()-t,F.W.min(),F.W.max()))
    tests=dict(smile6=('face-front-shaved-head',dict(smile=1,squint=.25)),smile1=('face-front-smiling',dict(smile=1,squint=.25)),shout=('mouth-wide-open-shouting',dict(jaw=24,upraise=1.3,lowdrop=.5,wide=.0,furrow=.8,squint=.9,sneer=.6)),closed=('face-three-quarter-calm',dict(close=1)))
    look.CROP['mouth-wide-open-shouting']=(610,140,1010,640)
    import raster; raster.camera('face-front-smiling'); raster.G['cam']['mouth-wide-open-shouting']=[np.radians(-14),np.radians(33),np.radians(2),np.log(1.99),8.88,3.26]
    from labels import P; P.setdefault('mouth-wide-open-shouting',dict(curves={}))
    M=np.load('work/mouth.npz')
    def parts(c):
        jr=np.radians(c.get('jaw',0.)); R=rotx(jr); mv=np.array([c.get('jawside',0.),0,(c.get('jawfwd',0.)+.22*abs(c.get('jaw',0.))*.6)*.5]); lo=lambda V: (V-HINGE)@R.T+HINGE+mv
        return [(M['teethU'],M['teethQU'],(.75,.74,.68)),(M['gumU'],M['gumQU'],(.5,.16,.15)),(lo(M['teethL']),M['teethQL'],(.75,.74,.68)),(lo(M['gumL']),M['gumQL'],(.5,.16,.15)),(lo(M['tongue']),M['tongueQ'],(.55,.2,.18))]
    for k in(sys.argv[1:] or tests): ph,c=tests[k]; look.compare(F.pose(c),F.Q,[ph],f'tests/pose_{k}.png',hh=760,gz={ph:(0,0)},extra=parts(c))

"""Skeletons, FK/IK and capsule bodies. cm, z up, character faces -y at rest, +x = character's left."""
import numpy as np, math
D=math.pi/180
def rx(a): c,s=math.cos(a*D),math.sin(a*D); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(a*D),math.sin(a*D); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(a*D),math.sin(a*D); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def n_(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
def frame(d,h):
    """orthonormal frame with x=d and y as close to h as possible"""
    d=n_(d); h=np.asarray(h,float); h=n_(h-d*(h@d)); return np.stack([d,h,np.cross(d,h)],1)
def axang(ax,a):
    ax=n_(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); a=a*D; return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def slerpR(A,B,t):
    R=A.T@B; c=np.clip((np.trace(R)-1)/2,-1,1); a=math.acos(c)
    if a<1e-6: return A
    ax=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]); 
    if np.linalg.norm(ax)<1e-6: S=(R+np.eye(3))/2; ax=S[:,int(np.argmax(np.diag(S)))]          # exactly half a turn
    return A@axang(ax,a*t/D)
J=['hips','sp1','sp2','chest','neck','head','clavL','uaL','faL','haL','clavR','uaR','faR','haR','thL','shL','ftL','toL','thR','shR','ftR','toR']
JI={n:i for i,n in enumerate(J)}
PAR=[-1,0,1,2,3,4,3,6,7,8,3,10,11,12,0,14,15,16,0,18,19,20]
FING=['th','in','mi','ri','pi']
class Body:
    """proportions of one person; rest = A-pose"""
    def __init__(s,H=178.0,sh=17.6,hip=9.0,ua=29.5,fa=25.5,arm_ang=44,thick=1.0,chest=1.0,belly=0.0,bust=0.0,head_h=0.0,waist=1.0,hand=1.0,sleeve_fwd=8.0,eye=(0,-7.6,6.0),heads=()):
        s.H=H; k=H/178.0; s.k=k; s.hand=hand; s.bust=bust
        P={}
        P['hips']=(0,1.0,95*k); P['sp1']=(0,1.8,105*k); P['sp2']=(0,2.4,118*k); P['chest']=(0,2.8,131*k); P['neck']=(0,4.0,148.5*k); P['head']=(0,1.6,159.5*k)
        a=arm_ang*D; f=sleeve_fwd*D
        d=np.array([math.sin(a)*math.cos(f),-math.sin(f),-math.cos(a)*math.cos(f)]); s.ad=n_(d)
        for sd,q in ((1,'L'),(-1,'R')):
            m=np.array([sd,1,1.0]); P['clav'+q]=(sd*2.2,0.5,144.5*k); S_=np.array([sd*sh,3.2,143.2*k]); P['ua'+q]=S_; E=S_+s.ad*m*ua; P['fa'+q]=E; W=E+s.ad*m*fa; P['ha'+q]=W
            P['th'+q]=(sd*hip,1.0,91.5*k); P['sh'+q]=(sd*(hip+0.3),0.2,49.5*k); P['ft'+q]=(sd*(hip+0.3),2.4,8.6*k); P['to'+q]=(sd*(hip+0.8),-11.0,2.6)
        s.rest=np.array([P[n] for n in J],float); s.ua,s.fa=ua,fa
        s.thl=np.linalg.norm(s.rest[JI['shL']]-s.rest[JI['thL']]); s.shl=np.linalg.norm(s.rest[JI['ftL']]-s.rest[JI['shL']])
        s.off=np.array([s.rest[i]-(s.rest[PAR[i]] if PAR[i]>=0 else 0) for i in range(len(J))])
        t=thick; c=chest; C=[]   # capsules: (bone a, pa, ra, bone b, pb, rb, group)
        def cap(ba,pa,ra,bb,pb,rb,g): C.append((JI[ba],np.array(pa,float),ra,JI[bb],np.array(pb,float),rb,g))
        w=waist
        cap('hips',(-6.6*t,1.8,93*k),10.6*t,'hips',(6.6*t,1.8,93*k),10.6*t,0)
        cap('sp1',(-5.4*w,0.6-belly,105*k),10.2*w+belly*0.6,'sp1',(5.4*w,0.6-belly,105*k),10.2*w+belly*0.6,0)
        cap('sp2',(-5.6*c,1.3-belly*0.6,117*k),10.4*c+belly*0.3,'sp2',(5.6*c,1.3-belly*0.6,117*k),10.4*c+belly*0.3,0)
        cap('chest',(-6.8*c,1.8,129*k),10.4*c,'chest',(6.8*c,1.8,129*k),10.4*c,0)
        cap('chest',(-(sh-6.4),3.0,141.0*k),6.0*c,'chest',(sh-6.4,3.0,141.0*k),6.0*c,0)
        if bust: cap('chest',(-7.2,-7.0,127.5*k),bust,'chest',(7.2,-7.0,127.5*k),bust,0)
        for sd,q in ((1,'L'),(-1,'R')):
            cap('chest',(sd*4.0,3.6,148.0*k),4.6,'ua'+q,(sd*(sh-1.2),3.0,143.6*k),5.3*t,0)
            S_,E,W=[s.rest[JI[n+q]] for n in ('ua','fa','ha')]
            cap('ua'+q,S_,5.5*t,'ua'+q,E,4.3*t,1 if sd>0 else 2); cap('fa'+q,E,4.3*t,'fa'+q,W,2.9*t,1 if sd>0 else 2)
            Hh=n_(W-E); cap('ha'+q,W+Hh*2,2.7*hand,'ha'+q,W+Hh*7.5*hand,2.6*hand,3)
            T,K,A=[s.rest[JI[n+q]] for n in ('th','sh','ft')]
            cap('th'+q,T,8.6*t,'th'+q,K+np.array([0,0,3]),5.7*t,4 if sd>0 else 5); cap('sh'+q,K,5.5*t,'sh'+q,A+np.array([0,0,2]),3.7*t,4 if sd>0 else 5)
            cap('ft'+q,A+np.array([0,2.2,-4.2]),3.9,'ft'+q,A+np.array([sd*.4,-11.0,-5.2]),3.7,4 if sd>0 else 5)
        cap('neck',(0,4.0,147*k),5.2*c,'head',(0,2.4,158*k),4.9*c,7)
        e=s.rest[JI['head']]+np.array(eye); 
        for a,ra_,b_,rb_ in heads: cap('head',e+np.array(a),ra_,'head',e+np.array(b_),rb_,6)
        s.caps=C
        s.eye_rest=None
    def fk(s,Rl,root):
        n=len(J); R=np.zeros((n,3,3)); P=np.zeros((n,3))
        for i in range(n):
            p=PAR[i]
            if p<0: R[i]=Rl[i]; P[i]=root
            else: R[i]=R[p]@Rl[i]; P[i]=P[p]+R[p]@s.off[i]
        return R,P
    def capsules(s,R,P):
        """posed capsules -> A(n,3), ra, B(n,3), rb, group"""
        A=[];B=[];ra=[];rb=[];g=[]
        for ba,pa,r0,bb,pb,r1,gr in s.caps:
            A.append(P[ba]+R[ba]@(pa-s.rest[ba])); B.append(P[bb]+R[bb]@(pb-s.rest[bb])); ra.append(r0); rb.append(r1); g.append(gr)
        return np.array(A),np.array(ra),np.array(B),np.array(rb),np.array(g)
def two_bone(S,T,a,b,pole,soft=0.985):
    """elbow position for a limb from S to T; pole = direction the joint points to. Returns joint, end"""
    v=T-S; d=np.linalg.norm(v); dm=(a+b)*soft
    if d>dm: 
        T=S+v/d*(dm+(a+b-dm)*(1-math.exp(-(d-dm)/(a+b-dm)))); v=T-S; d=np.linalg.norm(v)
    d=max(d,abs(a-b)+0.5); u=v/(np.linalg.norm(v)+1e-9); x=(a*a-b*b+d*d)/(2*d); h=math.sqrt(max(a*a-x*x,0)); p=np.asarray(pole,float); p=p-u*(p@u); p=n_(p)
    return S+u*x+p*h,S+u*d
class Pose:
    """channels -> global transforms. All angles in degrees."""
    def __init__(s,body): s.b=body
    def solve(s,c):
        """c: dict. root (3), ryaw, rpitch, rroll; sp=(pitch,yaw,roll) total spine; ch same for chest extra; nk, hd; clL/clR=(up,fwd);
        hand targets: hL=dict(p,R or None,pole,w) ; foot targets fL=dict(p,yaw,pitch,toe,pole)"""
        b=s.b; Rl=[np.eye(3) for _ in J]; Rl[0]=rz(c.get('ryaw',0))@rx(c.get('rpitch',0))@ry(c.get('rroll',0))
        sp=c.get('sp',(0,0,0)); 
        for i,w in ((1,0.30),(2,0.36),(3,0.34)): Rl[i]=rz(sp[1]*w)@rx(sp[0]*w)@ry(sp[2]*w)
        nk=c.get('nk',(0,0,0)); hd=c.get('hd',(0,0,0))
        Rl[4]=rz(nk[1])@rx(nk[0])@ry(nk[2]); Rl[5]=rz(hd[1])@rx(hd[0])@ry(hd[2])
        for sd,q in ((1,'L'),(-1,'R')):
            up,fw=c.get('cl'+q,(0,0)); Rl[JI['clav'+q]]=ry(-sd*up)@rz(-sd*fw)
        R,P=b.fk(Rl,np.asarray(c.get('root',b.rest[0]),float))
        for sd,q in ((1,'L'),(-1,'R')):
            h=c.get('h'+q); u,f,w=JI['ua'+q],JI['fa'+q],JI['ha'+q]; m=np.array([sd,1,1.0]); d0=b.ad*m; hin0=n_(np.cross(d0,(0,1.0,0)))*sd    # hinge axis at rest
            if h is not None and 'fk' in h:
                # swinging arm in the chest frame, optionally pulled to a world target with weight w
                sw,ab,fx=h['fk'][:3]; tw_=h['fk'][3] if len(h['fk'])>3 else 0.0; Rc=R[3]@rz(-sd*tw_); du=Rc@(ry(-sd*ab)@rx(-sw)@np.array([0,0,-1.0])); hx=Rc@(ry(-sd*ab)@np.array([1.0,0,0])); df=axang(hx,-fx)@du
                pf=P[u]+du*b.ua+df*b.fa; pol=-(axang(hx,-90)@n_(du+df)); pol=n_(pol); Rf_=frame(df,Rc@np.array([-sd*0.85,0.25,0.0]))@frame(d0,n_((lambda p0:p0-d0*(p0@d0))(np.array([-sd*1.0,0,-0.35])))).T
                ik=h.get('ik'); w_=h.get('w',0.0)
                if ik is None or w_<=0: h=dict(p=pf,pole=pol,R=Rf_)
                else: h=dict(p=pf*(1-w_)+np.asarray(ik['p'],float)*w_,pole=n_(pol*(1-w_)+n_(ik['pole'])*w_),R=slerpR(Rf_,ik['R'] if ik.get('R') is not None else Rf_,w_))
            if h is not None:
                S_=P[u]; E,W=two_bone(S_,np.asarray(h['p'],float),b.ua,b.fa,h['pole'],h.get('soft',0.985))
                du=n_(E-S_); df=n_(W-E); hin=np.cross(du,df); 
                if np.linalg.norm(hin)<1e-3: hin=np.cross(du,-np.asarray(h['pole'],float))
                hin=n_(hin); r0=np.cross(d0,(0,-1.0,0)); r0=n_(r0)      # bending brings the forearm towards -y (forward)
                R[u]=frame(du,hin)@frame(d0,r0).T; 
                Rh=h.get('R'); R[f]=frame(df,hin)@frame(d0,r0).T
                P[f]=E; P[w]=W
                if Rh is None: Rh=R[f]
                # share the hand's twist with the forearm
                rel=R[f].T@Rh; hx=d0; t=rel@hx; 
                tw=math.degrees(math.atan2(*(lambda A:(A[2,1]-A[1,2],A[1,1]+A[2,2]))(frame(d0,r0).T@rel@frame(d0,r0))))
                R[f]=R[f]@axang(d0,tw*0.55); R[w]=Rh
            ft=c.get('f'+q); t,k_,a_,to=[JI[n+q] for n in ('th','sh','ft','to')]
            if ft is not None:
                H_=P[t]; yaw=ft.get('yaw',0); Rf=rz(yaw)@rx(-ft.get('pitch',0))@ry(ft.get('roll',0)); ank=np.asarray(ft['p'],float)     # p = ankle position
                K,A=two_bone(H_,ank,b.thl,b.shl,ft.get('pole') if ft.get('pole') is not None else rz(yaw)@np.array([sd*0.10,-1,0]),0.995)
                d1=n_(b.rest[k_]-b.rest[t]); d2=n_(b.rest[a_]-b.rest[k_]); ax=np.array([1.0,0,0])
                dk=n_(K-H_); da=n_(A-K); fwd=rz(yaw)@np.array([0,-1.0,0]); hin=np.cross(dk,da); pol=ft.get('pole'); pol=np.asarray(pol if pol is not None else fwd,float); side=np.cross(pol,dk)
                hin=n_(side)
                R[t]=frame(dk,hin)@frame(d1,-ax).T; R[k_]=frame(da,hin)@frame(d2,-ax).T; P[k_]=K; P[a_]=A; R[a_]=Rf; P[to]=A+Rf@b.off[to]; R[to]=Rf@rx(-ft.get('toe',0))
        return R,P
# ----- quick mannequins
def capmesh(A,ra,B,rb,n=14,m=5):
    d=B-A; L=np.linalg.norm(d); d=d/L if L>1e-6 else np.array([0,0,1.0]); u=np.cross(d,(0.31,0.92,0.2)); u=n_(u); v=np.cross(d,u); V=[];F=[]
    rows=[(-math.cos(t)*ra,math.sin(t)*ra,A) for t in np.linspace(0.02,math.pi/2,m)]+[(math.sin(t)*rb,math.cos(t)*rb,B) for t in np.linspace(0,math.pi/2-0.02,m)]
    for h,r,c in rows:
        for j in range(n): a=2*math.pi*j/n; V.append(c+d*h+(u*math.cos(a)+v*math.sin(a))*r)
    for i in range(len(rows)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    return np.array(V),np.array(F)
def mannequin(body,R,P,color=(.6,.6,.65)):
    A,ra,B,rb,g=body.capsules(R,P); Vs=[];Fs=[];o=0
    for i in range(len(A)):
        V,F=capmesh(A[i],ra[i],B[i],rb[i]); Vs.append(V);Fs.append(F+o);o+=len(V)
    h=JI['head']; c=P[h]+R[h]@np.array([0,-2.2,11.0]); 
    for off,r in (((0,1.5,2.5),8.6),((0,-3.0,-3.5),6.3),((0,-8.8,-2.6),1.3)):
        cc=c+R[h]@np.array(off,float); V,F=capmesh(cc-R[h]@np.array([0,0,0.4]),r,cc+R[h]@np.array([0,0,0.4]),r); Vs.append(V);Fs.append(F+o);o+=len(V)
    return dict(V=np.vstack(Vs),F=np.vstack(Fs)[:,::-1],color=color)
PAPA=Body(H=178,sh=17.8,hip=9.0,ua=29.5,fa=26.0,thick=0.98,chest=1.0,belly=1.2,waist=1.03,hand=1.05,eye=(0,-7.7,7.0),heads=[((0,3.6,3.2),7.3,(0,9.8,2.9),7.9),((0,2.6,-1.5),5.4,(0,1.0,-7.2),3.3),((0,-3.0,-1.0),0.8,(0,-4.4,-3.7),1.0)])
NORA=Body(H=166,sh=15.6,hip=8.6,ua=27.0,fa=23.6,thick=0.88,chest=0.86,belly=0.0,waist=0.80,bust=5.2,hand=0.90,eye=(0,-7.6,6.0),heads=[((0,3.4,3.0),7.0,(0,9.6,2.9),7.8),((0,2.4,-1.5),5.2,(0,0.8,-6.2),3.0),((0,-2.6,-1.0),0.6,(0,-3.7,-2.9),0.8)])

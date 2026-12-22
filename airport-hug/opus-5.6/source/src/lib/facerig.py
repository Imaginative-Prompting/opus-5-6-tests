"""Face rig: turns the neutral sculpt into expressions with smooth procedural deformers (numpy, cm, head space)."""
import numpy as np, math
import head as H, sdf as S, torch
D2R=math.pi/180
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def gauss(V,c,s):
    d=(V-np.asarray(c))/np.asarray(s); return np.exp(-(d*d).sum(1))
CH=dict(uL=1.,uR=1.,lL=0.,lR=0.,yaw=0.,pitch=0.,verg=0.,biL=0.,biR=0.,boL=0.,boR=0.,bd=0.,ckL=0.,ckR=0.,
        jaw=0.,czL=0.,czR=0.,cxL=0.,cxR=0.,ul=0.,ll=0.,press=0.,pk=0.,chin=0.,part=0.,sneer=0.,flare=0.,puff=0.)
class FaceRig:
    def __init__(s,C,V):
        s.C=C; s.P=V.copy()
        x,y,z=V.T; ax=np.abs(x); s.side=np.where(x>=0,1.0,-1.0); s.soft=x/np.sqrt(x*x+0.95**2)      # soft: eases through zero at the midline, so the two halves never fold over each other
        A=np.stack([ax,y,z],1); s.A=A
        s.wL=ss(-0.9,0.9,x); s.wR=1-s.wL     # smooth left/right split
        mw,mz,my,mb=C['mouth_w'],C['mouth_z'],C['mouth_y'],C['mouth_back']
        s.seam=H.seam_z(S.T(ax.astype(np.float32)),C).cpu().numpy()
        s.above=(z>s.seam)
        sx=ax/mw; s.sx=sx
        # --- lips closing/parting
        front=ss(2.2,0.2,y)
        prof=1-np.clip(sx,0,1)**2.5
        dz=z-s.seam
        fall=np.where(s.above,np.exp(-np.maximum(dz-0.55,0)**2/0.42**2),np.exp(-np.maximum(-dz-0.75,0)**2/0.75**2))
        inside=ss(1.25,0.95,sx)
        s.w_gap=prof*fall*front*np.where(s.above,-1,1)
        # --- jaw
        yT,zT=7.0,-1.2; s.T=(yT,zT)
        al=np.degrees(np.arctan2(-(z-zT),-(y-yT)))
        am=np.degrees(np.arctan2(-(mz-zT),-(my+mb-yT)))
        wc=ss(am-17,am+9,al)
        wl=np.where(s.above,0.0,1.0)
        lipm=ss(1.0,0.72,sx)*front                       # inside the mouth line the lips split
        up_f=np.exp(-np.maximum(dz,0)**2/1.0**2)
        wj=wc*(1-lipm)+lipm*np.where(s.above,wc*(1-up_f)*0.3,1.0)
        neck=ss(-1.2,1.6,(z-(mz-4.6))+0.42*(y-1.0)*1.0)    # fade under the chin into the neck
        s.w_jaw=wj*np.clip(neck,0,1)*ss(9.0,5.0,y)
        # --- corner region
        rc=np.where(ax<=mw,1,0)
        w_in=np.clip(sx,0,1)**2.2*np.exp(-(dz/1.55)**2)
        w_out=np.exp(-((ax-mw)/1.75)**2-((z-mz-0.15)/1.7)**2)
        s.w_cor=np.where(ax<=mw,w_in,w_out)*front
        s.w_ul=np.exp(-(ax/1.9)**4)*np.where(s.above,np.exp(-np.maximum(dz-0.5,0)**2/0.8**2),0)*front
        s.w_ll=np.exp(-(ax/1.9)**4)*np.where(s.above,0,np.exp(-np.maximum(-dz-0.6,0)**2/0.8**2))*front
        s.w_lipz=np.exp(-(dz/0.62)**2)*ss(1.12,0.80,sx)*front
        cz=C['chin_c'][2]
        s.w_chin=gauss(A,(0,C['chin_c'][1]-1.2,cz+0.55),(1.9,2.2,1.35))
        # --- cheek, nose, brows
        s.w_ck=gauss(A,(C['cheek_c'][0]+0.55,-1.4,C['cheek_c'][2]+0.45),(2.1,2.4,1.65))
        a=C['ala']; s.w_ala=gauss(A,(a[0]+0.35,a[1],a[2]+0.1),(0.8,1.3,0.8))
        s.w_sneer=gauss(A,(a[0]+0.45,a[1]+0.4,a[2]+0.9),(1.0,1.6,1.4))
        bz=C['browr_m'][2]
        zf=np.where(z>bz,np.exp(-((z-bz)/3.3)**2),np.exp(-((z-bz)/0.95)**2))*ss(4.0,0.5,y)
        s.w_bi=np.exp(-((ax-1.3)/1.75)**2)*zf
        s.w_bo=np.exp(-((ax-4.6)/1.75)**2)*zf
        s.w_bd=np.exp(-((ax-1.3)/1.5)**2)*np.exp(-((z-bz+0.1)/1.25)**2)*ss(3.0,0.0,y)
        # --- eyelids in eyeball angles
        R=C['eye_r']; s.R=R; s.Rl=R+C['lid_t']
        ex=ax-C['eye_x']; ey=y-C['eye_y']; ez=z
        r=np.sqrt(ex**2+ey**2+ez**2)+1e-9; th=np.degrees(np.arctan2(ex,-ey)); ph=np.degrees(np.arcsin(np.clip(ez/r,-1,1)))
        s.er,s.th,s.ph=r,th,ph
        u,l,sq=H.lid_curves(S.T(th.astype(np.float32)),C); s.phu,s.phl,s.sq=[q.cpu().numpy() for q in (u,l,sq)]
        s.w_lid=ss(1.75,0.75,r-R)*ss(-88,-62,th)*ss(92,60,th)*ss(0.45,-0.25,ey/R)
        mid=0.5*(s.phu+s.phl); s.is_up=ph>mid
        s.top=66.0; s.bot=-68.0
        s.build_wrinkles()
    # ---- creases: per-vertex profiles, scaled by expression
    def line(s,pts,width,amp=1.0,n=10,ridge=0.35,space='xz'):
        """groove along a curve given in |x|,z (front) or y,z (side); returns signed depth profile"""
        C=S.catmull(pts,n); A=s.A
        P=A[:,[0,2]] if space=='xz' else A[:,[1,2]]
        best=np.full(len(P),9.0); tb=np.zeros(len(P))
        for i in range(len(C)-1):
            a,b=C[i,:2],C[i+1,:2]; ab=b-a; h=np.clip(((P-a)@ab)/(ab@ab+1e-9),0,1)
            d=np.hypot(*(P-a-h[:,None]*ab).T); m=d<best; best[m]=d[m]; tb[m]=(i+h[m])/(len(C)-1)
        q=best/width; env=np.sin(np.clip(tb,0.0,1.0)*math.pi)**0.5 if pts is not None else 1
        return amp*env*(np.exp(-q*q)-ridge*np.exp(-((q-1.9)/0.9)**2))
    def build_wrinkles(s):
        C=s.C; y=s.A[:,1]; mz=C['mouth_z']; a=C['ala']; f=ss(1.5,-0.3,y); W={}
        bz=C['browr_m'][2]
        W['fore']=f*sum(s.line([(-0.5,bz+h),(1.6,bz+h+0.18),(3.4,bz+h+0.05),(4.9,bz+h-0.35)],0.13,am) for h,am in ((1.35,1.0),(2.15,.9),(2.95,.7),(3.7,.45)))
        W['glab']=f*(s.line([(0.62,bz-1.0),(0.55,bz-0.2),(0.72,bz+0.75)],0.11)+0.6*s.line([(1.05,bz-0.5),(1.1,bz+0.4)],0.12))
        W['naso']=f*s.line([(a[0]+0.42,a[2]+0.55),(a[0]+1.05,a[2]-0.35),(C['mouth_w']+0.50,mz+0.65),(C['mouth_w']+0.62,mz-0.45)],0.17,ridge=0.5)
        W['mario']=f*s.line([(C['mouth_w']+0.12,mz-0.25),(C['mouth_w']+0.10,mz-1.1),(C['mouth_w']-0.35,mz-2.1)],0.14)
        g=ss(4.2,3.0,y)
        W['crow']=ss(4.2,4.8,s.A[:,0])*g*sum(q*s.line([(C['eye_y']+0.05,z0),(C['eye_y']+0.9,z1),(C['eye_y']+1.9,z2)],w,1.0,space='yz') for q,w,z0,z1,z2 in ((.7,.09,0.40,0.75,1.25),(1,.10,0.12,0.25,0.50),(.9,.10,-0.18,-0.32,-0.50),(.7,.09,-0.45,-0.85,-1.40),(.45,.08,-0.02,-0.05,-0.02)))
        W['bag']=f*(s.line([(C['eye_x']-1.55,-0.95),(C['eye_x']-0.5,-1.72),(C['eye_x']+0.9,-1.78),(C['eye_x']+1.9,-1.05)],0.13)+0.6*s.line([(C['eye_x']-1.5,-1.35),(C['eye_x']-0.2,-2.25),(C['eye_x']+1.2,-2.2)],0.15))
        W['chin']=f*s.line([(-0.2,mz-1.75),(0.8,mz-1.72),(1.5,mz-1.45)],0.16)
        W['bunny']=f*(s.line([(0.25,0.35),(0.85,0.0)],0.09)+s.line([(0.2,-0.15),(0.95,-0.55)],0.09))
        s.W=W
    def pose(s,E,contact=None):
        e=dict(CH); e.update(E); C=s.C; P=s.P.copy(); sd=s.side
        L,R_=s.wL,s.wR
        def lr(k): return e[k+'L']*L+e[k+'R']*R_
        # brows
        bi,bo=lr('bi'),lr('bo')
        P[:,2]+=0.62*bi*s.w_bi+0.55*bo*s.w_bo
        P[:,0]-=s.soft*0.12*bi*s.w_bi
        P[:,2]-=0.36*e['bd']*s.w_bd; P[:,0]-=s.soft*0.28*e['bd']*s.w_bd; P[:,1]-=0.10*e['bd']*s.w_bd
        # cheeks
        ck=lr('ck'); w=s.w_ck*ck
        P[:,2]+=0.52*w; P[:,1]-=0.30*w; P[:,0]+=sd*0.12*w
        # nose
        P[:,0]+=sd*0.16*e['flare']*s.w_ala; P[:,2]+=0.24*e['sneer']*s.w_sneer; 
        # corners
        cz,cx=lr('cz'),lr('cx'); up=np.maximum(cz,0); dn=np.maximum(-cz,0)
        P[:,0]+=sd*s.w_cor*(0.50*up+0.10*dn+0.46*cx)
        P[:,1]+=s.w_cor*(0.34*up+0.06*dn+0.30*np.maximum(cx,0))
        P[:,2]+=s.w_cor*(0.62*up-0.52*dn)
        # lips: neutral is closed; 'part' opens again
        g=C['gap']; op=e['part']
        P[:,2]+=s.w_gap*(g*1.0-op*0.5)
        P[:,2]+=0.42*e['ul']*s.w_ul; P[:,1]+=0.05*e['ul']*s.w_ul
        P[:,2]-=0.42*e['ll']*s.w_ll; P[:,1]-=0.05*e['ll']*s.w_ll
        # press: lips thin and roll inward
        dz=s.P[:,2]-s.seam
        P[:,2]-=e['press']*0.42*dz*s.w_lipz; P[:,1]+=e['press']*0.26*s.w_lipz
        # pucker
        pw=np.exp(-(s.A[:,0]/2.9)**4)*np.exp(-(dz/1.4)**2)*ss(2,0,s.P[:,1])
        P[:,0]-=e['pk']*0.30*s.P[:,0]*pw; P[:,1]-=e['pk']*0.42*pw*np.exp(-(s.A[:,0]/1.6)**2)
        # chin
        P[:,2]+=0.42*e['chin']*s.w_chin; P[:,1]-=0.16*e['chin']*s.w_chin
        llp=s.w_ll*e['chin']; P[:,2]+=0.16*llp; P[:,1]-=0.10*llp
        # jaw
        if e['jaw']>0:
            a=-e['jaw']*17*D2R*s.w_jaw; c,si=np.cos(a),np.sin(a)
            y=P[:,1]-s.T[0]; z=P[:,2]-s.T[1]
            P[:,1]=s.T[0]+c*y+si*z*1.0; P[:,2]=s.T[1]-si*y+c*z
            # cheeks hollow a little as the jaw drops
            hol=s.w_jaw*(1-s.w_jaw)*4*ss(2.0,3.6,s.A[:,0])
            P[:,0]-=sd*0.16*e['jaw']*hol
        # eyelids
        s.lids(P,e)
        # wrinkles
        N=s.N0
        base=C.get('wr',{})
        amp=dict(fore=base.get('fore',0)+0.085*np.clip(bi*0.75+bo*0.5,0,1.4),
                 glab=base.get('glab',0)+0.085*np.clip(e['bd']+0.35*np.maximum(bi,0),0,1.2),
                 naso=base.get('naso',0)+0.10*np.clip(0.9*up+0.55*ck+0.5*e['sneer']+0.3*dn+0.2*cx,0,1.3),
                 mario=base.get('mario',0)+0.075*np.clip(dn+0.5*e['chin'],0,1.2),
                 crow=base.get('crow',0)+0.085*np.clip(ck*0.8+(1-np.clip(lr('u'),0,1))*0.35*ck+0.4*lr('l'),0,1.3),
                 bag=base.get('bag',0)+0.055*np.clip(ck*0.8+lr('l')*0.8,0,1.3),
                 chin=base.get('chin',0)+0.075*e['chin'], bunny=base.get('bunny',0)+0.05*np.clip(e['sneer']+0.4*np.maximum(ck,0),0,1.2))
        dsp=np.zeros(len(P)); wg=C.get('wr_gain',1.0)
        for k,w in s.W.items(): dsp+=w*(base.get(k,0)+(amp[k]-base.get(k,0))*wg)
        P-=N*dsp[:,None]
        return P
    def margins(s,th_phu,e,side):
        pass
    def lid_targets(s,phu,phl,u,l,pitch,close):
        """new margin angles from openness u (0 shut..1 neutral..1.3 wide) and lower raise l"""
        meet=phl+(phu-phl)*close
        pu=np.where(u<=1,meet+(phu-meet)*u,phu+(u-1)*34*(np.abs(phu-phl)/45)); 
        ped=(phu-phl)/47.0                                     # taper towards the corners
        pu=pu+0.80*pitch*ped*np.clip(u,0,1)
        pl=phl+(meet-phl)*np.clip(1-u,0,1)*1.0+l*13*ped+0.45*pitch*ped*np.clip(u,0,1)
        pl=np.minimum(pl,pu-0.6)
        return pu,pl
    def lids(s,P,e):
        C=s.C; m=np.where(s.w_lid>1e-4)[0]
        if not len(m): return
        th,ph,er,phu,phl=s.th[m],s.ph[m],s.er[m],s.phu[m],s.phl[m]
        left=s.P[m,0]>0
        u=np.where(left,e['uL'],e['uR']); l=np.where(left,e['lL'],e['lR'])
        close=0.16+0.14*np.clip(l,0,1)
        pu,pl=s.lid_targets(phu,phl,u,l,e['pitch'],close)
        up=s.is_up[m]
        t=np.clip((ph-phu)/(s.top-phu),0,1)
        tb=np.clip((phl-ph)/(phl-s.bot),0,1)
        # vertices past the margin (lid thickness walls) ride with the margin
        k=2.2
        fu=(1-t)**2*(1+2*t); fl=(1-tb)**2*(1+2*tb)
        nu=ph+(pu-phu)*fu; nl=ph+(pl-phl)*fl
        # near the margin keep lid thickness: ease the stretch
        nph=np.where(up,nu,nl)
        dph=nph-ph
        # radius: closing pulls fold skin down onto the ball
        moved=np.where(up,phu-pu,0)
        cl=np.clip(moved/40,0,1)
        gt=np.where(up,ss(0.0,0.75,t),1)
        rn=er+(s.Rl+0.03-er)*cl*(1-gt)*(er>s.Rl)
        a=th*D2R; b=nph*D2R
        tgt=np.stack([rn*np.cos(b)*np.sin(a),-rn*np.cos(b)*np.cos(a),rn*np.sin(b)],1)
        a0=ph*D2R
        src=np.stack([er*np.cos(a0)*np.sin(a),-er*np.cos(a0)*np.cos(a),er*np.sin(a0)],1)
        d=(tgt-src)*s.w_lid[m][:,None]
        d[:,0]*=np.where(left,1,-1)
        P[m]+=d
def neutral_normals(rig,Q):
    import view as Vw
    rig.N0=np.zeros_like(rig.P); P=rig.pose({}); rig.N0=Vw.vnormals(P,Vw.tris(Q)); return rig

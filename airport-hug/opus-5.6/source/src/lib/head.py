"""Head sculpt as one signed-distance function, driven by a character dict C.
Frame (cm): origin midway between the eyeball centres. +x = character's left, -y = forward, +z = up."""
import torch, numpy as np, math
from sdf import *

def merge(a,b):
    o=dict(a); o.update(b); return o

BASE=dict(
    eye_x=3.25, eye_r=1.68, eye_y=0.38,
    cran_c=(0,7.0,2.7), cran_r=(7.2,9.0,8.5),
    brow_c=(0,2.75,3.5), brow_r=(5.9,4.75,5.6),
    face_c=(0,3.5,-2.8), face_r=(5.45,5.3,6.6),
    jaw_ang=(3.65,5.2,-5.3), jaw_r=1.35, jaw_front=(0.8,-0.95,-8.35), jaw_fr=1.15,
    chin_c=(0.0,-1.75,-8.65), chin_r=(1.2,1.25,1.15),
    cheek_c=(3.15,0.30,-3.0), cheek_r=(2.35,2.30,2.1), cheek_k=2.4,
    zyg_a=(4.1,0.4,-1.9), zyg_b=(6.0,5.6,-0.7), zyg_ra=1.1, zyg_rb=0.8,
    browr_a=(1.2,-1.30,2.0), browr_m=(3.2,-1.30,2.45), browr_b=(5.2,0.55,1.7), browr_r=0.55, brow_k=1.5,
    fold_a=(2.0,-0.70,1.72), fold_m=(3.3,-0.98,2.02), fold_b=(5.05,0.45,1.30), fold_r=0.40, fold_k=0.7,
    sock_x=3.55, sock_y=-2.60, sock_r=(1.85,1.25,1.40), sock_k=1.1,
    nas=(0,-1.72,0.40), nas_r=0.50, nas_top=(0,-1.45,2.0), nose_k=1.0, tip=(0,-3.90,-3.02), tip_r=0.74, bridge_r=0.62, bridge_dy=0.10,
    ala=(0.78,-3.05,-3.20), ala_r=(0.50,0.88,0.50), col=(0,-2.6,-3.66), col_r=0.30,
    nost=(0.44,-3.15,-3.74), nost_r=(0.22,0.44,0.26),
    muz_c=(0,-1.15,-5.7), muz_r=(2.8,2.1,2.2),
    mouth_z=-5.75, mouth_w=2.25, lipu_r=0.40, lipl_r=0.52, mouth_y=-3.10, mouth_back=0.92, mouth_up=0.06,
    neck_a=(0,7.6,-5.0), neck_b=(0,9.4,-17.0), neck_ra=4.2, neck_rb=4.7,
    gap=0.15, age=0.0, ear=0.92, ear_pos=(6.75,8.4,-1.1),
    lid_u=23.0, lid_l=-25.0, lid_in=-64.0, lid_out=60.0, lid_tilt=3.0, lid_t=0.20, cut_r=0.75, cut_x=1.50, canth=(1.75,-2.30), canth_r=(0.75,1.15,1.0), canth_k=0.9, can_tip=1.98, can_z=-0.20,
)

def eye_coords(p,C):
    x=torch.abs(p[0])-C['eye_x']; y=p[1]-C['eye_y']; z=p[2]
    r=length(x,y,z)
    th=torch.atan2(x,-y)*57.29578
    ph=torch.asin(torch.clamp(z/r,-1,1))*57.29578
    return x,y,z,r,th,ph

def lid_curves(th,C,open_u=1.0,open_l=1.0):
    a,b=C['lid_in'],C['lid_out']
    s=torch.clamp((th-a)/(b-a),0,1)
    tilt=(s-0.5)*2*C['lid_tilt']
    bump=torch.clamp(4*s*(1-s),min=1e-6)
    e=torch.clamp(s/0.45,0,1); e=e*e*(3-2*e)
    up=torch.pow(bump,1.15-0.55*e)*(1+0.30*(0.5-s))
    lo=torch.pow(bump,1.05-0.25*e)*(1-0.30*(0.5-s))
    mid=-5.0*torch.sin(s*math.pi)+tilt
    return mid+(C['lid_u']+5.0)*open_u*up, mid+(C['lid_l']+5.0)*open_l*lo, s

def ear_sdf(p,C):
    e=C['ear_pos']; s=C['ear']
    ang=math.radians(12); fl=math.radians(24)
    x,y,z=(torch.abs(p[0])-e[0])/s,(p[1]-e[1])/s,(p[2]-e[2])/s
    y1=y*math.cos(ang)-z*math.sin(ang); z1=y*math.sin(ang)+z*math.cos(ang)
    u=y1*math.cos(fl)+x*math.sin(fl); w=-y1*math.sin(fl)+x*math.cos(fl)
    q=(u,w,z1)
    helix=[(-0.35,0.15,0.35,0.20),(-0.45,0.25,1.1,0.20),(-0.15,0.35,2.2,0.21),(0.75,0.40,2.95,0.22),(1.75,0.42,2.55,0.22),(2.15,0.40,1.4,0.21),(1.95,0.32,0.1,0.20),(1.35,0.2,-1.2,0.20),(0.75,0.08,-2.1,0.24)]
    d=tube(q,helix,6)
    sheet=ellipsoid(q,(0.75,-0.10,0.55),(1.45,0.30,2.4),rot(-14,0,0))
    d=smin(d,sheet,0.30)
    anti=[(0.85,0.18,2.0,0.17),(1.25,0.26,1.1,0.19),(1.2,0.25,0.1,0.19),(0.75,0.18,-0.75,0.20),(0.2,0.12,-1.05,0.19)]
    d=smin(d,tube(q,anti,5),0.18)
    d=smin(d,ellipsoid(q,(0.42,0.02,-2.0),(0.62,0.30,0.72)),0.30)
    d=smin(d,ellipsoid(q,(-0.42,0.16,-0.55),(0.30,0.24,0.42)),0.18)
    d=smax(d,-ellipsoid(q,(0.30,0.42,-0.25),(0.62,0.50,0.72)),0.22)
    d=smax(d,-ellipsoid(q,(0.55,0.42,1.05),(0.42,0.34,0.55)),0.2)
    return d*s

def lip_curves(C):
    mz,mw,my,mb,mu=C['mouth_z'],C['mouth_w'],C['mouth_y'],C['mouth_back'],C['mouth_up']
    ru,rl=C['lipu_r'],C['lipl_r']; g=C['gap']
    gp=lambda x:g*(1-min(x/mw,1)**2.5)
    up=[(0,my-0.10,mz+0.27+gp(0),ru*0.86),(0.42,my-0.17,mz+0.36+gp(.42),ru),(1.10,my+0.08,mz+0.27+gp(1.1),ru*0.90),(1.72,my+0.46*mb,mz+0.13+mu*0.6+gp(1.72),ru*0.66),(mw,my+0.96*mb,mz+mu+0.02,ru*0.42)]
    lo=[(0,my+0.02,mz-0.47-gp(0),rl),(0.62,my+0.05,mz-0.45-gp(.62),rl*0.97),(1.22,my+0.26,mz-0.34-gp(1.22),rl*0.82),(1.78,my+0.58*mb,mz-0.17+mu*0.6-gp(1.78),rl*0.52),(mw,my+0.98*mb,mz-0.04+mu,rl*0.33)]
    return up,lo

def seam_z(ax,C):
    """height of the closed lip line at |x|"""
    sx=torch.clamp(ax/C['mouth_w'],0,1.4)
    s1=torch.clamp(sx,0,1)
    return C['mouth_z']-0.02+0.07*torch.sin(s1*math.pi)*(1-s1)-0.05*(1-s1)**4+C['mouth_up']*sx**3

def caruncle(q,C):
    return ellipsoid(q,(C['eye_x']-1.52,C['eye_y']-0.66,C['can_z']*0.55),(0.36,0.30,0.25),rot(0,0,-28))

def head_sdf(p,C,E=None):
    x,y,z=p
    ax=torch.sqrt(x*x+0.0025); q=(ax,y,z)
    d=ellipsoid(p,C['cran_c'],C['cran_r'])
    d=smin(d,ellipsoid(p,C['brow_c'],C['brow_r']),3.2)
    f=ellipsoid(p,C['face_c'],C['face_r'])
    j=C['jaw_ang']; jf=C['jaw_front']
    jaw=capsule(q,j,jf,C['jaw_r'],C['jaw_fr'])
    jaw=smin(jaw,capsule(q,j,(j[0]+0.9,j[1]+1.6,j[2]+4.5),C['jaw_r'],1.2),1.2)
    f=smin(f,jaw,3.6)
    d=smin(d,f,2.6)
    d=smin(d,ellipsoid(p,C['chin_c'],C['chin_r']),2.6)
    d=smin(d,capsule(q,C['zyg_a'],C['zyg_b'],C['zyg_ra'],C['zyg_rb']),2.2)
    d=smin(d,ellipsoid(q,C['cheek_c'],C['cheek_r'],rot(0,0,18)),C['cheek_k'])
    br=tube(q,[tuple(C['browr_a'])+(C['browr_r'],),tuple(C['browr_m'])+(C['browr_r']*1.05,),tuple(C['browr_b'])+(C['browr_r']*0.8,)],5)
    d=smin(d,br,C['brow_k'])
    d=smax(d,-ellipsoid(q,(C['sock_x'],C['sock_y'],0.05),C['sock_r']),C['sock_k'])
    d=smin(d,ellipsoid(p,C['muz_c'],C['muz_r']),1.8)
    if 'jowl_c' in C: d=smin(d,ellipsoid(q,C['jowl_c'],C['jowl_r']),1.5)
    if 'temple' in C:
        t0=C['temple']; d=smax(d,-sphere(q,(t0[0]+t0[3]*0.86,t0[1],t0[2]),t0[3]),3.0)
    # nose
    n=C['nas'];t=C['tip']
    mid=(0,n[1]*0.45+t[1]*0.55+C['bridge_dy'],n[2]*0.45+t[2]*0.55)
    nose=tube(p,[tuple(C['nas_top'])+(C['nas_r']*1.05,),(0,n[1],n[2],C['nas_r']),(0,mid[1],mid[2],C['bridge_r']),(0,t[1]+0.12,t[2]+0.08,C['tip_r']*0.9)],6)
    d=smin(d,nose,C['nose_k'])
    d=smin(d,sphere(p,t,C['tip_r']),0.6)
    a=C['ala']
    d=smin(d,ellipsoid(q,a,C['ala_r'],rot(-20,0,16)),0.62)
    c=C['col']; d=smin(d,capsule(p,(0,t[1]+0.35,t[2]-0.38),c,C['col_r'],C['col_r']*1.1),0.45)
    r0=C['ala_r'][0]
    d=smax(d,-tube(q,[(a[0]+0.10,a[1]-0.45,a[2]+0.66,0.03),(a[0]+r0+0.10,a[1]+0.05,a[2]+0.40,0.05),(a[0]+r0+0.12,a[1]+0.50,a[2]-0.20,0.03)],5)-0.0,0.62)
    d=smax(d,-ellipsoid(q,C['nost'],C['nost_r'],rot(-28,0,-18)),0.14)
    cx=C['eye_x']-C['canth'][0]
    d=smax(d,-ellipsoid(q,(cx,C['eye_y']+C['canth'][1],-0.05),C['canth_r']),C['canth_k'])
    # lips
    mz,mw,my,mb,mu=C['mouth_z'],C['mouth_w'],C['mouth_y'],C['mouth_back'],C['mouth_up']
    up,lo=lip_curves(C)
    d=smax(d,-tube(p,[(0,my+0.10,mz+1.25,0.16),(0,my-0.12,mz+0.72,0.15)],4),0.45)
    lu=tube(q,up,5); ll=tube(q,lo,5)
    d=smin(d,lu,0.20); d=smin(d,ll,0.22)
    sx=torch.clamp(ax/mw,0,1)
    zc=seam_z(ax,C)
    yl=my+mb*sx*sx
    slit=torch.maximum(torch.abs(z-zc)-C['gap']*0.92*(1-sx**2.5)-0.004, torch.maximum(ax-mw*0.96, y-(yl+0.22+1.45*(1-sx*sx))))
    d=smax(d,-slit,0.06)
    d=smax(d,-ellipsoid(p,(0,my-0.55,mz-1.32),(1.4,0.50,0.36)),0.8)
    # corner dimple
    d=smax(d,-sphere(q,(mw+0.22,my+mb-0.42,mz+mu-0.02),0.10),0.8)
    # eyelids
    ex,ey,ez,er,th,ph=eye_coords(p,C)
    R=C['eye_r']; Rl=R+C['lid_t']
    phu,phl,s=lid_curves(th,C)
    d=smin(d,er-Rl,0.75)
    fo=tube(q,[tuple(C['fold_a'])+(C['fold_r']*0.8,),tuple(C['fold_m'])+(C['fold_r'],),tuple(C['fold_b'])+(C['fold_r']*0.8,)],6)
    d=smin(d,fo,C['fold_k'])
    if 'bags' in C: d=smin(d,tube(q,C['bags'],6),0.42)
    ang=torch.maximum(ph-phu,phl-ph)*R*0.01745
    ends=torch.maximum(C['lid_in']-th,th-C['lid_out'])*R*0.01745
    op=torch.maximum(torch.maximum(torch.maximum(ang,ends),R*0.18+ey),torch.maximum(er-(Rl+C['cut_r']),C['cut_x']-ax))
    # inner corner: a small tapered cut towards the nose, filled by the caruncle
    u=ax-C['eye_x']; u0=-1.02; ut=-C['can_tip']
    tt=torch.clamp((u-ut)/(u0-ut),0,1)
    half=0.44*torch.pow(tt+1e-6,0.85)
    cz=C['can_z']*(1-tt)-0.02*tt
    tri=torch.maximum(torch.maximum(torch.abs(z-cz)-half,torch.maximum(ut-u,u-u0)),ey+0.62)
    op=torch.minimum(op,tri)
    d=smax(d,-op,0.06)
    d=smin(d,caruncle(q,C),0.05)
    d=smax(d,-(er-(R+0.012)),0.02)
    if C['ear']>0: d=smin(d,ear_sdf(p,C),0.35)
    nk=capsule(p,C['neck_a'],C['neck_b'],C['neck_ra'],C['neck_rb'])
    scm=capsule(q,(5.0,8.8,-3.6),(1.1,4.6,-16.5),0.85,0.75)
    nk=smin(nk,scm,1.5)
    return smin(d,nk,1.6)

def paint(V,C,skin=(0.80,0.58,0.46),lip=(0.62,0.27,0.25),brow=(0.13,0.08,0.06)):
    """simple vertex colours for previews"""
    p=tuple(T(V[:,i].astype(np.float32)) for i in range(3))
    ax=torch.abs(p[0]); q=(ax,p[1],p[2])
    up,lo=lip_curves(C)
    dl=torch.minimum(tube(q,up,5),tube(q,lo,5))
    m=torch.clamp(1-(dl-0.0)/0.07,0,1)[:,None]
    c=T(np.array(skin))[None].repeat(len(V),1)
    bl=torch.exp(-(((ax-4.0)/1.9)**2+((p[2]+3.0)/1.7)**2))*(p[1]<3)
    nb=torch.exp(-((p[0]/1.3)**2+((p[2]+3.2)/1.0)**2))*(p[1]<-2)
    red=T(np.array([0.80,0.42,0.36]))[None]
    k=(0.40*bl+0.30*nb)[:,None]; c=c*(1-k)+red*k
    c=c*(1-m)+T(np.array(lip))[None]*m
    kc=torch.clamp(1-(caruncle(q,C)-0.015)/0.05,0,1)[:,None]
    c=c*(1-kc)+T(np.array([0.80,0.36,0.33]))[None]*kc
    a,b,e=C['browr_a'],C['browr_m'],C['browr_b']
    bz=C.get('eb_dz',0.0)
    cur=[(1.15,a[1],a[2]+0.15+bz,0.26),(2.4,b[1],b[2]+0.12+bz,0.24),(3.8,b[1]+0.3,b[2]+0.30+bz,0.17),(5.2,e[1],e[2]+0.55+bz,0.05)]
    cur2=[(u,-99,w,r) for u,_,w,r in cur]
    CC=catmull([(u,0,w,r) for u,_,w,r in cur],8)
    db=None
    for i in range(len(CC)-1):
        dd=capsule((ax,p[2]*0,p[2]),(CC[i][0],0,CC[i][2]),(CC[i+1][0],0,CC[i+1][2]),CC[i][3],CC[i+1][3])
        db=dd if db is None else torch.minimum(db,dd)
    mb=(torch.clamp(1-db/0.10,0,1)*(p[1]<2.5)*0.85)[:,None]
    c=c*(1-mb)+T(np.array(brow))[None]*mb
    return c.cpu().numpy()

NORA=merge(BASE,dict(wr_gain=0.45, chin_c=(0.0,-1.78,-8.30), jaw_front=(0.75,-0.95,-8.0), jaw_ang=(3.55,5.2,-5.1), neck_ra=3.85, neck_rb=4.2, cheek_c=(3.1,0.42,-2.85), ala=(0.74,-3.05,-3.20), ala_r=(0.46,0.88,0.48)))

PAPA=merge(BASE,dict(
    eye_x=3.3, eye_r=1.55, eye_y=0.55,
    cran_c=(0,7.2,3.0), cran_r=(7.4,9.3,8.3), brow_c=(0,2.75,3.6), brow_r=(6.15,4.9,5.2),
    face_c=(0,3.6,-3.1), face_r=(5.5,5.5,7.2),
    jaw_ang=(3.85,5.6,-6.1), jaw_r=1.45, jaw_front=(1.15,-0.75,-9.2), jaw_fr=1.2,
    chin_c=(0.0,-1.75,-9.45), chin_r=(1.35,1.30,1.2),
    cheek_c=(3.3,0.22,-2.9), cheek_r=(2.05,2.15,1.75), cheek_k=2.0,
    zyg_a=(4.3,0.1,-1.7), zyg_b=(6.3,5.6,-0.6), zyg_ra=1.05, zyg_rb=0.85,
    browr_a=(1.1,-1.75,1.75), browr_m=(3.2,-1.60,2.10), browr_b=(5.4,0.35,1.40), browr_r=0.72, brow_k=1.3,
    fold_a=(2.0,-0.85,1.45), fold_m=(3.45,-1.12,1.58), fold_b=(5.35,0.55,0.35), fold_r=0.46, fold_k=0.5,
    sock_x=3.4, sock_y=-2.5, sock_r=(2.0,1.45,1.5), sock_k=1.1,
    nas=(0,-2.05,0.35), nas_r=0.58, nas_top=(0,-1.80,2.0), nose_k=1.05, tip=(0,-4.60,-3.85), tip_r=0.98, bridge_r=0.80, bridge_dy=-0.25,
    ala=(1.10,-3.40,-3.95), ala_r=(0.66,1.05,0.66), col=(0,-2.9,-4.55), col_r=0.38,
    nost=(0.60,-3.55,-4.62), nost_r=(0.30,0.52,0.30),
    muz_c=(0,-1.1,-6.6), muz_r=(2.9,2.2,2.3),
    mouth_z=-6.75, mouth_w=2.45, lipu_r=0.32, lipl_r=0.44, mouth_y=-3.05, mouth_back=1.0, mouth_up=0.0, gap=0.16,
    neck_a=(0,7.6,-6.0), neck_b=(0,8.8,-18.0), neck_ra=4.7, neck_rb=5.1,
    ear=1.10, ear_pos=(6.95,8.9,-1.3), age=1.0,
    lid_u=17.0, lid_l=-24.0, lid_in=-64.0, lid_out=60.0, lid_tilt=-1.5, cut_x=1.70,
    bags=[(1.85,-0.95,-1.25,0.40),(3.3,-1.20,-1.92,0.48),(4.9,-0.15,-1.25,0.38)],
    wr=dict(fore=0.045,glab=0.03,naso=0.075,mario=0.045,crow=0.055,bag=0.035,chin=0.02),
    jowl_c=(3.1,0.9,-7.6), jowl_r=(1.35,1.8,1.35), temple=(6.75,1.6,2.8,1.35),
))

def build(C,fine=0.062,coarse=0.15):
    """the whole head+neck as one mesh, dense around eyes, nose and mouth"""
    zb=C['mouth_z']-1.6
    ax=[axis(-10.5,10.5,fine,coarse,-5.4,5.4),axis(-8.0,18.6,fine,coarse,-5.6,0.4),axis(-16.0,13.6,fine,coarse,zb,2.6)]
    return mesh_ax(lambda p:head_sdf(p,C),ax)

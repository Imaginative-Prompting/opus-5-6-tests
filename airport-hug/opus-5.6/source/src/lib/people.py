"""Loads the baked leads and evaluates them for an expression: everything the renderer needs, in head space (cm)."""
import numpy as np, torch, math, os
import head as H, facerig as FR, groom as G, sdf as S, view as Vw
TONE=dict(NORA=dict(base=(0.60,0.375,0.265),lip=(0.44,0.135,0.115),blush=(0.62,0.235,0.175),under=(0.40,0.21,0.16)),
          PAPA=dict(base=(0.56,0.345,0.245),lip=(0.40,0.165,0.13),blush=(0.60,0.225,0.165),under=(0.37,0.20,0.16)))
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
class Lead:
    def __init__(s,who,root='work'):
        s.who=who; s.C=C=getattr(H,who); z=np.load(f'{root}/{who}_mesh.npz'); s.V,s.Q=z['V'].astype(float),z['Q']
        s.rig=FR.neutral_normals(FR.FaceRig(C,s.V),s.Q); s.hair={k:v for k,v in np.load(f'{root}/{who}_hair.npz').items()}
        s.P0=s.rig.pose({}); s.paint()
    def paint(s):
        C,V,r=s.C,s.V,s.rig; t=TONE[s.who]; ax=np.abs(V[:,0]); y,z=V[:,1],V[:,2]; n=len(V)
        q=tuple(S.T(a.astype(np.float32)) for a in (ax,y,z)); up,lo=H.lip_curves(C)
        dl=torch.minimum(S.tube(q,up,6),S.tube(q,lo,6)).cpu().numpy(); c=np.repeat(np.array(t['base'])[None],n,0)
        def mix(k,col):
            k=np.clip(k,0,1)[:,None]; c[:]=c*(1-k)+np.array(col)*k
        fr=y<2.8
        mix(0.50*np.exp(-((ax-C['cheek_c'][0]-0.7)/1.8)**2-((z-C['cheek_c'][2]-0.1)/1.5)**2)*fr,t['blush'])
        a=C['ala']; mix(0.55*np.exp(-(ax/1.5)**2-((z-a[2]-0.1)/0.95)**2)*(y<-1.8),t['blush'])
        mix(0.35*np.exp(-(ax/1.6)**2-((z-C['chin_c'][2]-0.5)/1.1)**2)*fr,t['blush'])
        mix(0.55*np.exp(-((ax-C['ear_pos'][0]-0.3)/1.0)**2-((y-C['ear_pos'][1]-1.0)/2.2)**2),t['blush'])
        ex,er=C['eye_x'],r.er
        ring=np.exp(-((er-C['eye_r']-0.3)/0.7)**2)*(y<1.8)
        mix(0.42*ring*np.exp(-((z+0.75)/0.9)**2),t['under']); mix(0.30*ring*(z>0),t['under'])
        # lid margins and inner corner
        ang=np.where(r.is_up,r.ph-r.phu,r.phl-r.ph)*C['eye_r']*0.01745
        mar=np.exp(-(np.maximum(ang,0)/0.085)**2)*(er<C['eye_r']+0.55)*(y<C['eye_y']-0.2)*(r.th>-80)*(r.th<72); mix(0.62*mar,(0.58,0.20,0.15))
        kc=H.caruncle(q,C).cpu().numpy(); mix(1-(kc-0.02)/0.05,(0.62,0.17,0.13))
        lip=np.clip(1-(dl-0.01)/0.075,0,1); mix(0.88*lip,t['lip'])
        # inside of the mouth
        sx=np.clip(ax/C['mouth_w'],0,1); yl=C['mouth_y']+C['mouth_back']*sx**2; ins=ss(0.30,0.85,y-yl)*(y<yl+6.0)*(np.abs(z-r.seam)<C['gap']+0.12)*(ax<C['mouth_w']); mix(ins,(0.05,0.012,0.010))
        # shadow of the brow roots and the scalp under hair
        al,ep=G.polar(V); ln=(G.LINE_N if s.who=='NORA' else G.LINE_P)(np.abs(al)); sc=ss(-0.5,5.0,ep-ln)*(ax<7.6)
        if s.who=='NORA': mix(0.80*sc,(0.10,0.055,0.035))
        else: mix(0.10*sc,(0.50,0.40,0.34))
        s.col=np.c_[c,np.ones(n)].astype(np.float32)
        s.wet=(0.75*mar*(r.ph<r.phl+6)+0.42*lip+ins*0.6).clip(0,1).astype(np.float32); s.lipm=lip
    def eval(s,E):
        """-> dict of arrays in head space, cm"""
        e=dict(FR.CH); e.update(E); P=s.rig.pose(e); h=s.hair; o=dict(P=P)
        o['lash'],o['lash_r']=G.lashes(s.C,s.rig,e,**(dict() if s.who=='NORA' else dict(n_up=70,n_lo=30,Lu=0.50,Ll=0.24,rad=0.006)))
        o['brow']=P[h['brow_vi']][:,None]+h['brow_off']; o['brow_r']=h['brow_r']
        if 'mou_vi' in h: o['mou']=P[h['mou_vi']][:,None]+h['mou_off']; o['mou_r']=h['mou_r']
        o['tear'],o['tear_f']=s.tearline(e)
        o['yaw'],o['pitch']=e['yaw'],e['pitch']; return o
    def tearline(s,e,n=40,m=8,wet=1.0):
        """thin meniscus where the lower lid meets the eyeball"""
        C=s.C; V=[];F=[]; off=0
        for sd,sf in ((1,'L'),(-1,'R')):
            th=np.linspace(C['lid_in']+9,C['lid_out']-3,n); pu0,pl0,_=[q.cpu().numpy() for q in H.lid_curves(S.T(th.astype(np.float32)),C)]
            u=np.full(n,e['u'+sf]); l=np.full(n,e['l'+sf]); pu,pl=s.rig.lid_targets(pu0,pl0,u,l,e['pitch'],0.16+0.14*np.clip(l,0,1))
            a=np.radians(th); b=np.radians(pl+0.4); R=C['eye_r']+0.045
            c=np.stack([R*np.cos(b)*np.sin(a),-R*np.cos(b)*np.cos(a),R*np.sin(b)],1); rad=c/np.linalg.norm(c,axis=1,keepdims=True); up=np.stack([-np.sin(b)*np.sin(a),np.sin(b)*np.cos(a),np.cos(b)],1)
            w=0.085*wet*np.sin(np.linspace(0.12,math.pi-0.12,n))**0.5
            for i in range(n):
                for j in range(m):
                    t=2*math.pi*j/m; V.append(c[i]+w[i]*(0.62*math.cos(t)*rad[i]+1.0*math.sin(t)*up[i]))
            for i in range(n-1):
                for j in range(m): F.append((off+i*m+j,off+i*m+(j+1)%m,off+(i+1)*m+(j+1)%m,off+(i+1)*m+j))
            Vv=np.array(V[off:]); Vv[:,0]=(Vv[:,0]+C['eye_x'])*sd; Vv[:,1]+=C['eye_y']; V[off:]=list(Vv); off=len(V)
        return np.array(V,np.float32),np.array(F,np.int32)

"""The two leads inside Blender: objects are built once, then fed baked geometry per frame (positions + velocity for motion blur)."""
import bpy, numpy as np, math, bl, os, subdiv as SD, earfix, sleeve
from bl import NT,mat,mesh,principled
CM=0.01
def vel(m,v):
    a=m.attributes.get('velocity') or m.attributes.new('velocity','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(v,np.float32).ravel())
# ---------- cloth materials; 'rest' in metres, 'seam' = distance to the nearest stitched line in cm
def wool(name,col,col2,fine=1.0,sheen=0.55,seam=True,thread=None):
    m=mat(name); t=NT(m); r=t.attr('rest').outputs['Vector']; n1=t.noise(r,26,4,0.6); n2=t.noise(r,240*fine,4,0.7,0.5); n3=t.noise(r,1100*fine,3,0.7); n4=t.noise(r,7,3,0.5)
    c=t.mix(t.ramp(n2,[(0.30,0.0),(0.72,1.0)]),col,col2); c=t.mix(t.math('MULTIPLY',t.ramp(n3,[(0.52,0.0),(0.70,1.0)]),0.35),c,tuple(min(1,v*1.7+0.02) for v in col2)); c=t.mix(t.math('MULTIPLY',t.ramp(n4,[(0.35,0.0),(0.7,1.0)]),0.22),c,tuple(v*0.72 for v in col))
    h=t.math('ADD',t.math('MULTIPLY',n2,0.55),t.math('ADD',t.math('MULTIPLY',n3,0.35),t.math('MULTIPLY',n1,0.35)))
    if seam:
        xa=t.add('ShaderNodeSeparateXYZ',dict(Vector=t.vmath('ABSOLUTE',t.attr('seamA').outputs['Vector']))).outputs; xb=t.add('ShaderNodeSeparateXYZ',dict(Vector=t.vmath('ABSOLUTE',t.attr('seamB').outputs['Vector']))).outputs; s=t.math('MINIMUM',t.math('MINIMUM',xa[0],xa[1]),t.math('MINIMUM',xa[2],t.math('MINIMUM',xb[0],xb[1]))); g=t.ramp(t.math('MULTIPLY',s,0.25),[(0.0,0.0),(0.022,0.12),(0.075,1.0)]); h2=t.math('MULTIPLY',g,2.6); h=t.math('ADD',h,h2); c=t.mix(t.math('MULTIPLY',t.math('SUBTRACT',1.0,g),0.55),c,tuple(v*0.35 for v in col))
    b=t.bump(h,0.55,0.0011); p=t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':0.92,'Specular IOR Level':0.18,'Sheen Weight':sheen,'Sheen Roughness':0.42,'Sheen Tint':tuple(min(1,v*1.5+0.05) for v in col2)+(1,),'Normal':b}); t.surf(p); return m
def denim(name):
    m=mat(name); t=NT(m); r=t.attr('rest').outputs['Vector']; x,y,z=t.add('ShaderNodeSeparateXYZ',dict(Vector=r)).outputs; w=t.math('SINE',t.math('MULTIPLY',t.math('ADD',t.math('ADD',x,y),t.math('MULTIPLY',z,0.8)),2300)); n=t.noise(r,420,3,0.7); f=t.noise(r,9,4,0.6); st=t.noise(t.vmath('MULTIPLY',r,(300,300,14)),1.0,3,0.6)
    c=t.mix(t.ramp(f,[(0.35,0),(0.75,1)]),(0.030,0.045,0.085),(0.060,0.088,0.150)); c=t.mix(t.math('MULTIPLY',t.ramp(st,[(0.45,0),(0.72,1)]),0.35),c,(0.13,0.17,0.25)); h=t.math('ADD',t.math('MULTIPLY',w,0.25),t.math('MULTIPLY',n,0.8)); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':0.85,'Sheen Weight':0.12,'Specular IOR Level':0.25,'Normal':t.bump(h,0.35,0.0006)})); return m
def knit(name,col,rib=0.0):
    m=mat(name); t=NT(m); r=t.attr('rest').outputs['Vector']; x,y,z=t.add('ShaderNodeSeparateXYZ',dict(Vector=r)).outputs; n=t.noise(r,330,4,0.7); n0=t.noise(r,40,3,0.6); a=t.math('ARCTAN2',y,x); st=t.math('SINE',t.math('ADD',t.math('MULTIPLY',z,1700),t.math('MULTIPLY',t.math('SINE',t.math('MULTIPLY',a,150)),1.4))); h=t.math('ADD',t.math('MULTIPLY',st,0.45),t.math('MULTIPLY',n,0.8))
    c=t.mix(n0,tuple(v*0.78 for v in col),tuple(min(1,v*1.12) for v in col)); c=t.mix(t.math('MULTIPLY',t.ramp(st,[(0.1,1),(0.5,0)]),0.30),c,tuple(v*0.45 for v in col)); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':0.95,'Sheen Weight':0.5,'Sheen Roughness':0.5,'Specular IOR Level':0.15,'Normal':t.bump(h,0.6,0.0012)})); return m
def leather(name,col,sole):
    m=mat(name); t=NT(m); r=t.attr('rest').outputs['Vector']; x,y,z=t.add('ShaderNodeSeparateXYZ',dict(Vector=r)).outputs; n=t.noise(r,60,5,0.65); n2=t.add('ShaderNodeTexVoronoi',dict(Vector=r,Scale=700.0)).outputs[0]; k=t.math('LESS_THAN',z,sole); c=t.mix(t.ramp(n,[(0.3,0),(0.75,1)]),tuple(v*0.62 for v in col),tuple(min(1,v*1.25) for v in col)); c=t.mix(k,c,(0.022,0.016,0.012)); ro=t.math('ADD',t.math('MULTIPLY',n,0.25),t.math('ADD',0.26,t.math('MULTIPLY',k,0.35))); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':ro,'Specular IOR Level':0.5,'Normal':t.bump(t.math('ADD',n2,t.math('MULTIPLY',n,1.5)),0.18,0.0006)})); return m
def horn(name,a,b):
    m=mat(name); t=NT(m); co=t.add('ShaderNodeTexCoord').outputs['Object']; n=t.noise(co,85,4,0.7,1.2); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':t.mix(t.ramp(n,[(0.35,0),(0.65,1)]),a,b),'Roughness':0.22,'Coat Weight':0.4,'Coat Roughness':0.1})); return m
def papermat():
    m=mat('paper'); t=NT(m); im=bpy.data.images.load(os.path.abspath('work/drawing.png'),check_existing=True); hi=bpy.data.images.load(os.path.abspath('work/drawing_h.png'),check_existing=True); hi.colorspace_settings.name='Non-Color'; uv=t.add('ShaderNodeUVMap',uv_map='UVMap'); a=t.add('ShaderNodeTexImage',dict(Vector=uv)); a.image=im; a.interpolation='Cubic'; h=t.add('ShaderNodeTexImage',dict(Vector=uv)); h.image=hi; gm=t.add('ShaderNodeNewGeometry'); back=t.mix(0.86,a.outputs[0],(0.80,0.745,0.65)); c=t.mix(gm.outputs['Backfacing'],a.outputs[0],back)
    b=t.bump(h.outputs[0],0.55,0.0012); p=t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':0.72,'Specular IOR Level':0.28,'Normal':b}); tr=t.add('ShaderNodeBsdfTranslucent',{'Color':c}); mx=t.add('ShaderNodeMixShader'); mx.inputs[0].default_value=0.16; t.l.new(p.outputs[0],mx.inputs[1]); t.l.new(tr.outputs[0],mx.inputs[2]); t.surf(mx); return m
def seamdist(who,V,part,row,rows,stand):
    """signed distances (cm, rest shape) to hem, back seam, front edge / cuff, collar edge; far from a seam they keep their sign so no false lines appear"""
    x,y,z=V.T; P=who=='PAPA'; hem=54.0 if P else 66.0; k=1.0 if P else 166/178; sh=17.8 if P else 15.6; ax=np.abs(x); far=lambda d,m:np.where(m,np.clip(d,-9,9),np.where(d<0,-9.0,9.0))
    a=44*math.pi/180; f=8*math.pi/180; ad=np.array([math.sin(a)*math.cos(f),-math.sin(f),-math.cos(a)*math.cos(f)]); ad/=np.linalg.norm(ad); S=np.array([sh,3.2,143.2*k]); ua,fa=(29.5,26.0) if P else (27.0,23.6); Q=np.c_[ax,y,z]; s=(Q-S)@ad; rad=np.linalg.norm(Q-S-s[:,None]*ad,axis=1); body=part==0; arm=(s>4.0)&(rad<12.5)
    ov=4.2 if P else 3.8; lap=1 if P else -1; L=0.95 if P else 0.85
    A=np.stack([far(z-(hem+3.2),body),far(x,body&(y>1.5)&~arm),far((x+lap*(ov-1.0)),body&(y<-3)&(z<132*k))],1); B=np.stack([np.where(body&(s>20)&(rad<13.5)&(ax>sh+6),np.clip(s-(ua+fa-2.6),-9,9),-9.0),far((rows-row)*L-0.95,part==1),np.full(len(V),9.0)],1); return A.astype(np.float32),B.astype(np.float32)
class Lead:
    def __init__(s,who,close=1,fuzz=0):
        s.who=who; s.k=who[0]+'_'; s.O={}; old=who=='PAPA'; z0=np.load(f'work/static_{who}.npz'); z={k:z0[k] for k in z0.files}; s.Z=z; O=s.O; w=s.k
        # hair by distance: wide shots carry a third of the strands, each thicker; no shot needs all 26 points along these short smooth strands
        def lod(G,R,step,m): j=np.unique(np.linspace(0,R.shape[1]-1,m).round().astype(int)); return (None if G is None else G[::step][:,j]),R[::step][:,j]*(step**.55),j
        c1_,m1=(1,16 if not old else 12) if close else (3 if not old else 2,11 if not old else 9); z['cap'],z['cap_r'],_=lod(z['cap'],z['cap_r'],c1_,m1)
        if not old: z['pony'],z['pony_r'],s.pj=lod(z['pony'],z['pony_r'],1 if close else 3,14 if close else 11); s.ps=1 if close else 3
        s.T={k:dict(ptr=z[k+'__ptr'],idx=z[k+'__idx'],w=z[k+'__w'],F=z[k+'__F']) for k in ('coat','pants','neck','teeth','drop','under') if k+'__F' in z}; fine=lambda k,V:SD.apply(s.T[k],V); blank=lambda k:np.zeros((len(s.T[k]['ptr'])-1,3),np.float32)
        sk=bl.skin('skin_'+who,age=1.0 if old else 0.0,scalp=(0.150,0.148,0.150) if old else (0.020,0.013,0.010)); O['P']=mesh(w+'head',z['rest'],z['Q'],sk,attrs=dict(rest=z['rest'],col=z['col'],wet=z['wet'],scalp=z['scalp'],sss=z['sss']))
        hm=bl.hairmat('hair_'+who,melanin=0.93,red=0.35,rough=0.28,radial=0.32) if not old else bl.hairmat('hair_'+who,tint=(0.80,0.79,0.77),rough=0.30,rand=0.0,mixed=[(0.0,(0.050,0.051,0.056)),(0.24,(0.115,0.119,0.132)),(0.45,(0.33,0.342,0.372)),(0.66,(0.68,0.71,0.765)),(1.0,(0.80,0.84,0.90))]); bm=bl.hairmat('brow_'+who,melanin=0.95,red=0.3) if not old else bl.hairmat('brow_'+who,tint=(0.62,0.60,0.57),rough=0.35,rand=0.0); lm=bl.hairmat('lash_'+who,melanin=1.0,red=0.2) if not old else bm
        H=lambda n,G,R,m:bl.hair(w+n,G,R,m)
        O['cap']=H('cap',z['cap'],z['cap_r'],hm); O['lash']=H('lash',np.zeros_like(z['lash']),z['lash_r'],lm); O['brow']=H('brow',np.zeros(z['brow_r'].shape+(3,),np.float32),z['brow_r'],bm)
        if old: O['mou']=H('mou',np.zeros(z['mou_r'].shape+(3,),np.float32),z['mou_r'],bl.hairmat('mou_'+who,tint=(0.80,0.79,0.77),rough=0.32,rand=0.0,mixed=[(0.0,(0.16,0.16,0.165)),(0.16,(0.42,0.42,0.43)),(0.34,(0.80,0.80,0.81)),(1.0,(0.91,0.91,0.92))]))
        else: O['pony']=H('pony',z['pony'],z['pony_r'],hm); O['wisp']=H('wisp',z['wisp'],z['wisp_r'],hm); s.tie()
        O['tear']=mesh(w+'tear',np.zeros((int(z['tear_f'].max())+1,3)),z['tear_f'],bl.tear_mat()); O['drop']=mesh(w+'drop',blank('drop'),s.T['drop']['F'],bl.tear_mat()); O['teeth']=mesh(w+'teeth',blank('teeth'),s.T['teeth']['F'],principled('teeth',(0.72,0.66,0.55) if old else (0.80,0.76,0.68),0.22,**{'Subsurface Weight':0.4,'Subsurface Radius':(1,.7,.5),'Subsurface Scale':0.002}))
        em,cm_=bl.eye_mats((0.085,0.044,0.020) if not old else (0.075,0.088,0.082)); (bv,bf),(cv,cf)=bl.eyeball(1.0); s.ev=bv; s.cv=cv; er=float(z['eye'][3])*CM; s.er=er
        for i in (0,1): O[f'eye{i}']=mesh(w+'eye',bv*er,bf,em,attrs=dict(rest=bv)); O[f'cor{i}']=mesh(w+'cor',cv*er,cf,cm_)
        hs=bl.skin('hand_'+who,age=0.9 if old else 0.0)
        for sd in 'LR': f=z['hand_q'] if sd=='L' else z['hand_q'][:,::-1]; O['hands'+sd]=mesh(w+'hand'+sd,z['hand_v'],f,hs,attrs=dict(rest=z['hand_v'],col=z['hand_col'],wet=z['hand_wet']))
        lt=leather('shoe_'+who,(0.115,0.052,0.026) if old else (0.150,0.070,0.036),0.028 if old else 0.040)
        for sd in 'LR': O['shoes'+sd]=mesh(w+'shoe'+sd,z['shoe_v'],z['shoe_q'] if sd=='L' else z['shoe_q'][:,::-1],lt,attrs=dict(rest=z['shoe_v']))
        O['neck']=mesh(w+'neck',fine('neck',z['neck_v']),s.T['neck']['F'],knit('knit_'+who,(0.26,0.028,0.038) if old else (0.72,0.66,0.56)),attrs=dict(rest=fine('neck',z['neck_v']))); 
        if old: md=O['neck'].modifiers.new('t','SOLIDIFY'); md.thickness=0.004; md.offset=0; 
        if old: O['under']=mesh(w+'under',fine('under',z['under_v']),s.T['under']['F'],knit('knit_under',(0.105,0.100,0.098)),attrs=dict(rest=fine('under',z['under_v'])))
        c1,c2=((0.018,0.036,0.092),(0.034,0.062,0.145)) if old else ((0.60,0.285,0.018),(0.80,0.42,0.045)); s.wool=wool('coat_'+who,c1,c2); seam=seamdist(who,z['coat_v'],z['part'],z['row'],int(z['rows']),int(z['stand']))
        O['coat']=mesh(w+'coat',fine('coat',z['coat_v']*CM),s.T['coat']['F'],s.wool,attrs=dict(rest=fine('coat',z['coat_v']*CM),seamA=fine('coat',seam[0]),seamB=fine('coat',seam[1]))); md=O['coat'].modifiers.new('t','SOLIDIFY'); md.thickness=0.0036; md.offset=0.0
        O['pants']=mesh(w+'pants',fine('pants',z['pants_v']*CM),s.T['pants']['F'],wool('pant_'+who,(0.030,0.030,0.034),(0.055,0.054,0.058),1.4,0.25,False) if old else denim('denim'),attrs=dict(rest=fine('pants',z['pants_v']*CM))); md=O['pants'].modifiers.new('t','SOLIDIFY'); md.thickness=0.0022
        O['trim_wool']=mesh(w+'trimw',np.zeros((len(z['trw_rest']),3)),z['trw_f'],wool('trim_'+who,c1,c2,1.0,0.5,False),attrs=dict(rest=z['trw_rest'])); O['trim_button']=mesh(w+'btn',np.zeros((len(z['trb_rest']),3)),z['trb_f'],horn('horn_'+who,(0.012,0.009,0.008),(0.045,0.028,0.018)) if old else horn('horn_'+who,(0.10,0.035,0.010),(0.30,0.13,0.035)),attrs=dict(rest=z['trb_rest']))
        s.cache={}; s.fuzz=None
        if fuzz: s.make_fuzz(fuzz,c2)
    def tie(s):
        """the elastic round the root of the ponytail"""
        c=s.Z['tie']*CM; a=np.linspace(0,2*np.pi,40,endpoint=False); b=np.linspace(0,2*np.pi,12,endpoint=False); n=np.array([0,.93,.36]); u=np.array([1.0,0,0]); v=np.cross(n,u); V=[]; F=[]
        for i,x in enumerate(a):
            for y in b: r=0.0098+0.0034*math.cos(y); V.append(c+n*(0.004+0.0040*math.sin(y))+(u*math.cos(x)+v*math.sin(x))*r)
        for i in range(40):
            for j in range(12): F.append((i*12+j,((i+1)%40)*12+j,((i+1)%40)*12+(j+1)%12,i*12+(j+1)%12))
        s.tv=np.array(V); s.O['tie']=mesh('N_tie',s.tv,np.array(F),principled('elastic',(0.05,0.03,0.03),0.8,**{'Sheen Weight':0.5}))
    def make_fuzz(s,n,col):
        r=np.random.default_rng(2); F=s.Z['coat_f']; V=s.Z['coat_v']; a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; A=np.linalg.norm(np.cross(b-a,c-a),axis=1); t=r.choice(len(F),n,p=A/A.sum()); u=np.sqrt(r.random(n)); v=r.random(n); s.ft=t; s.fb=np.stack([1-u,u*(1-v),u*v],1).astype(np.float32); s.fr=r.normal(0,1,(n,2)).astype(np.float32); s.fl=(0.0016+0.0030*r.random(n)**2).astype(np.float32); s.fs=np.where(r.random(n)<0.5,1,-1).astype(np.float32); R=np.full((n,4),0.000014,np.float32)*np.linspace(1,.5,4)
        m=mat('fuzz_'+s.who); q=NT(m); d=q.add('ShaderNodeBsdfDiffuse',{'Color':tuple(min(1,x*1.25) for x in col)+(1,)}); tr=q.add('ShaderNodeBsdfTranslucent',{'Color':tuple(min(1,x*1.4) for x in col)+(1,)}); mx=q.add('ShaderNodeMixShader'); mx.inputs[0].default_value=0.45; q.l.new(d.outputs[0],mx.inputs[1]); q.l.new(tr.outputs[0],mx.inputs[2]); q.surf(mx); s.O['fuzz']=bl.hair(s.k+'fuzz',np.zeros((n,4,3),np.float32),R,m); s.fuzz=True
    def fuzzpos(s,X):
        F=s.Z['coat_f']; T=F[s.ft]; a,b,c=X[T[:,0]],X[T[:,1]],X[T[:,2]]; p=a*s.fb[:,:1]+b*s.fb[:,1:2]+c*s.fb[:,2:]; n=np.cross(b-a,c-a); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12; n=n*s.fs[:,None]; u=b-a; u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-12; v=np.cross(n,u); d=n*0.75+u*s.fr[:,:1]*0.55+v*s.fr[:,1:]*0.55; e=np.array([0,0,-1.0],np.float32)*0.35+u*s.fr[:,1:]*0.5; L=s.fl[:,None]; k=np.linspace(0,1,4); return np.stack([p+n*0.0016+L*(d*q+e*q*q) for q in k],1)
    def geo(s,d):
        """everything as arrays for one frame"""
        w=s.k; g={}; z=s.Z; f=d
        for k in ('P','brow','lash','mou','tear','teeth','pony','neck','under','drop','coat','pants','handsL','handsR','shoesL','shoesR','trim_wool','trim_button'):
            if w+k in f and not (k=='under' and 'N_P' in f): g[k]=f[w+k]          # in the embrace his front is covered; the pullover is only for his own shots
        R,p=f[w+'Rh'].astype(np.float32),f[w+'ph'].astype(np.float32); X=z['cap']@R.T+p; g['cap']=s.press(X,f)
        if 'wisp' in s.O: g['wisp']=s.press(z['wisp']@R.T+p,f); g['tie']=s.tv.astype(np.float32)@R.T+p
        if 'pony' in g: g['pony']=s.press(g['pony'][::s.ps][:,s.pj],f)
        for i in (0,1): E,T=f[w+'eyeR'][i],f[w+'eyeT'][i]; g[f'eye{i}']=(s.ev*s.er)@E.T+T; g[f'cor{i}']=(s.cv*s.er)@E.T+T
        if s.fuzz and 'coat' in g: g['fuzz']=s.fuzzpos(g['coat'])
        if 'coat' in g:
            for sd in 'LR':
                if 'hands'+sd in g: g['hands'+sd]=sleeve.slim(z,s.who,sd,g['hands'+sd],g['coat'])
        for k in s.T:
            if k in g: g[k]=SD.apply(s.T[k],g[k])
        if 'P' in g: g['P']=earfix.apply(z,g['P'],R,p)
        return g
    def press(s,X,f):
        """hair flattens where a hand or the partner's head lies on it"""
        q='N' if s.who=='PAPA' else 'P'
        if q+'_caps' not in f: return X
        C=f[q+'_caps']; g=f[q+'_capg']; c0=X[:,0].mean(0); X=X.copy(); sh=X.shape; root=X[:,0]; ctr=f[s.k+'ph']+f[s.k+'Rh']@np.array([0,.07,.015],np.float32)
        X=X.astype(np.float32); X4=X[:,::4].reshape(-1,3).copy()
        for (ax,ay,az,ra,bx,by,bz,rb),gr in zip(C,g):
            A=np.array([ax,ay,az]); B=np.array([bx,by,bz]); 
            if min(np.linalg.norm(A-ctr),np.linalg.norm(B-ctr))>0.24: continue
            ab=B-A; q4=X4-(0.5*(A+B)).astype(np.float32); m=np.einsum('ij,ij->i',q4,q4).reshape(len(X),-1).min(1)<(np.linalg.norm(ab)/2+max(ra,rb)+0.02)**2; jj=np.where(m)[0]
            if len(jj): q=X4.reshape(len(X),-1,3)[jj]; hq=np.clip(((q-A.astype(np.float32))@ab.astype(np.float32))/np.float32(ab@ab+1e-12),0,1); dq=q-A.astype(np.float32)-hq[...,None]*ab.astype(np.float32); jj=jj[(np.sqrt(np.einsum('ijk,ijk->ij',dq,dq))-ra-(rb-ra)*hq).min(1)<0.016]      # only strands that come near this capsule's surface
            m=jj; Y=X[m]
            if not len(Y): continue
            h=np.clip(((Y-A)@ab)/(ab@ab+1e-12),0,1); v=Y-A-h[...,None]*ab; l=np.linalg.norm(v,axis=2)+1e-9; r=ra+(rb-ra)*h+(0.0004 if gr==3 else 0.001); pen=r-l
            if gr==3: inn=ctr-Y; inn/=np.linalg.norm(inn,axis=2,keepdims=True)+1e-9; n=v/l[...,None]; dn=(n*inn).sum(2,keepdims=True); n=np.where(dn<0.2,inn,n); Y=Y+n*np.maximum(pen,0)[...,None]*1.0
            else: Y=Y+(v/l[...,None])*np.maximum(pen,0)[...,None]
            X[m]=Y
        return X
    def ahead(s,D):
        """works out the figures of a coming frame (numbers only, nothing of Blender is touched), so this can run beside a render"""
        s.nxt={}
        for d in D:
            i=float(d['t'])
            if i not in s.cache: s.nxt[i]=s.geo(d)
    def set(s,d0,d1,d2,fps=24.0,blur=True):
        s.cache.update(getattr(s,'nxt',{})); s.nxt={}
        def G(d): 
            i=float(d['t']); 
            if i not in s.cache: s.cache[i]=s.geo(d)
            return s.cache[i]
        g=G(d1); a,b=(G(d0),G(d2)) if blur else (g,g); keep={float(d['t']) for d in (d0,d1,d2)}; s.cache={k:v for k,v in s.cache.items() if k in keep}; tm=0
        for k,o in s.O.items():
            if k not in g: o.hide_render=True; continue
            o.hide_render=False; X=np.asarray(g[k],np.float32); v=(np.asarray(b[k],np.float32)-np.asarray(a[k],np.float32))*0.5*fps; D=o.data
            if D.bl_rna.identifier=='Mesh': D.vertices.foreach_set('co',X.reshape(-1)); vel(D,v); D.update()
            else: D.attributes['position'].data.foreach_set('vector',X.reshape(-1)); vel(D,v); D.update_tag()

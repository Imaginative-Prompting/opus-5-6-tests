"""Renders shots: blender -P src/bl_shot.py -- scale spp shot[:a-b[:step]] ...   -> render/<q>/<shot>/f####.exr (linear, with depth)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bl_util import *; import bl_house as bh, bl_cat, bl_vac, json, time, glob
from mathutils import Quaternion
a=sys.argv[sys.argv.index('--')+1:]; q,scale,spp=a[0],float(a[1]),int(a[2]); kf=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data','sppk.txt'); spp=int(round(spp*(float(open(kf).read()) if os.path.exists(kf) else 1.0))); jobs=a[3:]; budget=float(os.environ.get('BUDGET','330')); T00=time.time()
def ptmesh(H,D,meta,n):
    q=meta[n]; V,F,mi=D[n+'|V'],D[n+'|F'],D[n+'|M']; o=mesh(n,V,F,[H.M[m] for m in q['mats']],mi,coll=H.col); at=o.data.attributes.new('gco','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',D[n+'|G'].ravel()); bh.crease(o.data,34); o.rotation_mode='QUATERNION'; o['on']=0.0; return o
def keyobj(o,fr,P,Q,vis):
    Q=Q.copy(); 
    for i in range(1,len(Q)):
        if (Q[i]*Q[i-1]).sum()<0: Q[i]=-Q[i]
    k=np.where(vis)[0]
    if len(k) and not vis.all(): P=P[np.clip(np.searchsorted(k,np.arange(len(P))),0,len(k)-1)] if False else P; f0=k[0]; P=P.copy(); P[:f0]=P[f0]; Q[:f0]=Q[f0]; l=k[-1]; P[l+1:]=P[l]; Q[l+1:]=Q[l]
    for j in range(3): fcurve_set(o,'location',j,fr,P[:,j])
    for j,c in enumerate((3,0,1,2)): fcurve_set(o,'rotation_quaternion',j,fr,Q[:,c])
    if not vis.all(): fcurve_set(o,'hide_render',0,fr,(~vis).astype(float),'CONSTANT')
def lightrig(J,fr):
    m=J['mood']; k=bpy.context.scene
    if m not in('mix','open'): return bh.mood(m)
    A=bh.mood('day' if m=='mix' else 'dark'); B=bh.mood('dark' if m=='mix' else 'bright'); mix=np.array(J['mix']); g=mix.mean(1); 
    for L,w in ((A,1-g),(B,g)):
        for l in L.values(): fcurve_set(l.data,'energy',0,fr,l.data.energy*w)
    W=[x for x in bpy.data.worlds]; W[-1].node_tree.nodes['Background'].inputs[1].default_value=.22; return {**A,**{'d'+k_:v for k_,v in B.items()}}
def extra(J,fr,bot):
    for i,l in enumerate(J['lights']):
        t=l.get('type','area'); d=bpy.data.lights.new(f'X{i}','POINT' if t=='point' else 'SPOT' if t=='spot' else 'AREA'); d.color=l.get('color',(1,1,1)); d.energy=l['power']
        if t=='area': d.shape='DISK' if l.get('disk') else 'RECTANGLE'; d.size=l.get('size',.5); d.size_y=l.get('sizey',l.get('size',.5)); d.spread=math.radians(l.get('spread',150))
        else: d.shadow_soft_size=l.get('size',.05)
        if t=='spot': d.spot_size=math.radians(l.get('cone',50)); d.spot_blend=.6
        o=bpy.data.objects.new(f'X{i}',d); bpy.context.scene.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=l.get('glossy',True); locs=np.array(l['locs']) if 'locs' in l else np.array([l['loc']]*len(fr),float); tg=np.array(l['tgts']) if 'tgts' in l else np.array([l.get('at',(0,0,0))]*len(fr),float)
        for j in range(3): fcurve_set(o,'location',j,fr,locs[:,j])
        E=np.array([Vector(b-a_).to_track_quat('-Z','Y')[:] if np.linalg.norm(b-a_)>1e-6 else (1,0,0,0) for a_,b in zip(locs,tg)]); o.rotation_mode='QUATERNION'
        for j in range(4): fcurve_set(o,'rotation_quaternion',j,fr,E[:,j])
        if 'keys' in l: fcurve_set(d,'energy',0,fr,np.array(l['keys'])*l['power'])
    if bot:
        B=bot; n=len(fr); Z=np.load(J['dir']+'/bot.npz'); import vacnames as vn; ib=[x[0] for x in vn.NM].index('base'); M=Z['M'][:,ib]; eye,red=Z['c_eye'],Z['c_red']
        for nm,off,dr,pw,sz,ch in (('Face',(0.0,0,-.075),(0,0,-1),2.3,.20,eye),('Ring',(.0,0,.075),(0,0,1),.45,.22,red)):
            if ch.max()<.01: continue
            d=bpy.data.lights.new(nm,'AREA'); d.shape='DISK'; d.size=sz; d.color=(1,.035,.012); d.spread=math.radians(150); o=bpy.data.objects.new(nm,d); bpy.context.scene.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False; P=np.array([m[:3,:3]@np.array(off)+m[:3,3] for m in M]); R=np.array([Vector(m[:3,:3]@np.array(dr)).to_track_quat('-Z','Y')[:] for m in M]); o.rotation_mode='QUATERNION'
            for j in range(3): fcurve_set(o,'location',j,fr,P[:,j])
            for j in range(4): fcurve_set(o,'rotation_quaternion',j,fr,R[:,j])
            fcurve_set(d,'energy',0,fr,ch*pw*J.get('red',1.0))
def build(name):
    d=f'{ROOT}/data/shots/{name}'; J=json.load(open(d+'/shot.json')); J['dir']=d; n=len(J['cam']); fr=np.arange(n); sc=reset((int(1920*scale),int(1080*scale)),spp); sc.render.fps=24; sc.frame_start=1; sc.frame_end=J['n']
    I=np.load(d+'/items.npz'); names=[str(x) for x in I['names']]; P,Q,vis,mv=I['P'],I['Q'],I['vis'],I['mv']; hm=[x for x in names if '#' not in x and x not in J['wild']]; H=bh.House(only=set(hm)); D=meta=None
    for k,nm in enumerate(names):
        if nm in J['wild'] or not vis[k].any(): 
            if nm in H.O: H.O[nm].hide_render=True
            continue
        if '#' in nm:
            if D is None: z=np.load(f'{ROOT}/data/pieces.npz'); meta=json.loads(str(z['meta'])); D={x:z[x] for x in z.files if '#' in x}
            o=ptmesh(H,D,meta,nm)
        else: o=H.O[nm]
        if mv[k]: keyobj(o,fr,P[k],Q[k],vis[k])
        else: o.location=P[k,0]; o.rotation_quaternion=(Q[k,0,3],*Q[k,0,:3])
    on=dict(dock=1.0,lampT=1.0 if J['mood']!='bright' else 0.0); on.update(J['on'] or {})
    for x,v in on.items():
        if x in H.O: H.O[x]['on']=float(v)
    L=lightrig(J,fr); bh.blinds(H.M,fr,[tuple(map(tuple,s)) for s in J['blinds']]); 
    if J['cat']:
        hd=np.load(d+'/cat/props.npz')['head'][:,:3]; C_=J['cam']; ppm=max(c_['lens']/36*1920/max(.18,float(np.linalg.norm(np.array(c_['eye'])-h_))) for c_,h_ in zip(C_,hd)); keep=float(np.clip(ppm/3000,.22,1.0)); print('FUR',name,round(ppm),round(keep,2),flush=True); bl_cat.load(d+'/cat',keep=keep)
    bot=None
    if J['bot']: bot=bl_vac.load(d+'/bot.npz')
    extra(J,fr,bot)
    for f in glob.glob(d+'/fx_*.npz'): fx(f,fr,H)
    C=J['cam']; c=cam((0,0,0),(1,0,0),35,4,1); E=np.array([x['eye'] for x in C]); A=np.array([x['at'] for x in C]); rot=[]
    for e,t,x in zip(E,A,C): r=Vector(t-e).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(-x['roll'])); rot.append(r if not rot or r.dot(rot[-1])>=0 else -r)
    c.rotation_mode='QUATERNION'
    for j in range(3): fcurve_set(c,'location',j,fr,E[:,j])
    for j in range(4): fcurve_set(c,'rotation_quaternion',j,fr,[r[j] for r in rot])
    fcurve_set(c.data,'lens',0,fr,[x['lens'] for x in C]); c.data.sensor_width=36; c.data.dof.use_dof=True; fcurve_set(c.data.dof,'aperture_fstop',0,fr,[x['f'] for x in C]) if False else setattr(c.data.dof,'aperture_fstop',float(np.mean([x['f'] for x in C])))
    foc=[float(np.dot(np.array(x['focus'] if x['focus'] is not None else x['at'])-np.array(x['eye']),(np.array(x['at'])-np.array(x['eye']))/np.linalg.norm(np.array(x['at'])-np.array(x['eye'])))) for x in C]; fo=bpy.data.objects.new('Focus',None); bpy.context.scene.collection.objects.link(fo); c.data.dof.focus_object=fo
    for j in range(3): fcurve_set(fo,'location',j,fr,[E[i,j]+(A[i]-E[i])[j]/np.linalg.norm(A[i]-E[i])*foc[i] for i in range(n)])
    r=sc.render; MB=os.environ.get('MB','0')=='1'; r.use_motion_blur=J['shutter']>0 and MB; r.motion_blur_shutter=max(J['shutter'],.01); r.motion_blur_position='CENTER'
    vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_vector=not MB; s=r.image_settings; 
    try: s.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    s.file_format='OPEN_EXR_MULTILAYER'; s.color_depth='16'; s.exr_codec='ZIP'
    b=J['bars'] if not isinstance(J['bars'],list) else min(J['bars'][1:J['n']+1]); m=(1080*(1-(16/9)/2.39)/2*b-44)/1080     # rows behind the letterbox are never seen
    if m>.01: r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=0,1,m,1-m
    return J,sc
def fx(path,fr,H):
    """particle meshes: positions per frame for many small instances (feathers, crumbs, dust chunks)"""
    z=np.load(path); V0,F0=z['V'],z['F']; X,R,S=z['X'],z['R'],z['S']; n,m=X.shape[:2]; k=len(V0); F=(F0[None]+np.arange(m)[:,None,None]*k).reshape(-1,F0.shape[1]); col=np.repeat(z['C'],k,0) if 'C' in z else None; import struct; p=f'{path[:-4]}_{os.getpid()}.pc2'; f=open(p,'wb'); f.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,m*k,float(fr[0]),1.0,n))
    for i in range(n): f.write(((V0[None]*S[i][:,None,None])@R[i].transpose(0,2,1)+X[i][:,None]).astype(np.float32).tobytes())
    f.close(); mt=str(z['mat']); mat=H.M.get(mt) or pbr('fxm',tuple(map(float,z['rgb'])),.8); o=mesh(os.path.basename(path),np.repeat(X[0],k,0),F,[mat],coll=H.col); a=o.data.attributes.new('gco','FLOAT_VECTOR','POINT'); pc2(o,p,float(fr[0]))
FAST=set('s200 s210 s220 s230 s240 s260 s265 s270 s280 s310 s320 s330 s340 s345 s350 s360 s400'.split())      # blur hides what a few more samples would buy
for j in jobs:
    nm,*r=j.split(':'); SJ=f'{ROOT}/data/shots/{nm}/shot.json'; mt0=os.path.getmtime(SJ); J,sc=build(nm); od=f'{ROOT}/render/{q}/{nm}'; os.makedirs(od,exist_ok=True); fr=list(range(1,J['n']+1)); 
    if r and r[0]: x=r[0].split('-'); fr=[f for f in fr if int(x[0])<=f<=int(x[-1])]
    if len(r)>1: fr=fr[::int(r[1] or 1)]
    if J.get('spp') or nm in FAST: sc.cycles.samples=int(spp*(J.get('spp') or .75))
    if len(r)>2: sc.cycles.samples=int(r[2])
    for f in fr:
        out=f'{od}/f{f:04d}'+(f'_{r[2]}' if len(r)>2 else '')+'.exr'
        if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(f'{ROOT}/data/shots/{nm}/shot.json') and not os.environ.get('FORCE'): continue
        if time.time()-T00>budget: print('BUDGET',nm,f,flush=True); break
        t=time.time(); sc.frame_set(f); sc.render.filepath=out+'.part'; bpy.ops.render.render(write_still=True); g=[x for x in (out+'.part',out+'.part.exr') if os.path.exists(x)]; 
        if os.path.getmtime(SJ)!=mt0: os.remove(g[0]); print('CHANGED',nm,f,flush=True); break          # exported again meanwhile: these pictures would be old ones
        os.replace(g[0],out); print('F',nm,f,round(time.time()-t,2),flush=True)
    for p in glob.glob(f'{ROOT}/data/tmp_blind*_{os.getpid()}.pc2')+glob.glob(f'{ROOT}/data/shots/{nm}/*_{os.getpid()}.pc2'): os.remove(p)

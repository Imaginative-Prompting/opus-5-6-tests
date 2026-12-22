"""b_shot.py -- SHOT frames quality [tag]
jobs separated by + share one Blender session. frames: 'all', 'a-b', 'a,b,c' or 'a-b:step'. quality: draft | mid | final. Writes work/frames/SHOT[tag]/%04d.exr (final, mid) or .png (still)"""
import sys,os,time,math,threading; sys.path.insert(0,'src/lib')
import bpy,numpy as np,bl,hall,lead_bl as LB,shots as SH
BEGAN=time.time(); LIMIT=60*float(os.environ.get('TICKET_MIN','5'))        # the graphics chip is shared: a ticket gives its place back after a few minutes, the rest goes into the next one
up=lambda: time.time()-BEGAN>LIMIT
def rec(*a):
    """live timing log"""
    open('work/render_times.log','a').write(time.strftime('%H:%M:%S ')+' '.join(map(str,a))+'\n')
SPP=dict(S11=(22,.08),S12=(22,.08),S13=(22,.08),S02=(48,.05),S05=(48,.05),S06=(48,.045),S07=(40,.05),S20=(40,.05),S21=(40,.05))          # small faces need more samples; whole-frame motion blur needs fewer (and costs four times as much)
BLUR=dict(S11=(0,999),S12=(0,999),S13=(0,999),S14=(0,42),S19=(18,56))        # frames with fast movement get motion blur
WIDE={'S02','S05','S06','S11','S12','S13','S14','S19','S20','S21'}
def run(argv):
    a=[x for x in argv if not x.startswith('-')]; keep='-k' in argv; n=a[0]; LB.sleeve.K[0]=SH.sleeve_k(n); q=a[2] if len(a)>2 else 'draft'; tag=a[3] if len(a)>3 else ''; S=SH.SHOTS[n]; N=SH.nframes(n); t0=time.time()
    def frames(x):
        if x=='all': return list(range(N))
        if ',' in x or x.isdigit(): return [int(v) for v in x.split(',') if v]
        r,_,st=x.partition(':'); p,_,w=r.partition('-'); return list(range(int(p),min(int(w),N-1)+1,int(st or 1)))
    I=frames(a[1]); Q=dict(draft=dict(w=960,h=540,spp=20,thr=.10),still=dict(w=1280,h=720,spp=48,thr=.04),mid=dict(w=1920,h=1080,spp=28,thr=.08),final=dict(w=1920,h=1080,spp=32,thr=.05))[q]; png=q=='still'
    if q=='final': Q['spp'],Q['thr']=SPP.get(n,(32,.06))
    L=dict(SH.LIGHT[S['light']]); L.update(S.get('lit',{})); bl.reset()
    def doors(s): return float(SH.ease([(k,(v,)) for k,v in S['doors']],s)[0][0]) if 'doors' in S else 0.0
    moving='doors' in S and any(abs(doors(i/24)-doors(I[0]/24))>1e-3 for i in I)
    H=hall.Hall(dawn=L['dawn'],doors=doors(I[0]/24),lamps=L['lamps'],detail=1)
    if L['sun']>0: hall.sun(math.radians(L.get('elev',6.5)),5.2*L['sun'],(1.0,0.62,0.31),az=math.radians(180-L.get('az',9)))
    who=S['who']; close=0 if n in WIDE else 1; P=LB.Lead('PAPA',close,S.get('fuzz',0)) if 'P' in who else None; Nn=LB.Lead('NORA',close,S.get('fuzz',0)) if 'N' in who else None
    paper=None
    if 'P' in who:
        import subdiv as SD; pt=np.load('work/paper_table.npz'); PT={k:pt[k] for k in pt.files}; puv=SD.apply(PT,PT['uv']); paper=bl.mesh('paper',np.zeros((len(puv),3)),PT['F'],LB.papermat(),uv=puv)
    case=None
    if 'N' in who: import props; case=props.suitcase()
    if 'extra' in S: import props; props.extra(S['extra'],L)
    s=bl.setup(Q['w'],Q['h'],Q['spp'],exr=not png,mb=True,thr=Q['thr'],exposure=0.0); s.render.use_persistent_data=True; s.cycles.use_guiding=False; s.view_settings.look='None' if not png else 'AgX - Medium High Contrast'
    if not png: s.render.image_settings.color_mode='RGB'
    try: bl.notinglass([bl.area(lp,lt,ls,lw,lc) for (lp,lt,ls,lw,lc) in S.get('key',[])])
    except Exception as e: print('RENDER light linking',repr(e),flush=True)
    CAM=bl.camera((0,0,1),(0,1,1),50,2.8,1.0); D=CAM.data; C_={}; REF={}
    def load(i):
        if i not in C_: z=np.load(f'work/bake/{n}/{i+1:04d}.npz'); C_[i]=SH.tweak(n,i,{k:z[k] for k in z.files})
        return C_[i]
    def camat(sec,d):
        if S['cam']=='run':
            y=float(d['N_ph'][1]); base=S.get('cam_y'); w=min(1,max(0,sec/S['dur'])); return np.array([3.05-0.25*w,y-0.62+0.10*w,1.30]),np.array([-.05,y-0.20,1.16]),42.0
        if S['cam']=='paper':          # framed on the drawing where it rests in the middle of the shot
            if 'pf' not in REF:
                G=np.load(f'work/bake/{n}/{N//2+1:04d}.npz')['paper'].reshape(31,43,3); u3=lambda v:v/np.linalg.norm(v); r=u3((G[:,-1]-G[:,0]).mean(0)); u=u3((G[-1]-G[0]).mean(0)); REF['pf']=(G.mean((0,1)),r,u,np.cross(r,u))
            c,r,u,q=REF['pf']; a,b,l=SH.ease(S['pcam'],sec,True); w=min(1,max(0,sec/S['dur'])); w=w*w*(3-2*w); k0,k1=S['pcam'][0],S['pcam'][-1]; a=np.array(k0[1])*(1-w)+np.array(k1[1])*w; b=np.array(k0[2])*(1-w)+np.array(k1[2])*w; return c+r*a[0]+u*a[1]+q*a[2],c+r*b[0]+u*b[1],float(l)
        p,t,l=SH.ease(S['cam'],sec,S.get('smooth',True)); return p,t,float(l)
    def focus(sec,d,pos,fwd):
        f=S['foc']; 
        def pt(x):
            if isinstance(x,str): 
                if x in ('papa','papaface'): return d['P_ph']+d['P_Rh']@np.array([0,-.018,0])
                if x in ('nora','noraface'): return d['N_ph']+d['N_Rh']@np.array([0,-.018,0])
                if x=='paper' or x=='floor': return d['paper'].reshape(31,43,3)[S.get('fp',(14,21))]
            return np.asarray(x,float)
        if isinstance(f,list): return float(SH.ease([(k,(float((pt(v)-pos)@fwd),)) for k,v in f],sec)[0][0])
        return float((pt(f)-pos)@fwd)
    def shake(sec):
        """a held camera breathes"""
        r=np.random.default_rng(abs(hash(n))%1000 if 0 else sum(map(ord,n))); k=S.get('shake',1.0); o=np.zeros(5)
        for j in range(5): o[j]=sum(math.sin(sec*2*math.pi*f+r.random()*6.28)/w for f,w in ((.23,1),(.41,1.4),(.83,2.6),(1.7,6)))
        return k*o*np.array([.0032,.0032,.0030,.0009,.0009])
    out=f'work/frames/{n}{tag}' if not png else 'work/still'; os.makedirs(out,exist_ok=True); print('RENDER built',round(time.time()-t0,1),flush=True); rec(n,q,'built',round(time.time()-t0,1)); tt=time.time(); k=0
    def setcam(sec,d,fr):
        p,t,l=camat(sec,d); o=shake(sec); p=np.asarray(p,float)+o[:3]; t=np.asarray(t,float)+o[:3]*0.4; CAM.location=p; bl.look_at(CAM,t); CAM.rotation_euler.rotate_axis('X',o[3]*.6); CAM.keyframe_insert('location',frame=fr); CAM.keyframe_insert('rotation_euler',frame=fr); fw=(np.asarray(t)-p); fw/=np.linalg.norm(fw); return p,fw,l
    for i in I:
        if os.path.exists('work/STOP_RENDER') or up(): rec(n,'stopped by file' if not up() else 'time is up, the rest goes into the next ticket'); break
        ext='png' if png else 'exr'; fn=f'{out}/{n}{tag}_{i:04d}' if png else f'{out}/{i:04d}'
        if keep and os.path.exists(fn+'.'+ext): continue
        tu=time.time()
        lo,hi=BLUR.get(n,(1,0)); mb=lo<=i<=hi or q!='final'
        if who: d1=load(i); d0,d2=(load(i-1),load(i+1)) if mb or S['cam']=='run' else (d1,d1)
        else: d0=d1=d2={}
        for kk in [x for x in C_ if x<i-1]: del C_[kk]
        if moving and k: 
            for o in [o for o in bpy.data.objects if o.name.split('.')[0] in ('leaf','stile','dots','side')]: bpy.data.objects.remove(o,do_unlink=True)
            H.leaves(doors(i/24))
        CAM.animation_data_clear(); setcam((i-1)/24,d0,i-1); setcam((i+1)/24,d2,i+1); p,fw,l=setcam(i/24,d1,i); D.lens=l; D.dof.use_dof=True; D.dof.aperture_fstop=S['f']; D.dof.focus_distance=max(.05,focus(i/24,d1,p,fw)); D.dof.aperture_blades=0
        if P: P.set(d0,d1,d2,blur=mb)
        if Nn: Nn.set(d0,d1,d2,blur=mb)
        if paper is not None:
            if 'paper' in d1: paper.hide_render=False; paper.data.vertices.foreach_set('co',SD.apply(PT,d1['paper']).ravel()); LB.vel(paper.data,SD.apply(PT,(d2['paper']-d0['paper'])*12.0 if 'paper' in d0 and 'paper' in d2 else d1['paper']*0)); paper.data.update()
            else: paper.hide_render=True
        if case is not None and 'caseR' in d1: props.place(case,d0,d1,d2,i)
        if 'per' in S: S['per'](H,i,i/24)
        if S.get('board'): import boardanim; boardanim.step(H,i)
        elif k==0 and n not in ('S01','S02'): import boardanim; boardanim.step(H,10**5)          # by now the flight has landed
        if s.render.use_motion_blur!=mb: s.render.use_motion_blur=mb
        s.frame_set(i); part=os.path.abspath(f'{out}/part_{os.getpid()}_{i:04d}'); s.render.filepath=part; t1=time.time()
        if '-prof' in argv:
            for (w_,h_,sp_,th_,mb_) in ((960,540,16,.1,True),(960,540,16,.1,True),(960,540,16,.1,False),(960,540,16,.1,False),(1280,720,32,.06,False),(1920,1080,16,.1,False),(1920,1080,32,.06,False),(1920,1080,32,.06,True),(1920,1080,64,.035,False)):
                s.render.resolution_x,s.render.resolution_y=w_,h_; s.cycles.samples=sp_; s.cycles.adaptive_threshold=th_; s.render.use_motion_blur=mb_; t1=time.time(); bpy.ops.render.render(write_still=True); rec('prof',n,i,w_,sp_,th_,'blur' if mb_ else 'sharp',round(time.time()-t1,1),'s (update',round(t1-tu,1),')'); os.replace(part+'.'+ext,f'work/tmp/prof_{n}_{i}_{w_}_{sp_}_{int(mb_)}.'+ext)
            k+=1; continue
        # while this frame renders, the figures of the next one are worked out beside it
        L_=list(I); nx=next((x for x in L_[L_.index(i)+1:] if not (keep and os.path.exists(f'{out}/{x:04d}.{ext}'))),None) if who and not png else None; th=None
        if nx is not None and not up():
            def ahead(j=nx):
                try:
                    mj=lo<=j<=hi or q!='final'; E=[load(j)]+([load(j-1),load(j+1)] if mj or S['cam']=='run' else [])
                    for L in (P,Nn):
                        if L: L.ahead(E if mj else E[:1])
                except Exception as e: print('RENDER ahead',repr(e),flush=True)
            th=threading.Thread(target=ahead); th.start()
        bpy.ops.render.render(write_still=True); os.replace(part+'.'+ext,os.path.abspath(fn)+'.'+ext); k+=1; t2=time.time()
        if th: th.join()
        rec(n,q,i,'update',round(t1-tu,1),'render',round(t2-t1,1),'+ next',round(time.time()-t2,1))
        if k<=2 or k%12==0: print('RENDER',n,i,round(time.time()-t1,1),'s; avg',round((time.time()-tt)/k,1),flush=True)
    print('RENDER done',n,k,'frames',round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    # several jobs may share one ticket: job arguments separated by '+'
    import traceback; J=[[]]
    for x in sys.argv[sys.argv.index('--')+1:]:
        if x=='+': J.append([])
        else: J[-1].append(x)
    for j in J:
        if up() or os.path.exists('work/STOP_RENDER'): break
        try: run(j)
        except Exception as e: print('RENDER FAILED',j,repr(e)); traceback.print_exc()

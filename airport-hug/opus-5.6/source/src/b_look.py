import sys,os; sys.path.insert(0,'src/lib')
import bl,bpy,numpy as np,math,time
a=sys.argv[sys.argv.index('--')+1:]; who=a[0]; spp=int(a[1]) if len(a)>1 else 96; tag=a[2] if len(a)>2 else ''
bl.reset(); d=np.load(f'work/look_{who}.npz'); cm=0.01
old=who=='PAPA'; sk=bl.skin('skin',age=1.0 if old else 0.0)
hm=bl.hairmat('hair',melanin=0.93,red=0.35,rough=0.28,radial=0.32) if not old else bl.hairmat('hair',tint=(0.80,0.79,0.77),rough=0.34,rand=0.0)
bm=bl.hairmat('brow',melanin=0.95,red=0.3) if not old else bl.hairmat('brow',tint=(0.62,0.60,0.57),rough=0.35,rand=0.0)
o=bl.mesh('head',d['P']*cm,d['Q'],sk,attrs=dict(rest=d['rest']*cm,col=d['col'],wet=d['wet']))
bl.hair('lash',d['lash']*cm,d['lash_r']*cm,bl.hairmat('lash',melanin=1.0,red=0.2) if not old else bm); bl.hair('brow',d['brow']*cm,d['brow_r']*cm,bm)
for k in ('cap','pony','wisp','mou'):
    if k in d: bl.hair(k,d[k]*cm,d[k+'_r']*cm,hm)
bl.mesh('tear',d['tear']*cm,d['tear_f'],bl.tear_mat())
em,cm_=bl.eye_mats((0.17,0.085,0.035) if not old else (0.10,0.115,0.105)); ex,ey,ez,er=d['eye']; (bv,bf),(cv,cf)=bl.eyeball(1.0)
for s in (1,-1):
    for V,F,m in ((bv,bf,em),(cv,cf,cm_)):
        e=bl.mesh('eye',V,F,m); e.scale=(er*cm,)*3; e.location=(s*ex*cm,ey*cm,0); e.rotation_euler=(math.radians(-d['gaze'][1]),0,math.radians(d['gaze'][0]))
# clothing stand-in and light
bl.mesh('bust',np.array([[-3,3,-.35],[3,3,-.35],[3,-3,-.35],[-3,-3,-.35]]),np.array([[0,1,2,3]]),bl.principled('b',(0.05,0.06,0.09),0.8))
bl.world((0.10,0.13,0.19),0.55)
bl.area((-0.9,-1.0,0.55),(0,0,-0.02),0.7,9,(1.0,0.86,0.70)); bl.area((1.3,-0.5,0.1),(0,0,0),1.2,5,(0.55,0.72,1.0)); bl.area((0.5,1.1,0.6),(0,0.05,0),0.5,16,(1.0,0.80,0.55)); bl.area((-0.8,1.0,0.3),(0,0.05,0),0.4,7,(1.0,0.85,0.7))
s=bl.setup(1000,1000,spp)
cams=dict(front=((-0.16,-0.86,0.0),(0,0,-0.018),62),close=((-0.20,-0.50,0.01),(0.0,0,-0.018),75),side=((-0.80,-0.22,0.02),(0,0.05,-0.02),55))
for k in (a[3].split(',') if len(a)>3 else ['front','close']):
    p,t,l=cams[k]; bl.camera(p,t,l,2.8,focus=np.linalg.norm(np.array(p)-np.array([0,-0.015,0]))); t0=time.time(); bl.shoot(f'work/look_{who}_{k}{tag}.png'); print('RENDER',k,round(time.time()-t0,1))

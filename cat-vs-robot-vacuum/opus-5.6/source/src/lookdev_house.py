import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bl_util import *; import bl_house as bh, bl_cat, bl_vac, time
a=sys.argv[sys.argv.index('--')+1:]; kind,views,spp=a[0],a[1].split(','),int(a[2])
sc=reset((1280,720),spp); H=bh.House(); L=bh.mood(kind); bh.blinds(H.M,None,dict(day=(1.0,-12.0),dark=(1.0,74.0),bright=(0.0,0.0))[kind])
for n in ('lampT',): H.O[n]['on']=1.0 if kind!='bright' else 0
H.O['dock']['on']=1.0
if kind=='bright': H.O['door'].rotation_quaternion=Euler((0,0,math.radians(-100))).to_quaternion() if False else __import__('mathutils').Euler((0,0,math.radians(-95))).to_quaternion()
V=dict(wide=((2.25,-1.95,1.15),(-.75,1.35,.55),24),south=((.2,1.0,1.0),(-.3,-2.5,.75),28),kitchen=((.3,-1.6,1.2),(3.6,.2,.9),28),floor=((1.6,-2.2,.16),(.4,1.4,.45),30),owner=((-4.0,-1.07,1.5),(1.2,-.6,.35),24),shelf=((.3,-.4,1.3),(1.3,-2.5,1.35),32),sofa=((.9,.2,.75),(-.6,1.75,.6),45))
if kind!='day':
    world_=0
for v in views:
    l,t,le=V[v]; cam(l,t,le); sc.render.filepath=f'{ROOT}/test/hs_{kind}_{v}.png'; t0=time.time(); bpy.ops.render.render(write_still=True); print('VIEW',v,round(time.time()-t0,1))

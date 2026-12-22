import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bl_util import *; import bl_cat, time
a=sys.argv[sys.argv.index('--')+1:]; views=a[0].split(',') if a else ['side','front','face','sit','hall']; spp=int(a[1]) if len(a)>1 else 64
sc=reset((1280,720),spp); world((.32,.36,.42),.55); C=bl_cat.load(f'{ROOT}/data/lookdev')
fl=mesh('floor',[(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)],[pbr('fl',(.42,.36,.31),.45)]); wl=mesh('wall',[(-4,1.6,0),(4,1.6,0),(4,1.6,3),(-4,1.6,3)],[(0,1,2,3)],[pbr('wl',(.33,.40,.42),.8)])
area((-.7,-1.2,1.6),(.1,0,.15),.9,38,(1,.93,.84)); area((1.6,.9,1.1),(.1,0,.2),.6,34,(1,.80,.58)); area((-1.5,.8,.9),(.1,0,.2),.8,16,(.65,.80,1))
V=dict(side=(1,(.05,-1.55,.24),(.045,0,.15),50),front=(1,(1.15,-.62,.33),(.22,0,.16),60),face=(1,(.86,-.30,.30),(.375,0,.262),85),sit=(2,(1.05,-.85,.30),(.08,0,.18),55),sitf=(2,(.95,-.10,.40),(.20,0,.33),70),hall=(3,(.75,-1.35,.30),(.04,0,.20),50),hallf=(3,(.75,-.70,.27),(.20,-.05,.20),75),cro=(4,(1.05,-.62,.24),(.20,0,.13),60),crof=(4,(1.0,-.05,.16),(.3,0,.13),75),sitc=(2,(.80,-.42,.36),(.20,0,.325),85),nose=(2,(.62,-.21,.345),(.262,0,.318),110),prof=(1,(.36,-.75,.27),(.35,0,.255),85))
for v in views:
    f,l,t,le=V[v]; sc.frame_set(f); cam(l,t,le,2.8 if v in('face','sitf') else 5.6); sc.render.filepath=f'{ROOT}/test/ld_{v}.png'; t0=time.time(); bpy.ops.render.render(write_still=True); print('VIEW',v,round(time.time()-t0,1))

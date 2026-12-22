import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bl_util import *; import bl_cat, bl_vac, time
a=sys.argv[sys.argv.index('--')+1:]; views=a[0].split(','); spp=int(a[1])
sc=reset((1280,720),spp); world((.32,.36,.42),.35)
fl=mesh('floor',[(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)],[pbr('fl',(.22,.15,.10),.30)]); wl=mesh('wall',[(-4,2.2,0),(4,2.2,0),(4,2.2,3),(-4,2.2,3)],[(0,1,2,3)],[pbr('wl',(.20,.26,.28),.8)])
B=bl_vac.load(f'{ROOT}/data/lookdev/vac.npz'); C=bl_cat.load(f'{ROOT}/data/lookdev/vcat')
area((-.7,-1.4,1.8),(.1,0,.25),.9,45,(1,.93,.84)); area((1.8,1.2,1.4),(.1,0,.3),.8,60,(1,.78,.55)); area((-1.6,1.0,1.1),(.1,0,.3),.8,30,(.55,.78,1))
V=dict(puck=(1,(.62,-.75,.36),(.02,0,.03),50),puckf=(1,(1.0,-.18,.12),(0,0,.045),60),top=(1,(.35,-.3,.55),(.03,0,.03),50),mon=(2,(1.55,-.75,.18),(.12,0,.42),45),face=(2,(1.10,-.16,.38),(.05,0,.47),60),duel=(2,(.55,-2.3,.42),(.45,0,.33),45),grille=(3,(1.10,-.16,.38),(.05,0,.47),60))
for v in views:
    f,l,t,le=V[v]; sc.frame_set(f); cam(l,t,le,4 if v in('face','grille') else 5.6); sc.render.filepath=f'{ROOT}/test/ld_{v}.png'; t0=time.time(); bpy.ops.render.render(write_still=True); print('VIEW',v,round(time.time()-t0,1))

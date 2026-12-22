# head under the film's lamp: warm pendant above the table, cool window behind
import sys,os; sys.path.insert(0,'src'); import numpy as np,bpy,time,math; from bl import *; import actor
a=os.environ; clean(); sc=setup(int(a.get('W','1920')),int(a.get('H','1080')),int(a.get('SPP','160')),.02); world((.10,.14,.24),.10)
def lamp(loc,p): area('bulb',loc,(0,-20,-40),9,p,(1,.66,.36)); 
area('key',(-16,-50,40),(0,-8,-4),float(a.get('KS','16')),float(a.get('KP','2.2e4')),(1,.70,.42)); area('table bounce',(0,-34,-46),(0,-5,-5),46,3.2e3,(1,.74,.50)); area('win',(75,60,30),(0,0,0),70,3.0e4,(.42,.60,1.)); area('kick',(-70,55,20),(0,0,0),40,1.4e4,(1.,.62,.36)); area('front fill',(30,-160,25),(0,0,0),70,8e3,(.75,.82,1))
A=actor.Actor(); co=camera(lens=85); co.data.dof.use_dof=True; co.data.dof.aperture_fstop=2.8
shots=dict(cu=((20,-92,1),(0,-6,-3.5),85),q=((-52,-75,3),(0,-6,-3.5),85),eyes=((14,-66,3),(1.,-6,-1),135),mouth=((-16,-52,-6),(0,-7,-7),105),low=((8,-70,-22),(0,-6,-4),70))
for nm in a.get('SHOTS','cu q').split():
    lo,tg,le=shots[nm]; look(co,lo,tg); co.data.lens=le; co.data.dof.focus_distance=(Vector(lo)-Vector(tg)).length-1.5
    P=dict(relax=.9,close=.6); P.update(eval(a.get('POSE','{}'))); g=eval(a.get('GAZE','((0,0),(0,0))')); A.pose(P,g); t=time.time(); sc.render.filepath=os.path.abspath(f'tests/fl_{nm}.png'); bpy.ops.render.render(write_still=True); print('render %.1f s'%(time.time()-t),nm)

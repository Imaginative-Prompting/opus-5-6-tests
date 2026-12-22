# test frames through the real pipeline, then where the time goes on the last one
import sys,os,time; sys.path.insert(0,'src'); os.environ.update(JOBS='chew:66 twirl:72 lift:62 bite:34 slurp:26 worth:52',RES='.5',SPP='48',NOISE='.03',OUT='tests/f',FORCE='1'); import film, bpy, numpy as np
film.main(); sc=bpy.context.scene
def go(name,spp):
    sc.cycles.samples=spp; t=time.time(); sc.render.filepath=os.path.abspath('tests/_prof.png'); bpy.ops.render.render(write_still=True); print('frame prof %-22s spp %3d  %.1f s'%(name,spp,time.time()-t),flush=True)
go('all',1); go('all',48)
sc.render.resolution_x,sc.render.resolution_y=1920,1080; go('1080p',1); go('1080p',48); sc.render.resolution_x,sc.render.resolution_y=960,540
for o in bpy.data.objects:
    if o.name.startswith('steam') or o.name.startswith('lt'): o.hide_render=True
go('no steam, no street',48); sc.cycles.max_bounces=5; sc.cycles.diffuse_bounces=2; sc.cycles.transmission_bounces=6; go('fewer bounces',48)

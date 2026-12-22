camdata=bpy.data.cameras.new('A camera')
cam=bpy.data.objects.new('Dolly',camdata)
sc.collection.objects.link(cam);sc.camera=cam
camdata.clip_start=.033;camdata.clip_end=2000
camdata.lens=45
camdata.dof.use_dof=False
camdata.dof.aperture_blades=9
camdata.dof.aperture_fstop=3.5
def aim(p,t,lens=45,roll=0):
    cam.location=p
    cam.rotation_euler=((V(t)-V(p)).to_track_quat('-Z','Y')@euler(z=roll)).to_euler()
    camdata.lens=lens
    camdata.dof.focus_distance=(V(t)-V(p)).length-.24
def pose(f):
    if f==0:aim((4.63,-5.9,1.218),(0,-.328,.54),49)
    if f==1:aim((2.63,-6.9,.636),(0,-.494,.56),53)
    if f==2:aim((6.72,-2.3,1.78),(0,-.155,.626),43)
    if f==3:aim((-2.54,-5.5,2.154),(0,-.56,.63),42)

args=sys.argv[sys.argv.index('--')+1:]
folder=args[0]
sc.render.resolution_percentage=int(args[1])
sc.cycles.samples=int(args[2])
frames=[]
for a in args[3:]:
    if '-' in a:
        l,r=map(int,a.split('-'));frames.extend(range(l,r+1))
    else:frames.append(int(a))
active={k:v for k,v in groups.items() if k[0] not in ('infrastructure','city','runway') and not k[0].startswith('ridge')}
indices=sorted(set(f+j for f in frames for j in [-1,0,1]))
meta={}
prev={}
for f in indices:
    pose(f)
    def event(a,d):return pulse(f,a,d)
    for emitter,strength in [(optic,(.23+6.9*ramp(f,98,103)+17*event(100,10)+14*event(150,12)+20*event(228,16))),(heart,11.2+16*event(89,18)+7*event(132,8)+18*event(165,24)+3.2*sin(.149*f)+7*event(231,18)),(lamp,7.8+5.2*event(54,16)-3.2*ramp(f,85,100))]:
        lightpow=emitter.inputs['Emission Strength']
        lightpow.default_value=strength
        lightpow.keyframe_insert('default_value',frame=f)
    for key,obj in active.items():
        if key in prev and obj.rotation_quaternion.dot(prev[key])<0:obj.rotation_quaternion.negate()
        prev[key]=obj.rotation_quaternion.copy()
        for v in ['location','rotation_quaternion','scale']:obj.keyframe_insert(v,frame=f)
    for l,p in lamps:l.keyframe_insert('location',frame=f)
    cam.keyframe_insert('location',frame=f)
    cam.keyframe_insert('rotation_euler',frame=f)
    camdata.keyframe_insert('lens',frame=f)
    camdata.dof.keyframe_insert('focus_distance',frame=f)
    meta[f]=[list(cam.location),list(cam.rotation_euler.to_quaternion()),camdata.lens,{k[0]+str(k[1]):list(obj.location) for k,obj in active.items()}]
json.dump(meta,open(folder+'/meta'+str(frames[0])+'.json','w'))
print('Keyed',time.time()-start,flush=True)
for f in frames:
    path=P+'/'+folder+'/%04d.exr'%f
    if os.path.exists(path):continue
    sc.frame_set(f)
    sc.render.filepath=path
    ts=time.time()
    bpy.ops.render.render(write_still=True)
    print('WROTE',path,'sec',round(time.time()-ts,3),'total',round(time.time()-start,2),flush=True)

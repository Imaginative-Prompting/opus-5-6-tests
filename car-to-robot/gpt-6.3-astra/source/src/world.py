env=sc.world.node_tree
sky=node(env,'TexEnvironment')
sky.image=bpy.data.images.load(P+'/render/weather.exr')
sky.image.colorspace_settings.name='Non-Color'
setin(env,env.nodes['Background'],'Color',sky.outputs[0])
setin(env,env.nodes['Background'],'Strength',.64)
sc.world.cycles.sampling_method='MANUAL'
sc.world.cycles.sample_map_resolution=1024
def light(name,p,target,power,c,w,h=0,sun=False):
    d=bpy.data.lights.new(name,'SUN' if sun else 'AREA')
    d.energy=power
    d.color=c
    if sun:d.angle=rad(w)
    else:
        d.shape='RECTANGLE'
        d.size=w;d.size_y=h or w
    obj=bpy.data.objects.new(name,d)
    sc.collection.objects.link(obj)
    obj.location=p
    obj.rotation_euler=(V(target)-V(p)).to_track_quat('-Z','Y').to_euler()
    return obj
light('Sundown',(.69,.69,.19),(0,0,0),4.95,(1,.632,.34),3,sun=True)
rig=[]
rig.append(light('Ice',(-5,.25,5),(0,0,1.1),1180,(.51,.76,1),7,2.1))
rig.append(light('Top edge',(1,2,8.3),(0,0,1.6),1130,(1,.9,.8),6,2.4))
rig.append(light('Key',(3.6,-6,5),(0,0,1.62),735,(1,.903,.8),5,3.5))
def asphalt(m,c,mul):
    nt,b=shader(m,c,.19,.3,.14)
    vec=node(nt,'VectorMath',operation='SCALE')
    setin(nt,vec,0,node(nt,'TexCoord').outputs['Object'])
    setin(nt,vec,3,.078125)
    t=node(nt,'TexImage')
    t.image=bpy.data.images.get('tarmac.exr') or bpy.data.images.load(P+'/render/tarmac.exr')
    t.image.colorspace_settings.name='Non-Color'
    setin(nt,t,'Vector',vec.outputs[0])
    ch=node(nt,'SeparateColor')
    setin(nt,ch,0,t.outputs[0])
    def mult(v,w):
        op=node(nt,'Math',operation='MULTIPLY')
        setin(nt,op,0,v);setin(nt,op,1,w)
        return op.outputs[0]
    def mix(v,w,f):
        op=node(nt,'MixRGB')
        setin(nt,op,0,f);setin(nt,op,1,v);setin(nt,op,2,w)
        return op.outputs[0]
    col=node(nt,'VectorMath',operation='SCALE')
    setin(nt,col,0,c);setin(nt,col,3,ch.outputs[0])
    setin(nt,b,'Base Color',col.outputs[0])
    setin(nt,b,'Roughness',mult(ch.outputs[1],mul))
    setin(nt,b,'Coat Roughness',mult(ch.outputs[1],.41))
    bump=node(nt,'Bump')
    setin(nt,bump,'Height',ch.outputs[2]);setin(nt,bump,'Strength',.67);setin(nt,bump,'Distance',.0053)
    setin(nt,b,'Normal',bump.outputs[0])
    setin(nt,b,'Coat Normal',bump.outputs[0])
asphalt('asphalt',(.075,.086,.102),.58)
asphalt('mark',(.84,.785,.65),.72)
asphalt('lane',(1,.344,.038),.71)
group('runway')
def paint(x,y,w,l,m,z=.002):
    geo([(x+u*w,y+v*l,z) for u,v in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],[(0,1,2,3)],m)
paint(0,0,2400,2400,'asphalt',0)
for ss in [-1,1]:
    paint(ss*4.6,36,.133,254,'mark')
    paint(ss*4.93,36,.079,254,'lane')
    for yy in range(-42,121,8):
        paint(ss*2.87,yy,.105,3.75,'mark')
        for j in range(3):
            paint(ss*6.12,yy+j*.935,1.71,.331,'mark')
if os.path.exists('src/backlot.py'):
    source('backlot')

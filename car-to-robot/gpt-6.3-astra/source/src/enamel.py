# Wear patterns in object space. Draw the fine abrasion map across every
# surface plus larger, more widely spaced weathering in roughness.
def distress(m,amplitude,wet):
    nt=materials[m].node_tree
    bs=nt.nodes['Principled BSDF']
    coords=node(nt,'TexCoord').outputs['Object']
    def mapval(v,a,b,c,d):
        map=node(nt,'MapRange')
        for j,t in enumerate([v,a,b,c,d]):setin(nt,map,j,t)
        return map.outputs[0]
    def noiseTex(coord,sz,n):
        tex=node(nt,'TexNoise')
        for k,v in [('Vector',coord),('Scale',sz),('Detail',n),('Roughness',.65)]:setin(nt,tex,k,v)
        return tex.outputs[0]
    def op(a,b,m='MULTIPLY'):
        n=node(nt,'Math',operation=m);setin(nt,n,0,a);setin(nt,n,1,b)
        return n.outputs[0]
    def stretch(v):
        n=node(nt,'VectorMath',operation='MULTIPLY')
        setin(nt,n,0,coords)
        setin(nt,n,1,v)
        return n.outputs[0]
    def bumpmap(h,k):
        n=node(nt,'Bump')
        setin(nt,n,'Height',h)
        setin(nt,n,'Strength',.31)
        setin(nt,n,'Distance',k)
        return n.outputs[0]
    cloud=noiseTex(coords,8,6)
    dust=noiseTex(coords,246,3)
    scratches=noiseTex(stretch((.14,1.3,1.93)),109,2)
    scratches=mapval(scratches,.672,.73,0,1)
    chips=op(scratches,mapval(cloud,.505,.647,0,.97))
    weather=op(chips,mapval(dust,.71,.8,0,.83),'ADD')
    mix=node(nt,'MixRGB')
    setin(nt,mix,0,op(weather,amplitude))
    setin(nt,mix,1,tuple(bs.inputs['Base Color'].default_value))
    setin(nt,mix,2,(.392,.371,.346,1))
    setin(nt,bs,'Base Color',mix.outputs[0])
    rough=bs.inputs['Roughness'].default_value
    setin(nt,bs,'Roughness',op(mapval(cloud,.27,.77,rough*(.827 if m=='red' else .652),rough*(1.269 if m=='red' else 1.6)),op(.247,weather),'ADD'))
    normal=bumpmap(op(op(dust,.51),weather,'SUBTRACT'),.000185 if m=='red' else .00032)
    setin(nt,bs,'Normal',normal)
    if wet:
        setin(nt,bs,'Coat Roughness',op(mapval(cloud,.27,.74,.087,.153 if m=='red' else .196),op(.67,weather),'ADD'))
        setin(nt,bs,'Coat Normal',normal)
for m,amp,wet in [('red',.63,True),('black',.251,True),('steel',.613,True),('brushed',.8,False),('carbon',.24,False),('gun',.46,False)]:
    distress(m,amp,wet)

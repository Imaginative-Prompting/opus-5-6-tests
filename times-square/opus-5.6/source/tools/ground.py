"""Street surfaces from the survey layers -> gen/data/ground.json (local metres).
slab  = everything raised to kerb height (sidewalks, plazas, the blocks themselves)
plaza = the parts paved with the dark Times Square pavers; inner = property line (building side) holes"""
import json,os,sys
from shapely.geometry import Polygon,MultiPolygon,LineString,box
from shapely.ops import unary_union
from shapely.validation import make_valid
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
st=json.load(open(A+'/mapdata/streets.json')); fp=json.load(open(A+'/mapdata/footprints.json'))
def P(r):
    p=Polygon(r)
    return p if p.is_valid else make_valid(p).buffer(0)
polys=lambda g:[g] if g.geom_type=='Polygon' else [q for q in getattr(g,'geoms',[]) if q.geom_type=='Polygon']
side=[P(s['r'][0]) for s in st['sidewalk']]
dot=[P(s['r'][0]) for s in st['dot_plazas']]
slab=unary_union(side)
# the block outlines already contain the 2015+ plazas in the bow-tie; keep DOT plaza strips that sit on the roadbed separate (they are flush paint)
extra=[d.difference(slab) for d in dot]
area=box(-420,-560,420,420)
slab=slab.intersection(area)
# inside the bow-tie the finished plazas are one level surface up to the 7th Avenue kerb; the bike lane next to it stays on the road
core=unary_union([box(8.85,6.9,90,77.2),box(9.0,86.4,90,156.2),box(9.6,165.9,90,238.3),box(-60,-72.6,-8.75,-2.9),box(-60,-152,-3.4,-82.6)])
extra=[e for d in extra for e in polys(d)]
join=unary_union(extra).intersection(core)
# the survey lost the pavement around 3 Times Square: its block outline, corners rounded like the others
slab=slab.union(box(-47.2+4,166.0+4,-8.4-4,238.4-4).buffer(4))
slab=slab.union(join).buffer(.45,join_style=2).buffer(-.45,join_style=2).intersection(area)
plaza=unary_union(dot+[join]).buffer(.45,join_style=2).buffer(-.45,join_style=2).intersection(slab.buffer(.05))
flush=unary_union(extra).difference(core).buffer(-.15).buffer(.15)
b=unary_union([P(q[0]) for f in fp for q in f['r'] if any(-430<p[0]<430 and -570<p[1]<430 for p in q[0])])
med=[P(m['r'][0]) for m in st['median']]
def out(g,tol=.03,amin=.5):
    L=[]
    for p in polys(g):
        p=p.simplify(tol)
        if p.area<amin: continue
        f=lambda r:[[round(c[0],3),round(c[1],3)] for c in list(r.coords)[:-1]]
        L.append([f(p.exterior)]+[f(i) for i in p.interiors if Polygon(i).area>.3])
    return L
side_only=slab.difference(plaza).difference(b.buffer(.05))
plaza_only=plaza.difference(b.buffer(.05))
res={'slab':out(slab),'side':out(side_only),'plaza':out(plaza_only),'flush':out(flush,.05,4),'median':out(unary_union(med))}
os.makedirs(A+'/gen/data',exist_ok=True)
json.dump(res,open(A+'/gen/data/ground.json','w'),separators=(',',':'))
for k,v in res.items(): print(k,len(v),'polys',round(sum(Polygon(p[0],p[1:]).area for p in v)),'m2',sum(len(r) for p in v for r in p),'pts')

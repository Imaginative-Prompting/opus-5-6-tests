"""Turn the raw city layers into small local-metre files in mapdata/.
usage: extract.py RAW_DIR MULTIPATCH_GDB OUT_DIR   (RAW_DIR holds the .geojson downloads)"""
import json,sys,math,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo import sp,ll,FT
RAW,GDB,OUT=sys.argv[1:4]
R=lambda v:round(v,2)
def load(n):
    try: return json.load(open(f'{RAW}/{n}.geojson'))['features']
    except Exception as e: print('skip',n,e); return []
def polys(g):
    if not g: return []
    if g['type']=='Polygon': return [g['coordinates']]
    if g['type']=='MultiPolygon': return g['coordinates']
    return []
def lines(g):
    if not g: return []
    if g['type']=='LineString': return [g['coordinates']]
    if g['type']=='MultiLineString': return g['coordinates']
    return []
def ring(r): return [[R(a) for a in ll(c[0],c[1])] for c in r]
box=(-420,420,-560,420)   # x0,x1,z0,z1 of the detailed area
def near(pts,b=box): return any(b[0]<p[0]<b[1] and b[2]<p[1]<b[3] for p in pts)
out={}
for n in ('roadbed','sidewalk','median','public_plazas','dot_plazas','open_other','misc_struct'):
    L=[]
    for f in load(n):
        for p in polys(f['geometry']):
            rr=[ring(r) for r in p]
            if near(rr[0]): L.append({'c':f['properties'].get('sub_code') or f['properties'].get('descriptio') or '','r':rr})
    out[n]=L; print(n,len(L))
for n in ('curbs','pavement_edge','centerline'):
    L=[]
    for f in load(n):
        p=f['properties']
        for l in lines(f['geometry']):
            rr=ring(l)
            if near(rr): L.append({'n':p.get('stname_label') or p.get('sub_code') or '', 'w':p.get('streetwidth') or p.get('st_width'), 't':p.get('trafdir'),'r':rr})
    out[n]=L; print(n,len(L))
def pts(n,keep):
    L=[]
    for f in load(n):
        g=f['geometry']; p=f['properties']
        if g and g['type']=='Point': c=g['coordinates']
        elif p.get('longitude'): c=[float(p['longitude']),float(p['latitude'])]
        else: continue
        q=ll(*c[:2])
        if near([q]): L.append([R(q[0]),R(q[1])]+[p.get(k) for k in keep])
    out[n]=L; print(n,len(L))
pts('hydrants',[]); pts('bus_shelters',['on_street']); pts('linknyc',['planned_kiosk_type','location_address']); pts('bike_parking',['program'])
pts('newsstands',[]); pts('seating',['asset_subtype']); pts('litter',['baskettype']); pts('trees',['dbh','tpstructure','genusspecies']); pts('elev_points',['elevation','sub_code']); pts('lpi',['main_street','cross_stree'])
S=[]
for r in json.load(open(f'{RAW}/subway.json')):
    q=ll(float(r['entrance_longitude']),float(r['entrance_latitude']))
    if near([q]): S.append([R(q[0]),R(q[1]),r['entrance_type'],r['daytime_routes'],r['stop_name']])
out['subway']=S
json.dump(out,open(f'{OUT}/streets.json','w'),separators=(',',':'))
# buildings: footprints + attributes for a wide area
B=[]
for f in load('buildings'):
    p=f['properties']; pp=polys(f['geometry'])
    if not pp: continue
    B.append({'bin':p.get('bin'),'bbl':p.get('base_bbl'),'h':R(float(p.get('height_roof') or 0)*FT),'g':R(float(p.get('ground_elevation') or 0)*FT),'y':p.get('construction_year'),'n':p.get('name'),'r':[[ring(r) for r in q] for q in pp]})
json.dump(B,open(f'{OUT}/footprints.json','w'),separators=(',',':')); print('footprints',len(B))
# massing (multipatch triangles) for the same area
from osgeo import ogr
ds=ogr.Open(GDB); l=ds.GetLayer(0); 
c=[sp for sp in ()]
l.SetSpatialFilterRect(986200,212700,990300,219300)
M={}
for f in l:
    b=f.GetField('BIN'); g=f.geometry(); T=[]
    def walk(g):
        if g.GetGeometryCount()==0:
            P=[g.GetPoint(i) for i in range(g.GetPointCount())]
            if len(P)>=3: T.append([[*map(R,sp(p[0],p[1])),R(p[2]*FT)] for p in P])
        else:
            for i in range(g.GetGeometryCount()): walk(g.GetGeometryRef(i))
    walk(g); M.setdefault(b,[]).extend(T)
json.dump(M,open(f'{RAW}/massing.json','w'),separators=(',',':')); print('massing',len(M),sum(map(len,M.values())))

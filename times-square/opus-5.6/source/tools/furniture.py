"""Positions of real street objects and ground-floor businesses (NYC Open Data + OpenStreetMap) -> mapdata/objects.json
usage: furniture.py <folder with the downloaded geojson/osm files>"""
import sys,os,json,glob
import xml.etree.ElementTree as ET
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo import ll
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); D=sys.argv[1]
ok=lambda x,z:abs(x)<330 and -440<z<440
def pts(f):
    out=[]
    try: j=json.load(open(f'{D}/{f}.geojson'))
    except Exception as e: print(f,e); return out
    for q in j.get('features',[]):
        g=q.get('geometry') or {}; c=g.get('coordinates')
        if not c: continue
        while isinstance(c[0],list):
            if isinstance(c[0][0],list): c=c[0]
            else: c=[sum(p[0] for p in c)/len(c),sum(p[1] for p in c)/len(c)]
        x,z=ll(c[0],c[1])
        if ok(x,z): out.append((round(x,1),round(z,1),q.get('properties') or {}))
    return out
R={}
for k in ['hydrants','linknyc','litter','newsstands','bus_shelters','bike_parking','trees','seating']:
    p=pts(k); R[k]=[[x,z] for x,z,_ in p]; print(k,len(p),(list(p[0][2].items())[:6] if p else ''))
S=[];N={};seen=set()
for f in sorted(glob.glob(D+'/osmxml/*.osm')):
    t=ET.parse(f).getroot()
    for n in t.iter('node'): N[n.get('id')]=(float(n.get('lon')),float(n.get('lat')))
for f in sorted(glob.glob(D+'/osmxml/*.osm')):
    t=ET.parse(f).getroot()
    for e in list(t.iter('node'))+list(t.iter('way')):
        T={g.get('k'):g.get('v') for g in e.findall('tag')}
        if not T or e.get('id') in seen: continue
        if e.tag=='node': c=(float(e.get('lon')),float(e.get('lat')))
        else:
            L=[N[r.get('ref')] for r in e.findall('nd') if r.get('ref') in N]
            if not L: continue
            c=(sum(p[0] for p in L)/len(L),sum(p[1] for p in L)/len(L))
        x,z=ll(*c)
        if not ok(x,z): continue
        kind=None
        for k in ('shop','amenity','tourism','leisure','office','railway','highway','barrier','historic','man_made'):
            if k in T: kind=k+':'+T[k]; break
        if not kind or kind.startswith(('highway:foot','highway:serv','highway:resi','highway:sec','highway:pri','highway:cyc','barrier:kerb','highway:cross')): continue
        seen.add(e.get('id')); S.append([round(x,1),round(z,1),kind,T.get('name',''),T.get('addr:housenumber',''),T.get('addr:street','')])
R['pois']=sorted(S,key=lambda s:(s[2],s[1])); json.dump(R,open(A+'/mapdata/objects.json','w'),separators=(',',':'))
from collections import Counter
print(len(S),Counter(s[2] for s in S).most_common(60))

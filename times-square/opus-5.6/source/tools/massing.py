"""City massing (multipatch faces) -> compact gen/data/massing.json, with ground flattened to y=0.
usage: massing.py massing.json"""
import json,sys,os,numpy as np
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
M=json.load(open(sys.argv[1])); fp={f['bin']:f for f in json.load(open(A+'/mapdata/footprints.json'))}
st=json.load(open(A+'/mapdata/streets.json'))
G=np.array([[p[0],p[1],float(p[2])*.3048] for p in st['elev_points'] if p[3]=='300000'])
def ground(x,z):
    d=np.hypot(G[:,0]-x,G[:,1]-z); i=np.argsort(d)[:6]; w=1/(d[i]+3); return float((G[i,2]*w).sum()/w.sum())
out={}; n=0
for b,T in M.items():
    P=np.array([p for t in T for p in t]); 
    if len(P)<6: continue
    c=P[:,:2].mean(0); 
    if not(-1150<c[0]<950 and -1180<c[1]<1100): continue
    f=fp.get(b); lo=float(np.percentile(P[:,2],2)); g=ground(*c) if abs(c[0])<420 and -560<c[1]<420 else P[:,2].min()
    base=min(P[:,2].min(),g) if P[:,2].min()>g-6 else g
    faces=[]
    for t in T:
        a=np.array(t); 
        if np.allclose(a[0],a[-1]): a=a[:-1]
        if len(a)<3: continue
        y=a[:,2]-g; y=np.where(y<1.2,0,y)     # anything that starts near the pavement starts at it
        q=np.stack([a[:,0],y,a[:,1]],1)
        if q[:,1].max()<=0.01: continue        # floor faces
        faces.append([round(float(v),2) for v in q.ravel()]); n+=len(a)
    if faces: out[b]={'h':round(float(P[:,2].max()-g),1),'y':int(f['y']) if f and f.get('y') else 0,'c':[round(float(v),1) for v in c],'f':faces}
json.dump(out,open(A+'/gen/data/massing.json','w'),separators=(',',':'))
print(len(out),'buildings',sum(len(v['f']) for v in out.values()),'faces',n,'pts',os.path.getsize(A+'/gen/data/massing.json')//1024,'KB')

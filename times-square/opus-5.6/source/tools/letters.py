"""Outlines of sign lettering from the fonts on this computer -> gen/data/letters.json
Each entry: key -> {w: width, p: [[outer, hole, ...], ...]} with cap height 1, baseline 0, x from 0. Needs fonttools and shapely."""
import json,os,sys
from fontTools.ttLib import TTFont,TTCollection
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely.affinity import affine_transform
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); S='/System/Library/Fonts/Supplemental/'; Y='/System/Library/Fonts/'
F={'hel':(Y+'HelveticaNeue.ttc','Bold'),'helm':(Y+'HelveticaNeue.ttc','Medium'),'helc':(Y+'HelveticaNeue.ttc','Condensed Bold'),'helb':(Y+'HelveticaNeue.ttc','Condensed Black'),'helt':(Y+'HelveticaNeue.ttc','Light'),
 'fut':(S+'Futura.ttc','Bold'),'futm':(S+'Futura.ttc','Medium'),'futc':(S+'Futura.ttc','Condensed ExtraBold'),'futk':(S+'Futura.ttc','Condensed Medium'),'din':(S+'DIN Condensed Bold.ttf',0),'dina':(S+'DIN Alternate Bold.ttf',0),'imp':(S+'Impact.ttf',0),'ablk':(S+'Arial Black.ttf',0),
 'gill':(S+'GillSans.ttc','Bold'),'gillr':(S+'GillSans.ttc','Regular'),'ave':(Y+'Avenir Next.ttc','Heavy'),'avem':(Y+'Avenir Next.ttc','Medium'),'avec':(Y+'Avenir Next Condensed.ttc','Heavy'),'bod':(S+'Bodoni 72.ttc','Bold'),'bodi':(S+'Bodoni 72.ttc','Book Italic'),'did':(S+'Didot.ttc','Bold'),'didr':(S+'Didot.ttc','Regular'),
 'cop':(S+'Copperplate.ttc','Bold'),'rock':(S+'Rockwell.ttc','Bold'),'snell':(S+'SnellRoundhand.ttc','Black'),'brush':(S+'Brush Script.ttf',0),'paint':(S+'SignPainter.ttc',0),'phos':(S+'Phosphate.ttc','Solid'),'slab':(S+'SuperClarendon.ttc','Black'),'amer':(S+'AmericanTypewriter.ttc','Bold'),'opt':(Y+'Optima.ttc','Regular'),'mark':(Y+'MarkerFelt.ttc','Wide'),'round':(S+'Arial Rounded Bold.ttf',0),
 'tim':(S+'Times New Roman Bold.ttf',0),'bask':(S+'Baskerville.ttc','Bold'),'bigc':(S+'BigCaslon.ttf',0),'chan':(S+'Apple Chancery.ttf',0),'ari':(S+'Arial Bold.ttf',0),'arin':(S+'Arial Narrow Bold.ttf',0),'ser':(S+'Seravek.ttc','Bold')}
_c={}
def font(k):
    if k in _c: return _c[k]
    p,n=F[k]
    if p.endswith('.ttc'):
        T=TTCollection(p).fonts; f=None
        for t in T:
            nm=[str(x) for x in t['name'].names if x.nameID in (2,17)]
            if isinstance(n,int): f=T[n]; break
            if n in nm: f=t; break
        if f is None: print('no face',k,n,[[str(x) for x in t['name'].names if x.nameID in (2,17)][:2] for t in T]); f=T[0]
    else: f=TTFont(p)
    _c[k]=(f,f.getGlyphSet(),f.getBestCmap()); return _c[k]
def flat(rec,tol):
    C=[];cur=[];p=(0,0)
    def q(a,b,c):
        d=abs(a[0]-2*b[0]+c[0])+abs(a[1]-2*b[1]+c[1]); n=max(1,int((d/(8*tol))**.5*1.6)+1)
        for i in range(1,n+1): t=i/n; u=1-t; cur.append((u*u*a[0]+2*u*t*b[0]+t*t*c[0],u*u*a[1]+2*u*t*b[1]+t*t*c[1]))
    def k(a,b,c,e):
        d=max(abs(a[0]-2*b[0]+c[0])+abs(a[1]-2*b[1]+c[1]),abs(b[0]-2*c[0]+e[0])+abs(b[1]-2*c[1]+e[1])); n=max(1,int((d*.75/tol)**.5)+1)
        for i in range(1,n+1): t=i/n; u=1-t; cur.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0],u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    for op,a in rec:
        if op=='moveTo': cur=[a[0]];p=a[0]
        elif op=='lineTo': cur.append(a[0]);p=a[0]
        elif op=='qCurveTo':
            pts=list(a)
            if pts[-1] is None: pts=pts[:-1]; e=((pts[-1][0]+pts[0][0])/2,(pts[-1][1]+pts[0][1])/2); cur=[e]; p=e; pts.append(e)
            for i in range(len(pts)-1):
                e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2); q(p,pts[i],e); p=e
        elif op=='curveTo': k(p,a[0],a[1],a[2]);p=a[2]
        elif op in('closePath','endPath'):
            if len(cur)>2: C.append(cur)
            cur=[]
    return C
def shape(fk,text,tol=.012,tr=0,skew=0,sx=1):
    f,gs,cm=font(fk); cap=getattr(f['OS/2'],'sCapHeight',0) or f['head'].unitsPerEm*.7
    r=DecomposingRecordingPen(gs); gs[cm[ord('H')]].draw(r); ys=[p[1] for op,a in r.value for p in a if p]; cap=max(ys) if ys else cap
    x=0; out=[]
    for ch in text:
        g=cm.get(ord(ch))
        if g is None: print('missing',repr(ch),fk); continue
        r=DecomposingRecordingPen(gs); gs[g].draw(r); C=flat(r.value,tol*cap)
        A=None
        for c in C:
            q=Polygon(c); q=q if q.is_valid else q.buffer(0)
            if q.is_empty: continue
            A=q if A is None else A.symmetric_difference(q)
        if A is not None: out.append(affine_transform(A,[sx/cap,skew/cap,0,1/cap,x,0]))
        x+=gs[g].width*sx/cap+tr
    U=unary_union(out).simplify(tol*.35); P=[U] if U.geom_type=='Polygon' else list(U.geoms); rd=lambda c:[[round(a,3),round(b,3)] for a,b in list(c.coords)[:-1]]
    b=U.bounds; P=[[[[round(a-b[0],3),q2] for a,q2 in rd(c)] for c in [q.exterior,*q.interiors]] for q in P if q.area>1e-4]
    return {'w':round(b[2]-b[0],3),'p':P}
T=json.load(open(A+'/gen/letters.list.json')); R={}
for k,v in T.items(): R[k]=shape(v[0],v[1],**(v[2] if len(v)>2 else {}))
json.dump(R,open(A+'/gen/data/letters.json','w'),separators=(',',':')); print(len(R),'texts',sum(len(c) for r in R.values() for p in r['p'] for c in p),'points',os.path.getsize(A+'/gen/data/letters.json')//1024,'kB')

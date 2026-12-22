"""Split-flap arrivals board. Every cell is a pair of half flaps; a turning flap can be shown mid-fall."""
import bpy, numpy as np, math, bl
from bl import mesh,principled,mat,NT
CH=" ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:-."
ROWS=[("NK 208","OSLO","05:10","LANDED"),("NK 731","LISBON","05:25","LANDED"),("NK 417","REYKJAVIK","05:40","DELAYED"),("NK 096","MONTREAL","06:20",""),("NK 554","DUBLIN","06:35",""),("NK 318","TROMSO","07:05","")]
COLS=[(0,6),(7,9),(17,5),(23,8)]; NC=31
class Board:
    def __init__(s,hall,rows=None,x0=3.95,z1=4.72,y=None):
        import hall as H
        s.rows=rows or ROWS; s.y=(y if y is not None else H.Y1-0.22); s.x0=x0; s.z1=z1; s.cw=0.128; s.ch=0.205; s.gx=0.012; s.gz=0.055; n=len(s.rows); W=NC*(s.cw+s.gx)+0.30; Hh=n*(s.ch+s.gz)+0.58; M=hall.M; s.W,s.Hh=W,Hh
        H.boxes('bframe',[(x0+W/2-0.15,s.y+0.10,z1-Hh/2+0.38,W+0.10,0.20,Hh+0.10)],M['black'],0.02); s.card=principled('card',(0.022,0.022,0.024),0.55); s.ink=principled('ink',(0.88,0.86,0.78),0.6,**{'Emission Color':(0.88,0.86,0.78,1),'Emission Strength':0.35}); s.amber=principled('amber',(0.95,0.62,0.10),0.6,**{'Emission Color':(0.95,0.60,0.08,1),'Emission Strength':0.8})
        for c,(k,w),al in zip(("FLIGHT","FROM","TIME","STATUS"),COLS,'LLLL'): H.text(c,(x0+k*(s.cw+s.gx)+0.0,s.y-0.012,z1+0.16),0.115,M['yellow'],align='LEFT')
        s.make()
    def cells(s):
        for r,row in enumerate(s.rows):
            for (k,w),txt in zip(COLS,row):
                for i in range(w): yield r,k+i,(txt.ljust(w)[i])
    def pos(s,r,c): return s.x0+c*(s.cw+s.gx)+s.cw/2,s.z1-r*(s.ch+s.gz)-s.ch/2
    def make(s,state=None):
        """state: {(r,c):(char_now,char_next,u)} flaps in motion, u 0..1"""
        import hall as H
        for o in [o for o in bpy.data.objects if o.name.startswith('flap')]: bpy.data.objects.remove(o,do_unlink=True)
        up=[];ax=[]; state=state or {}; g={}; y=s.y; a=s.cw/2; h=s.ch/2; gp=0.0022
        def glyph(ch,x,z,half,ang,mat_):
            if ch==' ': return
            g.setdefault((ch,half,mat_),[]).append((x,z,ang))
        for r,c,ch in s.cells():
            x,z=s.pos(r,c); st=state.get((r,c)); col='amber' if c>=23 else 'ink'
            if st is None: up+= [(x,y,z+h/2+gp/2,s.cw,0.004,h-gp),(x,y,z-h/2-gp/2,s.cw,0.004,h-gp)]; glyph(ch,x,z,'f',0,col)
            else:
                c0,c1,u=st; up+= [(x,y+0.004,z+h/2+gp/2,s.cw,0.004,h-gp),(x,y+0.004,z-h/2-gp/2,s.cw,0.004,h-gp)]; glyph(c1,x,z,'t',0,col); glyph(c0,x,z,'b',0,col); th=math.pi*(u*u*0.6+u*0.4); ax.append((x,z,th)); glyph(c0 if th<math.pi/2 else c1,x,z,'t' if th<math.pi/2 else 'B',th,col)
            up+= [(x-s.cw/2-0.003,y+0.001,z,0.004,0.010,0.018),(x+s.cw/2+0.003,y+0.001,z,0.004,0.010,0.018)]
        H.boxes('flapcards',up,s.card,0.0)
        if ax:
            V=[];F=[]
            for x,z,th in ax:
                o=len(V); dz,dy=math.cos(th),-math.sin(th)
                for t in (0.002,h):
                    for q in (-a,a): V.append((x+q,y-0.003+dy*t,z+dz*t))
                F.append((o,o+1,o+3,o+2))
            m=mesh('flapmove',np.array(V),np.array(F),s.card,smooth=False); m.modifiers.new('s','SOLIDIFY').thickness=0.0015
        # glyphs: text meshes built once per character and cut at the hinge
        for (ch,half,mt),L in g.items():
            V0,F0=s.glyphmesh(ch,half); V=[];F=[]
            for x,z,th in L:
                P=V0.copy(); 
                if th: k=np.where(np.abs(P[:,2])>-1,1,1); zz=P[:,2]*(1 if half=='t' else -1); Q=np.c_[P[:,0]+x,y-0.0045-math.sin(th)*np.abs(zz)-0.001,z+math.cos(th)*np.abs(zz)] 
                else: Q=np.c_[P[:,0]+x,np.full(len(P),y-0.0030),P[:,2]+z]
                F+= [tuple(i+len(V) for i in f) for f in F0]; V+= [tuple(q) for q in Q]
            me=bpy.data.meshes.new('flapg'); me.from_pydata(V,[],F); me.materials.append(s.amber if mt=='amber' else s.ink); bl.link(bpy.data.objects.new('flapg',me))
    _c={}
    def glyphmesh(s,ch,half):
        """flat triangles of a character, centred on the cell; half f = whole, t = upper, b/B = lower"""
        import hall as H
        if (ch,half) in s._c: return s._c[(ch,half)]
        c=bpy.data.curves.new('g','FONT'); c.body=ch; c.size=s.ch*1.02; c.align_x='CENTER'; c.align_y='BOTTOM_BASELINE'; c.font=bpy.data.fonts.load(H.FONT,check_existing=True); c.resolution_u=5; o=bl.link(bpy.data.objects.new('g',c)); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V=np.array([v.co[:] for v in me.vertices]).reshape(-1,3); F=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o,do_unlink=True)
        V=np.c_[V[:,0],np.zeros(len(V)),V[:,1]-0.355*s.ch]
        if half!='f':
            sg=1 if half=='t' else -1; NV=[];NF=[]
            for f in F:
                P=[V[i] for i in f]; Q=[]
                for p,q in zip(P,P[1:]+P[:1]):
                    a,b=p[2]*sg-0.0012,q[2]*sg-0.0012
                    if a>=0: Q.append(p)
                    if a*b<0: Q.append(p+(q-p)*(a/(a-b)))
                if len(Q)>=3: NF.append(tuple(range(len(NV),len(NV)+len(Q)))); NV+=Q
            V=np.array(NV).reshape(-1,3); F=NF
        s._c[(ch,half)]=(V,F); return V,F

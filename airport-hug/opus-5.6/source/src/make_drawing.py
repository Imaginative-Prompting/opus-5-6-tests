"""The child's crayon drawing, stroke by stroke. A3 landscape. -> work/drawing.png (colour), work/drawing_h.png (paper relief)"""
import numpy as np, math, cv2, time
t0=time.time(); W,H=3360,2376; r=np.random.default_rng(12)
def noise(w,h,s,seed,o=4):
    q=np.random.default_rng(seed); a=np.zeros((h,w),np.float32); amp=1;tot=0
    for k in range(o): n=q.random((max(2,int(h/s)+2),max(2,int(w/s)+2)),dtype=np.float32); a+=amp*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); tot+=amp; amp*=.55; s=max(1.0,s/2)
    a/=tot; return (a-a.min())/(a.max()-a.min())
grain=noise(W,H,7,1,3)*.65+noise(W,H,2.6,2,2)*.35; grain=(np.argsort(np.argsort(grain[::4,::4].ravel())).reshape(grain[::4,::4].shape)/grain[::4,::4].size).astype(np.float32) if False else (grain-np.quantile(grain,.02))/(np.quantile(grain,.98)-np.quantile(grain,.02))
paper=np.ones((H,W,3),np.float32)*np.array([.925,.880,.785],np.float32); age=noise(W,H,900,3,5); paper*=(1-.10*age[...,None]*np.array([.6,1.0,1.7],np.float32)); paper*=1-.035*(grain[...,None]-.5)
img=paper.copy(); wax=np.zeros((H,W),np.float32)
def spline(P,step=5.0):
    P=np.asarray(P,float)
    if len(P)==2: n=max(2,int(np.hypot(*(P[1]-P[0]))/step)); return P[0]+(P[1]-P[0])*np.linspace(0,1,n)[:,None]
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]; n=max(2,int(np.hypot(*(c-b))/step)); t=np.linspace(0,1,n,endpoint=i==len(Q)-3)[:,None]; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.vstack(out)
def crayon(P,col,w=17,press=.75,jit=3.0,curve=True):
    """one wax stroke: speckled by the paper's tooth, uneven along its length"""
    global img,wax
    L=spline(P) if curve else np.vstack([spline(P[i:i+2]) for i in range(len(P)-1)]); n=len(L); ph=r.random(4)*6.28; s=np.arange(n)*5.0
    L=L+np.stack([jit*np.sin(s/61+ph[0])+jit*.5*np.sin(s/19+ph[1]),jit*np.sin(s/53+ph[2])+jit*.5*np.sin(s/23+ph[3])],1); x0,y0=np.maximum(L.min(0)-w*2,0).astype(int); x1,y1=np.minimum(L.max(0)+w*2,[W-1,H-1]).astype(int)
    if x1<=x0+2 or y1<=y0+2: return
    m=np.zeros((y1-y0,x1-x0),np.float32); pr=press*(1+.16*np.sin(s/90+ph[1])+.10*np.sin(s/31+ph[2])); wd=w*(1+.10*np.sin(s/70+ph[3]))
    for i in range(0,n-1,2): cv2.line(m,tuple(int(v*8) for v in L[i]-[x0,y0]),tuple(int(v*8) for v in L[min(i+2,n-1)]-[x0,y0]),float(pr[i]),max(1,int(wd[i])),cv2.LINE_AA,3)
    m=cv2.GaussianBlur(m,(0,0),w*.16); g=grain[y0:y1,x0:x1]; cov=np.clip((m-(1-g)*.78)/.16,0,1)*np.clip(m*1.8,0,1); k=(cov*(.80+.18*g))[...,None]; c=np.array(col,np.float32); base=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=base*(1-k)+(c*(.86+.14*base/.9))*k; wax[y0:y1,x0:x1]=np.maximum(wax[y0:y1,x0:x1],cov)
def scribble(poly,col,gap=15,ang=35,w=16,press=.62,jit=4):
    """child's hatching inside a polygon: back and forth, missing the edges a little"""
    P=np.asarray(poly,float); a=math.radians(ang); R=np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]); Q=P@R.T; y=Q[:,1].min()+gap*.6; side=0; run=[]
    while y<Q[:,1].max():
        xs=[]
        for p,q in zip(Q,np.roll(Q,-1,0)):
            if (p[1]-y)*(q[1]-y)<0: xs.append(p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1]))
        xs.sort()
        if len(xs)>=2: a_,b_=xs[0]+r.normal(0,6)-4,xs[-1]+r.normal(0,6)+4; run+= [(a_,y),(b_,y+gap*.4)] if side==0 else [(b_,y),(a_,y+gap*.4)]; side^=1
        y+=gap*r.uniform(.8,1.2)
        if len(run)>=10: crayon(np.array(run)@R,col,w,press,jit,False); run=run[-1:]
    if len(run)>1: crayon(np.array(run)@R,col,w,press,jit,False)
def ell(cx,cy,a,b,n=26,rot=0,t0=0,t1=2*math.pi*1.04):
    t=np.linspace(t0,t1,n)+rot; return np.stack([cx+a*np.cos(t),cy+b*np.sin(t)],1)
C=dict(red=(.80,.13,.11),org=(.93,.45,.08),yel=(.97,.75,.07),grn=(.20,.52,.20),blu=(.09,.23,.60),sky=(.36,.62,.86),pur=(.45,.20,.55),brn=(.36,.19,.09),blk=(.09,.08,.09),pnk=(.93,.50,.55),skin=(.95,.68,.52),gry=(.52,.54,.57))
# sky scribbles, sun, clouds
for x0,y0,ww in ((1080,250,520),(1980,900,330),(520,900,260),(2750,1000,330),(1500,190,560)): scribble([(x0,y0),(x0+ww,y0-18),(x0+ww+30,y0+100),(x0-10,y0+110)],C['sky'],26,4,15,.40)
S=(300,330); scribble(ell(*S,150,146),C['yel'],15,30,20,.80); crayon(ell(*S,158,152),C['org'],17,.74)
for k in range(11): a=k*2*math.pi/11+.2; crayon([(S[0]+205*math.cos(a),S[1]+205*math.sin(a)),(S[0]+(300+30*(k%2))*math.cos(a),S[1]+(300+30*(k%2))*math.sin(a))],C['yel'] if k%2 else C['org'],20,.80)
# aeroplane
A=np.array([(1720,560),(1770,455),(1900,415),(2330,400),(2580,365),(2660,300),(2720,300),(2705,420),(2640,500),(2400,560),(2050,600),(1840,610),(1720,560)],float); scribble(A,C['gry'],19,8,16,.42); crayon(A,C['blk'],15,.82); crayon([(2090,540),(2000,760),(2110,775),(2330,545)],C['blk'],15,.82); scribble([(2090,545),(2010,750),(2105,765),(2310,548)],C['red'],17,60,16,.60); crayon([(2600,330),(2500,250),(2570,245),(2690,310)],C['blk'],14,.8)
for k in range(8): crayon(ell(1880+k*88,487-k*6,20,23,12),C['blu'],11,.80)
crayon([(1755,490),(1830,478),(1835,520),(1745,527)],C['sky'],13,.8)
for k in range(3): crayon([(2790+k*20,360+k*50),(2990+k*36,330+k*56),(3180,350+k*60)],C['gry'],12,.55,9)
# hearts
def heart(x,y,s,col,f=True):
    t=np.linspace(0,2*math.pi,34); P=np.stack([x+s*16*np.sin(t)**3/16,y-s*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/16],1)
    if f: scribble(P,col,14,40,16,.70)
    crayon(P,col,13,.85)
heart(1690,770,72,C['red']); heart(1370,900,38,C['pnk']); heart(2030,1010,42,C['pnk']); heart(1530,650,30,C['red'])
# ground and flowers
crayon([(120,1850),(700,1835),(1400,1852),(2200,1838),(3230,1850)],C['grn'],24,.85,7)
for x in range(140,3230,58): crayon([(x,1848),(x+r.uniform(-14,18),1848-r.uniform(36,82))],C['grn'],14,.75)
for x,c in ((420,'pur'),(620,'red'),(2560,'org'),(2790,'pur'),(3010,'red')):
    crayon([(x,1845),(x+6,1700)],C['grn'],13,.8)
    for k in range(5): a=k*1.257; crayon(ell(x+6+42*math.cos(a),1660+42*math.sin(a),24,24,10),C[c],14,.85)
    crayon(ell(x+6,1660,13,13,8),C['yel'],18,.9)
# papa: tall, blue coat, moustache; bends to a small girl in yellow, arms round each other
hx,hy=1560,870
crayon([(1470,1640),(1462,1822),(1405,1828)],C['blk'],22,.85); crayon([(1590,1640),(1600,1822),(1655,1830)],C['blk'],22,.85)
coat=[(1465,1010),(1425,1200),(1385,1655),(1690,1668),(1668,1300),(1650,1020)]; scribble(coat,C['blu'],14,78,21,.86); crayon(coat+[coat[0]],C['blu'],19,.95,4,False); crayon([(1555,1030),(1545,1655)],C['blk'],10,.65)
for y in (1130,1270,1410,1550): crayon(ell(1577,y,10,10,8),C['blk'],10,.9)
scribble(ell(hx,hy,118,128),C['skin'],15,20,18,.62); crayon(ell(hx,hy,122,132),C['brn'],14,.85)
for k in range(13): a=math.radians(198+k*11.5); crayon([(hx+118*math.cos(a),hy+126*math.sin(a)),(hx+160*math.cos(a+.10),hy+172*math.sin(a+.10))],C['brn'],17,.85)
crayon(ell(hx-6,hy-18,10,13,9),C['blk'],13,.95); crayon(ell(hx+58,hy-16,10,13,9),C['blk'],13,.95); crayon([(hx+26,hy-6),(hx+40,hy+22),(hx+22,hy+27)],C['brn'],10,.8)
crayon([(hx-46,hy+64),(hx-14,hy+42),(hx+24,hy+50),(hx+62,hy+42),(hx+96,hy+62)],C['brn'],24,.95); crayon([(hx-12,hy+82),(hx+26,hy+98),(hx+62,hy+80)],C['red'],12,.9)
# girl
gx,gy=1885,1175
crayon([(1868,1640),(1862,1820),(1910,1830)],C['blk'],18,.85); crayon([(1935,1640),(1945,1818),(1995,1826)],C['blk'],18,.85)
gc=[(1830,1310),(1775,1640),(2030,1650),(1958,1312)]; scribble(gc,C['yel'],13,80,21,.92); crayon(gc+[gc[0]],C['org'],15,.88,4,False)
for y in (1390,1480,1570): crayon(ell(1893,y,9,9,8),C['org'],10,.95)
scribble(ell(gx,gy,100,106),C['skin'],15,15,17,.62); crayon(ell(gx,gy,104,110),C['brn'],13,.85); scribble([(gx-100,gy-46),(gx-62,gy-106),(gx,gy-124),(gx+66,gy-104),(gx+104,gy-38),(gx+40,gy-66),(gx-40,gy-62)],C['brn'],11,10,17,.86)
crayon([(gx+92,gy-66),(gx+190,gy-92),(gx+232,gy-10),(gx+206,gy+92)],C['brn'],36,.92,6); crayon([(gx+92,gy-56),(gx+176,gy-54),(gx+196,gy+60)],C['brn'],26,.9,5); crayon(ell(gx+104,gy-64,17,19,9),C['red'],17,.95)
crayon(ell(gx-42,gy-6,9,12,9),C['blk'],12,.95); crayon(ell(gx+16,gy-6,9,12,9),C['blk'],12,.95); crayon([(gx-58,gy+36),(gx-16,gy+68),(gx+32,gy+34)],C['red'],13,.95); scribble(ell(gx-66,gy+26,17,13),C['pnk'],10,20,12,.7); scribble(ell(gx+46,gy+26,17,13),C['pnk'],10,20,12,.7)
# the arms, last, so they lie on top
crayon([(1650,1050),(1760,1190),(1880,1345),(1990,1390)],C['blu'],52,.92,4); crayon([(1470,1060),(1590,1230),(1740,1390),(1900,1450)],C['blu'],50,.92,4); scribble(ell(2016,1398,28,25),C['skin'],10,20,16,.85); scribble(ell(1928,1462,27,24),C['skin'],10,20,16,.85)
crayon([(1835,1345),(1720,1330),(1600,1310)],C['yel'],44,.95,4); scribble(ell(1570,1305,26,24),C['skin'],10,20,16,.85); crayon([(1838,1322),(1720,1306),(1604,1288)],C['org'],9,.75)
# ---- lettering: strokes of a six-year-old's capitals on a unit box (x right, y down)
G=dict(W=[[(0,0),(.22,1),(.48,.35),(.74,1),(1,0)]],E=[[(.85,0),(0,.02),(.02,1),(.9,.98)],[(.02,.5),(.7,.48)]],L=[[(.05,0),(.02,1),(.85,.98)]],C=[[(.92,.18),(.5,-.02),(.05,.35),(.08,.75),(.5,1.02),(.95,.82)]],O=[[(.5,0),(.02,.35),(.12,.85),(.55,1.02),(.98,.62),(.85,.12),(.45,0)]],M=[[(0,1),(.06,0),(.5,.62),(.93,0),(1,1)]],H=[[(.03,0),(0,1)],[(.95,0),(.92,1)],[(.02,.5),(.93,.48)]],P=[[(.08,1),(.05,0)],[(.04,.02),(.75,.05),(.86,.32),(.6,.55),(.07,.55)]],A=[[(0,1),(.46,0),(.95,1)],[(.17,.64),(.78,.62)]],N=[[(.02,1),(.05,0),(.88,1),(.92,0)]],R=[[(.08,1),(.05,0)],[(.04,.02),(.75,.05),(.84,.3),(.55,.52),(.07,.53)],[(.42,.53),(.95,1)]])
def word(s,x,y,w,h,cols,wd,press=.92,gap=.28,jit=5,wob=.05):
    for i,ch in enumerate(s):
        if ch!=' ':
            dy=r.normal(0,h*wob); k=1+r.normal(0,.05); a=r.normal(0,.035)
            for st in G[ch]:
                P=np.array(st)*[w*k,h*k]; P=np.stack([P[:,0]*math.cos(a)-P[:,1]*math.sin(a),P[:,0]*math.sin(a)+P[:,1]*math.cos(a)],1)+[x,y+dy]
                for _ in range(2): crayon(P,C[cols[i%len(cols)]],wd,press,jit,ch in 'COP')
            x+=w*(1+gap)*k
        else: x+=w*.75
word('WELCOME HOME',560,1905 if 0 else 1912,150,150,['red','org','grn','blu','pur','pnk','sky'],24)
word('PAPA',1000,2110,215,205,['red'],34,.98)
# ---- years later: a marker. PAPA is struck out, NORA written beside it in a grown man's hand
def marker(P,w=24,col=(.045,.045,.06),a=.93):
    global img
    L=spline(P,4.0); L=L+np.stack([1.6*np.sin(np.arange(len(L))/17.0),1.3*np.cos(np.arange(len(L))/21.0)],1); m=np.zeros((H,W),np.float32); 
    for i in range(len(L)-1): cv2.line(m,tuple(int(v*8) for v in L[i]),tuple(int(v*8) for v in L[i+1]),1.0,int(w*(1+.08*math.sin(i/14))),cv2.LINE_AA,3)
    m=cv2.GaussianBlur(m,(0,0),2.0)*(.93+.07*grain); img[:]=img*(1-m[...,None]*a)+np.array(col,np.float32)*m[...,None]*a
marker([(960,2228),(1200,2202),(1500,2216),(1800,2190),(2105,2204)],25); marker([(2090,2236),(1700,2240),(1350,2250),(985,2262)],22)
def mword(s,x,y,w,h,wd):
    for i,ch in enumerate(s):
        for st in G[ch]: P=np.array(st)*[w,h]; P[:,0]+=-.12*(P[:,1]-h); marker(P+[x,y+r.normal(0,4)],wd) if ch in 'OR' and len(st)>3 else [marker((P+[x,y])[j:j+2],wd) for j in range(len(P)-1)]
        x+=w*1.32
mword('NORA',2215,2092,178,212,27)
# ---- folds, wear, stains, soft edges
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); hgt=np.zeros((H,W),np.float32)
for c,ax_ in ((W*.5+4,0),(H*.5-3,1)):
    d=(xx if ax_==0 else yy)-c-5*np.sin((yy if ax_==0 else xx)/310.0); wear=np.clip(1-np.abs(d)/(9+7*noise(W,H,60,20+ax_,3)),0,1)*(noise(W,H,26,30+ax_,3)>.40); img=img*(1-.62*wear[...,None])+paper*1.04*(.62*wear[...,None]); sh=np.exp(-(d/46)**2); img*=1-.10*(sh*(d>0))[...,None]; img*=1+.035*(sh*(d<0))[...,None]; hgt-=np.exp(-(d/9)**2)
cx,cy=W*.5,H*.5; hole=np.clip(1-np.hypot(xx-cx,(yy-cy)*1.2)/30,0,1); img=img*(1-hole[...,None]*.5)+np.array([.55,.50,.42],np.float32)*hole[...,None]*.5
rg=np.hypot(xx-2870,yy-1290); ring=np.exp(-((rg-150-6*np.sin(np.arctan2(yy-1290,xx-2870)*5))/7)**2)*(noise(W,H,120,44,3)>.35); img*=1-.13*ring[...,None]*np.array([.5,.9,1.5],np.float32)
edge=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy)); img*=1-.16*np.exp(-edge/26)[...,None]*np.array([.6,.9,1.3],np.float32)*(0.6+.8*noise(W,H,140,50,3))[...,None]
cr=noise(W,H,420,61,2); cr2=np.exp(-(np.abs(cr-.5)/.0045)**1.0)*.6+np.exp(-(np.abs(noise(W,H,300,62,2)-.47)/.004)**1.0)*.5; img*=1-.05*cr2[...,None]; hgt+=cr2*.35-wax*.05
o=(np.clip(img,0,1)**(1/1.0)); cv2.imwrite('work/drawing.png',(o[...,::-1]*255).astype(np.uint8)); h=(hgt-hgt.min())/(hgt.max()-hgt.min()); cv2.imwrite('work/drawing_h.png',(h*255).astype(np.uint8)); cv2.imwrite('work/drawing_s.jpg',(cv2.resize(o,(1400,990),interpolation=cv2.INTER_AREA)[...,::-1]*255).astype(np.uint8)); print('ok',round(time.time()-t0,1))

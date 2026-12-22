# The street side: rain-beaded window between the camera and the lit table.
import numpy as np, math; import bpy; from bl import *; import setdress as sd, choreo as ch
ZW=2700.; O={}
def cap(r,flat,n=9,m=14):
    # spherical-cap bead lying on the glass, bulging towards the street (+z)
    V=[];a=np.linspace(0,2*np.pi,m,endpoint=False)
    for k in range(n): t=k/(n-1)*np.pi/2; V.append(np.stack([np.cos(t)*np.cos(a),np.cos(t)*np.sin(a),np.full(m,np.sin(t)*flat)],1))
    V=np.concatenate(V)*r; Q=[[i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j] for i in range(n-1) for j in range(m)]; Q+=[[j,(j+1)%m,(m//2+0)%m,(m//2+0)%m] for j in range(0)]; return V,np.array(Q)
def build():
    r=np.random.default_rng(12)
    water=mat('drops',lambda n:n.out(n('ShaderNodeBsdfGlass',{'Roughness':0.,'IOR':1.33})))
    cv,cq=cap(1.,.55); Vs=[];Qs=[];o=0; R=[]
    # beads: many small, few large, irregular outlines
    N=5200; x=r.uniform(-900,900,N); y=r.uniform(-640,700,N); s=np.clip(np.exp(r.normal(.05,.62,N)),.35,4.6)
    grid={}; keep=[]
    for i in np.argsort(-s):
        c=(int(x[i]//12),int(y[i]//12)); ok=True
        for a in(-1,0,1):
            for b in(-1,0,1):
                for j in grid.get((c[0]+a,c[1]+b),()):
                    if (x[i]-x[j])**2+(y[i]-y[j])**2<(1.15*(s[i]+s[j]))**2: ok=False
        if ok: grid.setdefault(c,[]).append(i); keep.append(i)
    for i in keep:
        a=r.uniform(0,6.28); q=cv.copy(); th=np.arctan2(q[:,1],q[:,0]); f=1+.10*np.sin(2*th+a)+.07*np.sin(3*th+2*a); q[:,0]*=f; q[:,1]*=f*r.uniform(1.,1.3); q=q*s[i]; q[:,1]-=np.where(s[i]>2.2,.16*q[:,2]*2,0); Vs.append(q+[x[i],y[i],ZW]); Qs.append(cq+o); o+=len(q)
    beads=mesh('beads',np.concatenate(Vs),np.concatenate(Qs),water); beads.visible_shadow=False
    # running drops, moved every frame
    O['run']=[(r.uniform(-560,560),r.uniform(-300,420),r.uniform(2.6,4.4),r.uniform(0,9),r.uniform(18,60)) for _ in range(16)]; O['cap']=(cv,cq); n=len(O['run'])*13; O['rn']=mesh('runs',np.zeros((n*len(cv),3)),np.concatenate([cq+k*len(cv) for k in range(n)]),water); O['rn'].visible_shadow=False
    # the pane: faint reflection and breath-fog low down and in the corners
    def pane(n):
        o=n('ShaderNodeTexCoord',None,'Object'); s=n('ShaderNodeSeparateXYZ',{0:o},None); x,z=s.outputs[0],s.outputs[2]; v=n.noise(o,.035,5.,.6); w=n.noise(o,.5,4.); fog=n.add(n.rng(z,-22.,-62.),n.mul(n.rng(n.m('ABSOLUTE',x),52.,110.),.7)); fog=n.mul(n.rng(n.add(fog,n.mul(n.add(v,-.5),1.3)),.15,1.1),.42); fog=n.mul(fog,n.add(.8,n.mul(w,.4))); t=n('ShaderNodeBsdfTransparent',{'Color':(.96,.975,.98)}); g=n('ShaderNodeBsdfGlossy',{'Roughness':.03,'Color':(1,1,1)}); fr=n.mul(n('ShaderNodeFresnel',{'IOR':1.25}),.55); d=n('ShaderNodeBsdfTranslucent',{'Color':(.62,.70,.76)}); n.out(n('ShaderNodeMixShader',{0:fog,1:n('ShaderNodeMixShader',{0:fr,1:t,2:g}),2:d}))
    p=mesh('pane',np.array([[-1250,-760,ZW-2],[1250,-760,ZW-2],[1250,900,ZW-2],[-1250,900,ZW-2]],float),[[0,1,2,3]],mat('pane',pane),smooth=False); p.visible_shadow=False
    fr=sd.plain('frame',(.020,.045,.040),.35,coat=.5,coatr=.15); w=sd.plain('wallout',(.05,.045,.042),.9)
    for xx in(-1250,-420,420,1250): sd.box('fv',(xx,70,ZW+10),(44 if abs(xx)<1000 else 90,1700,70),fr,4)
    for yy in(-760,560,900): sd.box('fh',(0,yy,ZW+10),(2600,44 if yy==560 else 90,70),fr,4)
    sd.box('sill',(0,-820,ZW+60),(2800,60,200),w,4); sd.box('below',(0,-1100,ZW+20),(3600,520,80),w)
    for xx in(-1700,1700): sd.box('side',(xx,70,ZW+20),(810,2400,80),w)
    # falling rain between the camera and the glass
    k=230; O['rain']=np.stack([r.uniform(-700,700,k),r.uniform(0,1500,k),r.uniform(ZW+180,ZW+1300,k),r.uniform(6200,8200,k),r.uniform(26,60,k)],1); q=np.zeros((k*4,3)); O['ro']=mesh('rain',q,np.arange(k*4).reshape(-1,4),mat('rain',lambda n:n.out(n('ShaderNodeMixShader',{0:.16,1:n('ShaderNodeBsdfTransparent'),2:n('ShaderNodeEmission',{'Color':(.62,.76,1.),'Strength':.55})}))),smooth=False); O['ro'].visible_shadow=False
    area('street',B([-1500,900,4600]),B([0,0,ZW]),90,7e4,(.45,.68,1.)); area('street2',B([1900,-100,4100]),B([400,-200,ZW]),50,2.2e4,(1.,.35,.22))
def frame(T,i,s):
    cv,cq=O['cap']; P=[]; t=i/24.+(0 if s['name']=='window_in' else 7.3)
    for k,(x,y,r,ph,v) in enumerate(O['run']):
        # stick-slip run with a tail of beads left behind
        tt=t+ph; d=v*(tt+.34*math.sin(1.7*tt+k)+.095*math.sin(4.1*tt+2*k)); L=900.; yy=560-((560-y+d)%L); xx=x+7*math.sin(yy*.013+k)+3*math.sin(yy*.047+2*k); P.append(cv*[r,r*1.45,r*1.1]+[xx,yy,ZW])
        for j in range(12):
            # beads left on the glass: each keeps its own place and size, and dries away as the drop runs on
            m=math.floor((560-yy)/17.)-j; yb=560-m*17.; q=r*.34*math.sqrt(max(1-(yb-yy)/(11.*17.),0.))*(.75+.5*abs(math.sin(m*2.1+k*1.3))) if yb<560 and yb>yy+r*1.4 else .01; P.append(cv*max(q,.01)+[x+7*math.sin(yb*.013+k)+3*math.sin(yb*.047+2*k),yb,ZW])
    setv(O['rn'],np.concatenate(P)); R=O['rain']; y=760-((R[:,1]+R[:,3]*t)%1500); a=np.stack([R[:,0]-.5,y,R[:,2]],1); b=a+[1.,0,0]; l=np.stack([R[:,4]*.05,R[:,4]*3.2,0*y],1); V=np.stack([a,b,b+l,a+l],1).reshape(-1,3); setv(O['ro'],V)

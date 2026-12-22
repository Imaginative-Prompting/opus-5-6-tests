"""Cat skeleton: rest joints (cm, x forward, y left, z up) and bone list. Measured from a cat skeleton with a scale bar."""
import numpy as np
L=lambda p,s: (p[0],p[1]*s,p[2])
# spine
S=[(0.5,0,22.0),(6.0,0,22.9),(11.5,0,22.9),(17.0,0,22.3),(22.0,0,21.8),(27.0,0,22.0)]
NECK=[(27.0,0,22.0),(29.7,0,23.3),(32.2,0,24.6)]         # last = atlas = head joint
HEAD0=np.array(NECK[2]); HC=HEAD0+np.array([3.7,0,0.7])   # skull centre (head-local origin)
TMJ=np.array([-1.0,0,-0.9]); JAW_OPEN=np.radians(17.0); LIP_SLOPE=np.radians(-14.0)
HS=1.13                                              # head scale for appeal; the head is authored unscaled and then grown about the atlas
def hs(p): return HEAD0+(np.asarray(p,float)-HEAD0)*HS
NT=11
TAIL=[(-3.6-2.75*i*0.985,0,22.0-0.1*i-0.030*i*i) for i in range(NT+1)]
HIP=(0.0,2.7,19.8); KNEE=(5.0,3.5,12.2); HOCK=(-3.9,3.2,7.0); HBALL=(-1.9,3.2,1.15); HTOE=(0.9,3.2,0.7)
SCAP=(22.8,1.9,24.6); SHO=(27.2,3.3,18.4); ELB=(22.6,3.8,11.5); WRI=(23.6,3.4,3.3); FBALL=(24.7,3.4,1.15); FTOE=(26.8,3.4,0.7)
BONES=[]; IDX={}
def add(name,parent,head,tail):
    IDX[name]=len(BONES); BONES.append((name,IDX.get(parent,-1),np.array(head,float),np.array(tail,float)))
add('pelvis',None,(-3.6,0,22.0),S[1])
for i in range(1,5): add(f'spine{i}','pelvis' if i==1 else f'spine{i-1}',S[i],S[i+1])
add('neck1','spine4',NECK[0],NECK[1]); add('neck2','neck1',NECK[1],NECK[2]); add('head','neck2',NECK[2],hs(HC+np.array([5,0,-1])))
add('jaw','head',hs(HC+TMJ),hs(HC+np.array([4,0,-2.5])))
for i in range(NT): add(f'tail{i}','pelvis' if i==0 else f'tail{i-1}',TAIL[i],TAIL[i+1])
for sd,s in (('L',1),('R',-1)):
    add('scap'+sd,'spine4',L(SCAP,s),L(SHO,s)); add('hum'+sd,'scap'+sd,L(SHO,s),L(ELB,s)); add('rad'+sd,'hum'+sd,L(ELB,s),L(WRI,s))
    add('fpaw'+sd,'rad'+sd,L(WRI,s),L(FBALL,s)); add('ftoe'+sd,'fpaw'+sd,L(FBALL,s),L(FTOE,s))
    add('fem'+sd,'pelvis',L(HIP,s),L(KNEE,s)); add('tib'+sd,'fem'+sd,L(KNEE,s),L(HOCK,s)); add('mt'+sd,'tib'+sd,L(HOCK,s),L(HBALL,s)); add('htoe'+sd,'mt'+sd,L(HBALL,s),L(HTOE,s))
    add('ear'+sd,'head',hs(HC+np.array([-0.85,2.02*s,1.95])),hs(HC+np.array([-1.05,3.42*s,5.85])))
NB=len(BONES); PARENT=np.array([b[1] for b in BONES]); HEADS=np.array([b[2] for b in BONES]); TAILS=np.array([b[3] for b in BONES]); NAMES=[b[0] for b in BONES]
def seglen(a,b): return float(np.linalg.norm(np.array(a)-np.array(b)))
LEN=dict(scap=seglen(SCAP,SHO),hum=seglen(SHO,ELB),rad=seglen(ELB,WRI),fpaw=seglen(WRI,FBALL),ftoe=seglen(FBALL,FTOE),fem=seglen(HIP,KNEE),tib=seglen(KNEE,HOCK),mt=seglen(HOCK,HBALL),htoe=seglen(HBALL,HTOE),spine=sum(seglen(S[i],S[i+1]) for i in range(5)))
if __name__=='__main__': print(NB,{k:round(v,2) for k,v in LEN.items()})

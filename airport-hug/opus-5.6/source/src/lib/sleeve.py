"""The forearm inside a sleeve is drawn in behind the cuff, so that it cannot show through the cloth when an arm moves fast. Nothing changes from the cuff to the fingertips."""
import numpy as np, math
_R={}
K=[.60]          # how far the forearm is drawn in: much in the fast shots, little in the calm ones where the camera looks into the cuff (set per shot, shots.sleeve_k)
def rings(z,who):
    """vertices of the coat along the edge of each cuff"""
    if who not in _R:
        P=who=='PAPA'; V=z['coat_v']; k=1.0 if P else 166/178; sh=17.8 if P else 15.6; a=44*math.pi/180; f=8*math.pi/180; ad=np.array([math.sin(a)*math.cos(f),-math.sin(f),-math.cos(a)*math.cos(f)]); ad/=np.linalg.norm(ad); q=np.c_[np.abs(V[:,0]),V[:,1],V[:,2]]-np.array([sh,3.2,143.2*k]); s=q@ad; m=(z['part']==0)&(s>4)&(np.linalg.norm(q-s[:,None]*ad,axis=1)<12.5)
        _R[who]={sd:np.where(m&(np.sign(V[:,0])==sg)&(s>s[m].max()-.9))[0] for sd,sg in (('L',1),('R',-1))}
    return _R[who]
def slim(z,who,side,V,X):
    """V (n,3) hand with forearm, X coat as simulated, both in metres"""
    x=z['hand_v'][:,0]*100; c=X[rings(z,who)[side]].mean(0); E=V[x<-11.5].mean(0); W=V[np.abs(x)<.6].mean(0); a=W-E; a=a/(np.linalg.norm(a)+1e-9); f=np.where(x<-.5)[0]; v=V[f]; h=((v-c)@a)*100; k=np.clip((-h-0.8)/3.4,0,1); k=1-K[0]*k*k*(3-2*k); ax=E+((v-E)@a)[:,None]*a; o=np.array(V,np.float32); o[f]=ax+(v-ax)*k[:,None]; return o

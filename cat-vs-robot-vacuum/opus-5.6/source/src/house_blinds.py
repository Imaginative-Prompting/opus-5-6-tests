"""venetian blind geometry (numpy only)"""
import numpy as np
Y1=3.0; WIN=[(-1.6,-.40),(-.30,.90),(1.0,2.2)]; WZ=(.35,2.35); d=np.radians
def blinds(drop=0.0,tilt=0.0):
    """venetian blinds as one mesh per window. drop 0 stacked at the top, 1 down. returns list of (V,F)"""
    out=[]; n=45; full=(WZ[1]-.045-WZ[0]-.02)/n
    for a,b in WIN:
        V=[];F=[];k=0; L=b-a-.05; cx=(a+b)/2; w=.048; s=np.linspace(-1,1,5); t=d(tilt); 
        for i in range(n+1):
            z=WZ[1]-.05-max(.0042*i, 0)*(1-drop)-(i*full)*drop; hz=.012 if i==n else 0.0; prof=[(q*w/2,.0035*(1-q*q)) for q in s]
            for q,h in prof:
                y=q*np.cos(t)-h*np.sin(t); zz=q*np.sin(t)+h*np.cos(t); 
                for x in (cx-L/2,cx+L/2): V.append((x,Y1-.045+y,z+zz+hz*0)); V.append((x,Y1-.045+y,z+zz-.0012-hz))
            for j in range(4):
                o=k+4*j; F+=[(o,o+2,o+6),(o,o+6,o+4),(o+1,o+5,o+7),(o+1,o+7,o+3)]
            e=k+16; F+=[(k,k+1,k+3),(k,k+3,k+2),(e,e+2,e+3),(e,e+3,e+1)]; k+=20
        out.append((np.array(V),np.array(F)))
    return out

def window(w,drop,tilt): return blinds(drop,tilt)[w]

"""The board changes DELAYED to LANDED (row 3): each cell runs through the alphabet and stops in turn."""
import numpy as np
R0=2; C0=23; OLD="DELAYED "; NEW="LANDED  "; START=0.75; RATE=17.0        # flaps per second
A=" ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:-."
def plan():
    out=[]
    for i,(a,b) in enumerate(zip(OLD,NEW)):
        k0,k1=A.index(a),A.index(b); n=(k1-k0)%len(A); 
        if n==0 and a!=' ': n=len(A) if i%3==0 else 0
        if n>26: n=n%27+6
        st=START+i*0.045; out.append((i,k1,n,st))
    return out
def clicks():
    r=np.random.default_rng(3); o=[]
    for i,k1,n,st in plan():
        for j in range(n): o.append((i,st+(j+1)/RATE+r.uniform(-.006,.006)))
    return o
def state(sec):
    s={}; txt=list(NEW)
    for i,k1,n,st in plan():
        x=(sec-st)*RATE
        if n==0: continue
        if x<=0: txt[i]=OLD[i]; continue
        if x>=n: continue
        j=int(x); u=x-j; seq=[A[(k1-n+q)%len(A)] for q in range(n+1)]; seq[0]=OLD[i]; txt[i]=seq[j]; s[(R0,C0+i)]=(seq[j],seq[j+1],u)
    return ''.join(txt),s
def step(hall,fr):
    txt,s=state(fr/24); b=hall.flap; row=list(b.rows[R0]); row[3]=txt; b.rows=list(b.rows); b.rows[R0]=tuple(row); b.make(s)

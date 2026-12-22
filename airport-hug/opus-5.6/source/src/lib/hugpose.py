"""The held embrace, as pose channels for both leads. World: PAPA faces +y (yaw 180), NORA faces -y. cm."""
import numpy as np, rig as K
def Rcols(f,p):
    """hand orientation from finger direction f and palm normal p (world). Rest: fingers along the arm, palm facing the thigh"""
    return f,p
def hand_R(body,side,fingers,palm):
    sd=1 if side=='L' else -1; d0=body.ad*np.array([sd,1,1.0]); p0=np.array([-sd*1.0,0.0,-0.35]); p0=K.n_(p0-d0*(p0@d0))
    return K.frame(fingers,palm)@K.frame(d0,p0).T
def hug():
    """PAPA's head goes to the -x side, NORA's to the +x side (over his right shoulder)."""
    B=K.PAPA; N=K.NORA
    f=dict(root=(1.0,-14.0,91.6),ryaw=180,rpitch=3,rroll=0,sp=(13,4,3),nk=(17,8,16),hd=(13,14,10),clL=(5,10),clR=(8,12))
    n=dict(root=(-1.0,13.0,92.0),ryaw=0,rpitch=5,rroll=0,sp=(3,-3,3),nk=(6,-4,14),hd=(-3,10,4),clL=(6,12),clR=(3,12))
    # his right hand cradles the back of her head, left arm (holding the paper) across her back
    f['hR']=dict(p=(17.0,20.5,143.0),pole=(1.0,0.1,-0.55),R=hand_R(B,'R',(-0.40,0.12,0.90),(-0.15,-1.0,0.10)))
    f['hL']=dict(p=(-15.5,25.0,121.0),pole=(-1.0,0.0,-0.30),R=hand_R(B,'L',(0.97,0.10,0.10),(0.05,-1.0,0.0)))
    n['hR']=dict(p=(-15.0,-28.0,121.0),pole=(-1.0,0.1,-0.45),R=hand_R(N,'R',(0.80,0.0,0.58),(0.0,1.0,0.08)))
    n['hL']=dict(p=(16.0,-28.0,113.0),pole=(1.0,0.1,-0.45),R=hand_R(N,'L',(-0.86,0.0,0.50),(0.0,1.0,0.0)))
    f['fL']=dict(p=(-9.5,-6.5,8.6),yaw=188); f['fR']=dict(p=(12.0,-29.0,8.6),yaw=168)
    n['fL']=dict(p=(8.0,19.5,12.5),yaw=4,pitch=-24,toe=24); n['fR']=dict(p=(-8.5,23.0,13.5),yaw=-6,pitch=-28,toe=28)
    return f,n
def seg(p,a,b,ra,rb):
    ba=b-a; h=np.clip(((p-a)@ba)/(ba@ba+1e-9),0,1); return np.linalg.norm(p-a-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def report(R1,P1,R2,P2,k=16):
    """smallest clearances between the two bodies, by part"""
    A=K.PAPA.capsules(R1,P1); B=K.NORA.capsules(R2,P2); nm={0:'torso',1:'Larm',2:'Rarm',3:'hand',4:'Lleg',5:'Rleg'}; out={}
    for i in range(len(A[0])):
        t=np.linspace(0,1,k)[:,None]; pts=A[0][i]*(1-t)+A[2][i]*t; ri=A[1][i]*(1-t[:,0])+A[3][i]*t[:,0]
        for j in range(len(B[0])):
            d=(seg(pts,B[0][j],B[2][j],B[1][j],B[3][j])-ri).min(); q=(nm[A[4][i]],nm[B[4][j]]); out[q]=min(out.get(q,99),d)
    return {f'P.{a}-N.{b}':round(float(v),1) for (a,b),v in sorted(out.items()) if v<4}

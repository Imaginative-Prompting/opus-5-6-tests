"""Suitcase and loose things, Blender side."""
import bpy, numpy as np, math, bl, hall
from bl import mesh,principled,mat,NT
from mathutils import Matrix
def rbox(sx,sy,sz,r,n=7):
    """superellipse box shell, centred"""
    u=np.linspace(-math.pi/2,math.pi/2,22); v=np.linspace(-math.pi,math.pi,64,endpoint=False); e=0.28; sg=lambda a,p:np.sign(a)*np.abs(a)**p; V=[];F=[]
    for a in u:
        for b in v: V.append((sx/2*sg(math.cos(a),e)*sg(math.cos(b),e),sy/2*sg(math.cos(a),e)*sg(math.sin(b),e),sz/2*sg(math.sin(a),e)))
    m=len(v)
    for i in range(len(u)-1):
        for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    return np.array(V),np.array(F)
def suitcase():
    """local frame as in case.py, metres: wheel line at the origin, z up the case, face towards -y"""
    col=(0.018,0.085,0.075); m=mat('shell'); t=NT(m); co=t.add('ShaderNodeTexCoord').outputs['Object']; sc=t.noise(t.vmath('MULTIPLY',co,(60,60,9)),1.0,5,0.7); c=t.mix(t.math('MULTIPLY',t.ramp(sc,[(0.60,0),(0.78,1)]),0.5),col,(0.10,0.20,0.18)); gr=t.noise(co,420,3,0.6); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':t.math('ADD',0.30,t.math('MULTIPLY',sc,0.18)),'Coat Weight':0.25,'Coat Roughness':0.2,'Normal':t.bump(gr,0.25,0.0006)}))
    bk=principled('cblack',(0.018,0.018,0.020),0.5); al=hall.metal('calu',(0.55,0.55,0.56),0.30); O=[]; W,D,Hh=0.375,0.235,0.56; z0=0.045
    V,F=rbox(W,D,Hh,0.05); x=np.abs(V[:,0]); rib=0.0035*np.sign(np.sin(V[:,0]*2*math.pi/0.047))*np.clip(np.abs(np.sin(V[:,0]*2*math.pi/0.047))*3,0,1); face=np.clip((np.abs(V[:,1])-D/2*0.90)/(D*0.03),0,1)*np.clip((Hh/2*0.90-np.abs(V[:,2]))/0.03,0,1); V[:,1]+=np.sign(V[:,1])*rib*face; o=mesh('cshell',V+[0,-0.115,z0+Hh/2],F,m); o.modifiers.new('s','SUBSURF').render_levels=1; O.append(o)
    O.append(hall.boxes('czip',[(0,-0.115,z0+Hh/2,W+0.004,0.010,Hh+0.004)],bk,0.004)); O[-1].scale=(1,1,1)
    for sx in (-1,1):
        for y in (-0.205,-0.025):
            a=np.linspace(0,2*np.pi,24,endpoint=False); V=np.vstack([np.c_[np.full(24,sx*0.150+dx),y+0.024*np.cos(a),0.0+0.024*np.sin(a)] for dx in (-0.011,0.011)]); F=[(i,(i+1)%24,(i+1)%24+24,i+24) for i in range(24)]; O.append(mesh('cwheel',V,np.array(F),bk)); O[-1].modifiers.new('t','SOLIDIFY').thickness=0.010; O.append(hall.boxes('cfork',[(sx*0.150,y,0.030,0.034,0.040,0.034)],bk,0.006))
    O.append(hall.tubes('cpole',[np.array([(sx*0.085,-0.030,z0+Hh-0.05),(sx*0.085,-0.030,0.80),(sx*0.085,-0.030,0.965)]) for sx in (-1,1)],0.0085,al,12)); O.append(hall.tubes('cgrip',[hall.bend([(-0.085,-0.030,0.955),(-0.085,-0.030,0.985),(0.085,-0.030,0.985),(0.085,-0.030,0.955)],0.018)],0.0125,bk,14)); O.append(hall.tubes('chand',[hall.bend([(-0.075,-0.115,z0+Hh-0.004),(-0.070,-0.115,z0+Hh+0.026),(0.070,-0.115,z0+Hh+0.026),(0.075,-0.115,z0+Hh-0.004)],0.02)],0.008,bk,12))
    # a paper bag tag and three travel stickers of my own
    O.append(hall.boxes('ctag',[(0.055,-0.150,z0+Hh+0.030,0.034,0.0006,0.12)],principled('tag',(0.80,0.80,0.78),0.6)))
    for (x,z,w,h,c) in ((-0.09,0.47,0.085,0.055,(0.75,0.16,0.10)),(0.075,0.36,0.070,0.070,(0.86,0.70,0.22)),(-0.055,0.20,0.10,0.045,(0.72,0.78,0.80))): O.append(hall.boxes('cstick',[(x,-0.115-D/2-0.0035,z,w,0.0012,h)],principled('st',c,0.35),0.004))
    e=bpy.data.objects.new('case',None); bl.link(e)
    for o in O: o.parent=e
    e.rotation_mode='QUATERNION'; return e
def place(e,d0,d1,d2,i):
    e.animation_data_clear(); q=None
    for d,f in ((d0,i-1),(d2,i+1),(d1,i)):
        M=Matrix(d['caseR'].tolist()); e.location=d['caseT'].tolist(); x=M.to_quaternion(); 
        if q is not None and x.dot(q)<0: x.negate()
        q=x; e.rotation_quaternion=x; e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
def extra(names,L): pass

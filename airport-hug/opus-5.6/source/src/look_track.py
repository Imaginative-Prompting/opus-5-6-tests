"""look_track.py WHO t1,t2.. : face close-ups along the performance, camera fixed to the head"""
import sys,time; sys.path.insert(0,'src/lib'); sys.path.insert(0,'src')
import numpy as np, people, face, perf as PF, view as Vw, math
from look_common import ball
who=sys.argv[1]; ts=[float(x) for x in sys.argv[2].split(',')]; L=people.Lead(who); ims=[]; t0=time.time()
def gb(sd,C,yw,pt):
    o=ball(sd*C['eye_x'],C); V=np.asarray(o['V'],float); c=np.array([sd*C['eye_x'],C['eye_y'],0.0]); a,b=math.radians(yw),math.radians(-pt); Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); Rx=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]); return {**o,'V':(V-c)@(Rz@Rx).T+c}
for t in ts:
    e=face.expr(who,t,PF.pose(who,t)[0]); P=L.rig.pose({**{k:0. for k in ()},**e}); ims.append(Vw.render([dict(V=P,F=L.Q,color=L.col[:,:3]**0.6,spec=.12),gb(1,L.C,e['yaw'],e['pitch']),gb(-1,L.C,e['yaw'],e['pitch'])],(-16,-58,1),(0,0,-2.2),17,330,360,ss=2))
print('each',round((time.time()-t0)/len(ts),2)); Vw.sheet(ims,6,[f't={t}' for t in ts]).save(f'work/track_{who}.png')

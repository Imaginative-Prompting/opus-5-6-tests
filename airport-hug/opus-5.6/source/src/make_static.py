"""Topology and rest data for the Blender side -> work/static_WHO.npz (metres for skin parts, cm for cloth)"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, dress as DR, people, hand as HD, cast
who=sys.argv[1]; D=DR.Dress(who); L=D.L; H=D.H; h=L.hair; cm=.01; o=L.eval({}); b=people.TONE[who]; hv=H.V+0.0; n=len(hv); base=np.array(b['base'])*np.array([1.0,0.97,0.95]); red=np.array([0.60,0.215,0.150]); c=base+(red-base)*(0.42*H.red)[:,None]; nl=np.array([0.66,0.40,0.32]); c=c*(1-H.nail[:,None])+nl*H.nail[:,None]
tr=D.trim.eval(np.asarray(D.cv,float)); W=[(V,F if not (k=='belt' and who=='NORA') else F[:0]) for k,V,F in tr if k!='button']; off=np.cumsum([0]+[len(V) for V,_ in W])[:-1]; B=[(V,F) for k,V,F in tr if k=='button'][0]
d=dict(rest=L.V*cm,Q=L.Q,col=L.col,wet=L.wet,cap=h['cap']*cm,cap_r=h['cap_r']*cm,lash=o['lash']*cm,lash_r=o['lash_r']*cm,brow_r=h['brow_r']*cm,tear_f=o['tear_f'],drop_f=D.drop_f(),teeth_f=D.teeth_f(),eye=np.array([L.C['eye_x'],L.C['eye_y'],0,L.C['eye_r']]),hand_v=hv*cm,hand_q=H.Q,hand_col=np.c_[c,np.ones(n)].astype(np.float32),hand_wet=(0.55*H.nail).astype(np.float32),shoe_v=(D.sv-[D.sv[:,0].mean(),D.sv[:,1].mean(),0])*cm,shoe_q=D.sq,neck_v=(D.nv-D.nv.mean(0))*cm,neck_q=D.nq,coat_v=D.cv,coat_f=D.cf,part=np.load(f'work/{who}_coat.npz')['part'],row=np.load(f'work/{who}_coat.npz')['row'],rows=np.load(f'work/{who}_coat.npz')['rows'],stand=np.load(f'work/{who}_coat.npz')['stand'],pants_v=D.pv,pants_f=D.pf,trw_f=np.vstack([F+o_ for (_,F),o_ in zip(W,off)]),trw_rest=np.vstack([V for V,_ in W])*cm,trb_f=B[1],trb_rest=B[0]*cm)
if who=='PAPA': d['mou_r']=h['mou_r']*cm; D.under((np.repeat(np.eye(3)[None],22,0),D.b.rest)); d['under_v']=D.un*cm; d['under_f']=D.uf
else: KW=np.r_[17:31,45:59]; d.update(pony=h['pony']*cm,pony_r=h['pony_r']*cm,wisp=h['wisp'][KW]*cm,wisp_r=h['wisp_r'][KW]*cm,tie=h['tie'])
# the scarf / roll-neck ends where the coat covers it: high at the back, low in the open front
ny=D.nv[:,1]-D.nv[:,1].mean(); nz_=147.6 if who=='PAPA' else 137.4; w_=np.clip((ny+2.0)/5.0,0,1); cut=nz_-6.0*(1-w_)-(0.6 if who=='PAPA' else 0.4)*w_; keep=(D.nv[:,2]>cut); d['neck_q']=D.nq[keep[D.nq].all(1)]
if who=='NORA': b=B[0]; back=b[:,1]>3; d['trb_f']=B[1][~back[B[1]].any(1)]
# the part of the shoe that the trouser leg hides is left out
top=11.5 if who=='NORA' else 8.0; q=D.sq[(D.sv[:,2][D.sq]<top).all(1)]
e=np.vstack([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]); es=np.sort(e,1); u,ix,ct=np.unique(es,axis=0,return_index=True,return_counts=True); b=e[ix[ct==1]]; nx={a:c for a,c in b}; loops=[]
while nx:
    a0=next(iter(nx)); lp=[a0]; c=nx.pop(a0)
    while c!=a0 and c in nx: lp.append(c); c=nx.pop(c)
    loops.append(lp)
cap=[]
for lp in loops:
    m=len(lp)
    for i in range((m-2)//2): cap.append((lp[i+1],lp[i],lp[m-1-i],lp[m-2-i]))
cap=[c for c in cap if len(set(c))==4]; d['shoe_q']=np.vstack([q,np.array(cap,int)]) if cap else q; print(who,'shoe loops',[len(l) for l in loops],'cap',len(cap))
# smooth refinement tables (Blender would rebuild them for every frame)
import subdiv as SD
keep=d['pants_v'][:,2]<(84 if who=='PAPA' else 82); d['pants_f']=d['pants_f'][keep[d['pants_f']].all(1)]
for k,f,v in (('coat','coat_f','coat_v'),('pants','pants_f','pants_v'),('neck','neck_q','neck_v'),('teeth','teeth_f',None),('drop','drop_f',None))+((('under','under_f','under_v'),) if who=='PAPA' else ()):
    F_=np.asarray(d[f]); t=SD.table(F_,len(d[v]) if v else int(F_.max())+1,1); d.update({f'{k}__{q}':x for q,x in t.items()})
np.savez(f'work/static_{who}.npz',**{k:(np.asarray(v,np.float32) if np.asarray(v).dtype==np.float64 else v) for k,v in d.items()}); print(who,'static ok',{k:np.asarray(v).shape for k,v in d.items() if k in('rest','coat_v','trw_rest','hand_v')})
